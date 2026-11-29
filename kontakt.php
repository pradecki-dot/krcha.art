<?php
/**
 * Krcha Art — formularz zapytania.
 * Wysyła na info@krcha.art. From: formularz@krcha.art, Reply-To: e-mail nadawcy.
 */
declare(strict_types=1);

header('Content-Type: application/json; charset=utf-8');
header('X-Content-Type-Options: nosniff');
header('Cache-Control: no-store');

if (($_SERVER['REQUEST_METHOD'] ?? '') === 'OPTIONS') {
    http_response_code(204);
    exit;
}

const KRCHA_TO = 'info@krcha.art';
const KRCHA_FROM = 'formularz@krcha.art';
const KRCHA_RATE_MAX = 5;
const KRCHA_RATE_WINDOW = 900; // 15 min
const KRCHA_NAME_MAX = 120;
const KRCHA_EMAIL_MAX = 200;
const KRCHA_MSG_MIN = 10;
const KRCHA_MSG_MAX = 5000;

$MESSAGES = [
    'ok' => [
        'pl' => 'Dziękujemy. Wiadomość została wysłana.',
        'en' => 'Thank you. Your message has been sent.',
        'de' => 'Danke. Ihre Nachricht wurde gesendet.',
        'fr' => 'Merci. Votre message a été envoyé.',
        'zh' => '谢谢。留言已发送。',
    ],
    'validation' => [
        'pl' => 'Uzupełnij imię, poprawny e-mail i treść wiadomości.',
        'en' => 'Please enter your name, a valid email address and a message.',
        'de' => 'Bitte geben Sie Name, eine gültige E-Mail-Adresse und eine Nachricht ein.',
        'fr' => 'Veuillez indiquer votre nom, une adresse e-mail valide et un message.',
        'zh' => '请填写姓名、有效的电子邮箱和留言内容。',
    ],
    'rate' => [
        'pl' => 'Wysłano zbyt wiele wiadomości. Spróbuj ponownie później.',
        'en' => 'Too many messages have been sent. Please try again later.',
        'de' => 'Es wurden zu viele Nachrichten gesendet. Bitte versuchen Sie es später erneut.',
        'fr' => 'Trop de messages ont été envoyés. Veuillez réessayer plus tard.',
        'zh' => '发送次数过多，请稍后再试。',
    ],
    'mail' => [
        'pl' => 'Nie udało się wysłać wiadomości. Spróbuj ponownie za chwilę.',
        'en' => 'The message could not be sent. Please try again in a moment.',
        'de' => 'Die Nachricht konnte nicht gesendet werden. Bitte versuchen Sie es in einem Moment erneut.',
        'fr' => 'Le message n’a pas pu être envoyé. Veuillez réessayer dans un instant.',
        'zh' => '留言未能发送，请稍后再试。',
    ],
];

function krcha_lang(?string $raw): string {
    $raw = strtolower(trim((string) $raw));
    if (strpos($raw, 'zh') === 0) return 'zh';
    return in_array($raw, ['pl', 'en', 'de', 'fr', 'zh'], true) ? $raw : 'pl';
}

function krcha_msg(string $key, string $lang): string {
    global $MESSAGES;
    return $MESSAGES[$key][$lang] ?? $MESSAGES[$key]['pl'] ?? $key;
}

function krcha_reply(int $status, bool $ok, string $error, string $lang): void {
    http_response_code($status);
    $payload = ['ok' => $ok];
    if ($error !== '') {
        $payload['error'] = $error;
        $payload['message'] = krcha_msg($error, $lang);
    } else {
        $payload['message'] = krcha_msg('ok', $lang);
    }
    echo json_encode($payload, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    exit;
}

function krcha_has_crlf(string $s): bool {
    return (bool) preg_match('/[\r\n\0]/', $s);
}

function krcha_clean_header(string $s): string {
    return trim(str_replace(["\r", "\n", "\0"], '', $s));
}

function krcha_ip(): string {
    $ip = $_SERVER['REMOTE_ADDR'] ?? '0.0.0.0';
    return filter_var($ip, FILTER_VALIDATE_IP) ? $ip : '0.0.0.0';
}

function krcha_rate_ok(string $ip): bool {
    $dir = sys_get_temp_dir();
    if ($dir === '' || !is_dir($dir) || !is_writable($dir)) {
        return true;
    }
    $file = $dir . '/krcha-kontakt-' . hash('sha256', $ip);
    $now = time();
    $times = [];
    $fp = @fopen($file, 'c+');
    if ($fp === false) {
        return true;
    }
    flock($fp, LOCK_EX);
    $raw = stream_get_contents($fp);
    if (is_string($raw) && $raw !== '') {
        $decoded = json_decode($raw, true);
        if (is_array($decoded)) {
            foreach ($decoded as $t) {
                if (is_int($t) || (is_string($t) && ctype_digit($t))) {
                    $ti = (int) $t;
                    if ($ti > $now - KRCHA_RATE_WINDOW) $times[] = $ti;
                }
            }
        }
    }
    $ok = count($times) < KRCHA_RATE_MAX;
    if ($ok) {
        $times[] = $now;
        rewind($fp);
        ftruncate($fp, 0);
        fwrite($fp, json_encode($times));
    }
    flock($fp, LOCK_UN);
    fclose($fp);
    return $ok;
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    krcha_reply(405, false, 'mail', 'pl');
}

$raw = file_get_contents('php://input');
$data = [];
$ct = strtolower($_SERVER['CONTENT_TYPE'] ?? '');
if (is_string($raw) && $raw !== '' && strpos($ct, 'application/json') !== false) {
    $decoded = json_decode($raw, true);
    if (is_array($decoded)) $data = $decoded;
} else {
    $data = $_POST;
}

$lang = krcha_lang(isset($data['lang']) ? (string) $data['lang'] : '');
$imie = isset($data['imie']) ? trim((string) $data['imie']) : '';
$email = isset($data['email']) ? trim((string) $data['email']) : '';
$tresc = isset($data['tresc']) ? trim((string) $data['tresc']) : '';
$honeypot = isset($data['strona']) ? trim((string) $data['strona']) : '';

// Honeypot: udaj sukces, nic nie wysyłaj.
if ($honeypot !== '') {
    krcha_reply(200, true, '', $lang);
}

if (krcha_has_crlf($imie) || krcha_has_crlf($email) || krcha_has_crlf((string) ($data['lang'] ?? ''))) {
    krcha_reply(400, false, 'validation', $lang);
}

$imie = krcha_clean_header($imie);
$email = krcha_clean_header($email);

if (
    mb_strlen($imie) < 2 || mb_strlen($imie) > KRCHA_NAME_MAX
    || mb_strlen($email) > KRCHA_EMAIL_MAX
    || !filter_var($email, FILTER_VALIDATE_EMAIL)
    || mb_strlen($tresc) < KRCHA_MSG_MIN || mb_strlen($tresc) > KRCHA_MSG_MAX
) {
    krcha_reply(400, false, 'validation', $lang);
}

if (!krcha_rate_ok(krcha_ip())) {
    krcha_reply(429, false, 'rate', $lang);
}

$safeName = $imie;
$safeEmail = $email;
$subject = 'Zapytanie ze strony krcha.art — ' . $safeName;
$subjectHeader = '=?UTF-8?B?' . base64_encode($subject) . '?=';

$body = "Zapytanie z formularza krcha.art\n\n"
    . "Imię i nazwisko: {$safeName}\n"
    . "E-mail: {$safeEmail}\n\n"
    . "Wiadomość:\n{$tresc}\n";

$headers = [
    'From: Krcha Art <' . KRCHA_FROM . '>',
    'Reply-To: ' . $safeEmail,
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=UTF-8',
    'Content-Transfer-Encoding: 8bit',
    'X-Mailer: krcha.art-form',
];

$sent = @mail(
    KRCHA_TO,
    $subjectHeader,
    $body,
    implode("\r\n", $headers),
    '-f' . KRCHA_FROM
);

if (!$sent) {
    krcha_reply(500, false, 'mail', $lang);
}

krcha_reply(200, true, '', $lang);
