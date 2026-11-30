#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build static language versions of krcha.art from index.html + i18n dictionary.

Usage (from repo root or any cwd):
    python3 tools/build_lang.py

Writes:
    index.html (PL, default)
    en/index.html, de/index.html, fr/index.html, zh/index.html
    sitemap.xml
    updates robots.txt, .htaccess (trailing slash), zasoby-w42/i18n-currency.js
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
I18N_JS = ROOT / "zasoby-w42" / "i18n-currency.js"
INDEX = ROOT / "index.html"
SITE = "https://krcha.art"

LANGS = ["pl", "en", "de", "fr", "zh"]
HTML_LANG = {"pl": "pl", "en": "en", "de": "de", "fr": "fr", "zh": "zh-Hans"}
HREFLANG = {"pl": "pl", "en": "en", "de": "de", "fr": "fr", "zh": "zh-Hans"}
OG_LOCALE = {"pl": "pl_PL", "en": "en_GB", "de": "de_DE", "fr": "fr_FR", "zh": "zh_CN"}
PATH = {"pl": "/", "en": "/en/", "de": "/de/", "fr": "/fr/", "zh": "/zh/"}

# Tech phrases copied from i18n-currency.js (longest first) + a few dict keys
# that were missing from the runtime list.
TECH_PHRASES = [
    ("Tytuł roboczy · wersja kolorowa", "meta.working_color"),
    ("Tytuł roboczy · Rysunek tuszem · kolaż", "meta.working_tusz"),
    ("Tytuł roboczy", "meta.working"),
    ("Rysunek tuszem · kolaż", "tech.tusz"),
    ("sygnatura «M. Krcha»", "meta.sygnatura"),
    ("Wymiar do potwierdzenia", "meta.to_confirm"),
    ("olej na płótnie", "meta.oil_canvas"),
    ("Olej na płótnie", "meta.oil_canvas"),
    ("olej na desce", "meta.oil_board"),
    ("Olej na desce", "meta.oil_board"),
    ("Technika mieszana", "tech.mieszana"),
    ("Akwarela i ołówek", "tech.akwarela_olowek"),
    ("Akwarela z kredką", "tech.akwarela_kredka"),
    ("Akwarela i tusz", "tech.akwarela_tusz"),
    ("Rysunek ołówkiem", "tech.olowek"),
    ("Rysunki perspektywiczne", "filter.rysunki"),
    ("Monotypia z akwarelą", "tech.monotypia"),
    ("Monotypia", "tech.monotypia_short"),
    ("Ceramika", "tech.ceramika"),
    ("Akwarela", "tech.akwarela"),
    ("Ołówek", "tech.olowek"),
    ("Tusz", "tech.tusz_short"),
    ("Olej", "tech.olej"),
]

# New card-line phrases (not previously in the dictionary). Reported as new.
EXTRA_PHRASES = {
    "meta.working_tusz": {
        "pl": "Tytuł roboczy · Rysunek tuszem · kolaż",
        "en": "Working title · ink drawing · collage",
        "de": "Arbeitstitel · Tuschezeichnung · Collage",
        "fr": "Titre provisoire · dessin à l’encre · collage",
        "zh": "暂定标题 · 墨水素描 · 拼贴",
    },
    "meta.paint_crumpled": {
        "pl": "Farba na fakturze z pomiętego papieru",
        "en": "Paint on a texture of crumpled paper",
        "de": "Farbe auf der Struktur aus zerknittertem Papier",
        "fr": "Peinture sur une texture de papier froissé",
        "zh": "绘于皱纸肌理之上",
    },
    "meta.book_ill": {
        "pl": "Ilustracja z książki",
        "en": "Book illustration",
        "de": "Buchillustration",
        "fr": "Illustration de livre",
        "zh": "书籍插图",
    },
    "meta.costume_design": {
        "pl": "Projekt kostiumu",
        "en": "Costume design",
        "de": "Kostümentwurf",
        "fr": "Projet de costume",
        "zh": "服装设计",
    },
    "meta.costume_sheet": {
        "pl": "Arkusz kostiumów",
        "en": "Costume sheet",
        "de": "Kostümblatt",
        "fr": "Feuille de costumes",
        "zh": "服装图稿",
    },
    "meta.giclee": {
        "pl": "Reprodukcja giclée",
        "en": "Giclée reproduction",
        "de": "Giclée-Reproduktion",
        "fr": "Reproduction giclée",
        "zh": "微喷复制",
    },
    "meta.leaf_prints": {
        "pl": "Odbitki liści i akwarela",
        "en": "Leaf prints and watercolour",
        "de": "Blattdrucke und Aquarell",
        "fr": "Empreintes de feuilles et aquarelle",
        "zh": "叶印与水彩",
    },
    "meta.relief": {
        "pl": "Płaskorzeźba",
        "en": "Relief",
        "de": "Relief",
        "fr": "Relief",
        "zh": "浮雕",
    },
    "meta.glazed_tile": {
        "pl": "Szkliwiona płytka reliefowa",
        "en": "Glazed relief tile",
        "de": "Glasierte Relieffliese",
        "fr": "Carreau en relief émaillé",
        "zh": "釉面浮雕陶板",
    },
    "meta.child_ill": {
        "pl": "Ilustracja dla dzieci",
        "en": "Illustration for children",
        "de": "Illustration für Kinder",
        "fr": "Illustration pour enfants",
        "zh": "儿童插图",
    },
    "meta.also_known": {
        "pl": "w metryczce też jako",
        "en": "also listed in the portfolio as",
        "de": "in der Mappe auch als",
        "fr": "également indiqué dans le dossier comme",
        "zh": "作品档案中亦作",
    },
    "tech.monotypia_short": {
        "pl": "Monotypia",
        "en": "Monotype",
        "de": "Monotypie",
        "fr": "Monotype",
        "zh": "单版画",
    },
    "meta.signed": {
        "pl": "sygnatura",
        "en": "signed",
        "de": "Signatur",
        "fr": "signature",
        "zh": "署名",
    },
    "meta.illustration": {
        "pl": "Ilustracja",
        "en": "Illustration",
        "de": "Illustration",
        "fr": "Illustration",
        "zh": "插图",
    },
    "meta.apple_chess": {
        "pl": "Kompozycja z jabłkiem i szachownicą",
        "en": "Composition with an apple and a chessboard",
        "de": "Komposition mit Apfel und Schachbrett",
        "fr": "Composition avec une pomme et un échiquier",
        "zh": "苹果与棋盘构图",
    },
    "meta.probably_zebracy": {
        "pl": "Prawdopodobnie «Żebracy» / Wolemty",
        "en": "Probably «Żebracy» / Wolemty",
        "de": "Wahrscheinlich «Żebracy» / Wolemty",
        "fr": "Probablement «Żebracy» / Wolemty",
        "zh": "或为《Żebracy》／Wolemty",
    },
    "meta.ivona": {
        "pl": "«Iwona, księżniczka Burgunda»",
        "en": "«Ivona, Princess of Burgundia»",
        "de": "«Iwona, Prinzessin von Burgund»",
        "fr": "«Yvonne, princesse de Bourgogne»",
        "zh": "《勃艮第公主伊沃娜》",
    },
    "insp.spirala.wedrowiec-droga.title": {
        "pl": 'Spirala · wędrowiec na drodze',
        "en": 'Spirala · walker on the road',
        "de": 'Spirala · Wanderer auf dem Weg',
        "fr": 'Spirala · marcheur sur le chemin',
        "zh": 'Spirala · 路上的行者',
    },
    "insp.spirala.rama.title": {
        "pl": 'Spirala · rama',
        "en": 'Spirala · frame',
        "de": 'Spirala · Rahmen',
        "fr": 'Spirala · cadre',
        "zh": 'Spirala · 画框',
    },
    "insp.luk.pastel.title": {
        "pl": 'Łuk · pastel',
        "en": 'Arch · pastel',
        "de": 'Bogen · Pastell',
        "fr": 'Arche · pastel',
        "zh": '拱门 · 粉彩',
    },
    "insp.luk.portal.title": {
        "pl": 'Łuk · portal',
        "en": 'Arch · portal',
        "de": 'Bogen · Portal',
        "fr": 'Arche · portail',
        "zh": '拱门 · 门户',
    },
    "insp.spirala.zlota-rama.title": {
        "pl": 'Spirala · złota rama',
        "en": 'Spirala · golden frame',
        "de": 'Spirala · goldener Rahmen',
        "fr": 'Spirala · cadre doré',
        "zh": 'Spirala · 金框',
    },
    "insp.spirala.fale-chmur.title": {
        "pl": 'Spirala · fale chmur',
        "en": 'Spirala · cloud waves',
        "de": 'Spirala · Wolkenwellen',
        "fr": 'Spirala · vagues de nuages',
        "zh": 'Spirala · 云浪',
    },
    "insp.luk.sciezka.title": {
        "pl": 'Łuk · ścieżka',
        "en": 'Arch · path',
        "de": 'Bogen · Pfad',
        "fr": 'Arche · sentier',
        "zh": '拱门 · 小路',
    },
    "insp.spirala.wedrowiec-zloto.title": {
        "pl": 'Spirala · wędrowiec w złocie',
        "en": 'Spirala · walker in gold',
        "de": 'Spirala · Wanderer im Gold',
        "fr": 'Spirala · marcheur dans l’or',
        "zh": 'Spirala · 金色中的行者',
    },
    "insp.luk.klucz.title": {
        "pl": 'Łuk · dziurka od klucza',
        "en": 'Arch · keyhole',
        "de": 'Bogen · Schlüsselloch',
        "fr": 'Arche · trou de serrure',
        "zh": '拱门 · 锁孔',
    },
    "footer.copyright": {
        "pl": "© Maria Krcha. Wszelkie prawa zastrzeżone.",
        "en": "© Maria Krcha. All rights reserved.",
        "de": "© Maria Krcha. Alle Rechte vorbehalten.",
        "fr": "© Maria Krcha. Tous droits réservés.",
        "zh": "© Maria Krcha。保留所有权利。",
    },
}


EXTRA_TECH_ORDER = [
    ("Farba na fakturze z pomiętego papieru", "meta.paint_crumpled"),
    ("Kompozycja z jabłkiem i szachownicą", "meta.apple_chess"),
    ("Prawdopodobnie «Żebracy» / Wolemty", "meta.probably_zebracy"),
    ("«Iwona, księżniczka Burgunda»", "meta.ivona"),
    ("Ilustracja z książki", "meta.book_ill"),
    ("Ilustracja dla dzieci", "meta.child_ill"),
    ("Ilustracja", "meta.illustration"),
    ("Projekt kostiumu", "meta.costume_design"),
    ("Arkusz kostiumów", "meta.costume_sheet"),
    ("Reprodukcja giclée", "meta.giclee"),
    ("Odbitki liści i akwarela", "meta.leaf_prints"),
    ("Szkliwiona płytka reliefowa", "meta.glazed_tile"),
    ("Płaskorzeźba", "meta.relief"),
    ("w metryczce też jako", "meta.also_known"),
    ("Sygnatura «M. Krcha»", "meta.sygnatura"),
    ("sygnatura", "meta.signed"),
    ("Sygnatura", "meta.signed"),
    ("olej", "tech.olej"),
]

ARIA_PREFIXES = [
    (
        "Rysunek Marii Krcha pokolorowany przez AI: ",
        {
            "pl": "Rysunek Marii Krcha pokolorowany przez AI: ",
            "en": "A drawing by Maria Krcha coloured by AI: ",
            "de": "Eine von KI kolorierte Zeichnung von Maria Krcha: ",
            "fr": "Dessin de Maria Krcha coloré par l’IA : ",
            "zh": "由 AI 上色的 Maria Krcha 素描：",
        },
    ),
    (
        "Odrzucona próba AI: ",
        {
            "pl": "Odrzucona próba AI: ",
            "en": "Rejected AI trial: ",
            "de": "Abgelehnter KI-Versuch: ",
            "fr": "Essai d’IA rejeté : ",
            "zh": "未采用的 AI 尝试：",
        },
    ),
    (
        "Grafika AI: ",
        {
            "pl": "Grafika AI: ",
            "en": "AI graphic: ",
            "de": "KI-Grafik: ",
            "fr": "Graphisme IA : ",
            "zh": "AI 图形：",
        },
    ),
    (
        "Kompozycja: ",
        {
            "pl": "Kompozycja: ",
            "en": "Composition: ",
            "de": "Komposition: ",
            "fr": "Composition : ",
            "zh": "构图：",
        },
    ),
]

# SEO titles (no "wariant 42"). "art" / sztuka / Kunst woven in once.
TITLES = {
    "pl": "Maria Krcha · Ciemna galeria — sztuka i obrazy olejne",
    "en": "Maria Krcha – Art, Paintings & Oil Paintings",
    "de": "Maria Krcha · Dunkle Galerie — Kunst, Gemälde und Ölgemälde",
    "fr": "Maria Krcha · Galerie sombre — art, peintures et peintures à l'huile",
    "zh": "Maria Krcha · 暗色画廊 — 艺术、绘画与油画",
}

# One meta description per language, aimed at ~155 characters. One children's
# phrase only; canvas/glazing stay in the body, not restuffed here.
DESCRIPTIONS = {
    "pl": (
        "Maria Krcha — sztuka i obrazy olejne, także obrazy dla dzieci. "
        "Historia sztuki i rodziny artystów. Pamiątka z Krakowa; inwestycja kapitałowa. Ceny na zapytanie."
    ),
    "en": (
        "Maria Krcha – art, paintings and oil paintings, including paintings for children. "
        "A Krakow souvenir and a capital investment. Prices on request."
    ),
    "de": (
        "Maria Krcha – Kunst, Gemälde und Ölgemälde, auch Bilder für Kinder. "
        "Kunstgeschichte; Souvenir aus Krakau und Kapitalanlage. Preise auf Anfrage."
    ),
    "fr": (
        "Maria Krcha – art, peintures et peintures à l'huile, dont des tableaux pour enfants. "
        "Souvenir de Cracovie et investissement en capital. Prix sur demande."
    ),
    "zh": (
        "Maria Krcha——艺术、绘画与油画，亦有适合儿童的画。艺术史与家族艺术史；克拉科夫纪念品与资本投资。价格面议。"
    ),
}

# Body-text overrides (existing i18n keys, updated). Glazing stays in bio.p3 unchanged.
BODY_OVERRIDES = {
    "hero.lead": {
        "pl": (
            "Ciemne ściany i stożki światła na olejach w oryginalnych ramach tej galerii sztuki. "
            "Spirala i Brama stoją w tym samym rytmie inwentarza. W ofercie tylko prace Marii Krcha, "
            "której dziadkiem stryjecznym był malarz Emil Krcha — brat jej dziadka. To także historia sztuki i historia rodziny artystów."
        ),
        "en": (
            "Dark walls and cones of light on oils in their original frames in this art gallery. "
            "Spirala and Brama stand in the same inventory rhythm. The shop offers only works by "
            "Maria Krcha, whose paternal great-uncle was the painter Emil Krcha — her grandfather’s brother. That kinship is a family art history and a chapter in the history of art."
        ),
        "de": (
            "Dunkle Wände und Lichtkegel auf Ölgemälden in ihren originalen Rahmen in dieser Kunstgalerie. "
            "Spirala und Brama stehen im selben Inventarrhythmus. Im Angebot sind nur Werke von Maria Krcha, "
            "deren Großonkel väterlicherseits der Maler Emil Krcha war — der Bruder ihres Großvaters. Das gehört zur Kunstgeschichte und zur künstlerischen Familiengeschichte."
        ),
        "fr": (
            "Murs sombres et cônes de lumière sur les huiles dans leurs cadres d’origine, dans cette galerie d’art. "
            "Spirala et Brama s’inscrivent dans le même rythme d’inventaire. L’offre ne comprend que les œuvres de "
            "Maria Krcha, dont le grand-oncle paternel était le peintre Emil Krcha — le frère de son grand-père. C'est aussi une histoire de l'art et l'histoire artistique de la famille."
        ),
        "zh": (
            "在这座艺术画廊里，深色的墙面与投在原装画框中油画上的光锥。"
            "Spirala 与 Brama 同在一份清单的节奏里。店内只出售 Maria Krcha 的作品。"
            "画家 Emil Krcha 是她祖父的兄弟，即堂祖父。这也是一段艺术史与家族艺术史。"
        ),
    },
    "sec.olej.lead": {
        "pl": (
            "Obrazy olejne Marii z sygnaturą «M. Krcha». Tytuły i wymiary oryginałów podajemy z teki artystki, "
            "tam gdzie je znamy; pozostałe wymagają potwierdzenia. Część prac to obrazy na płótnie "
            "(olej na płótnie, kanwas), część — oleje na desce, zgodnie z metryczką każdej karty. "
            "Na kartach — zdjęcia w oryginalnych ciemnych ramach. Cena reprodukcji — na zapytanie."
        ),
        "en": (
            "Maria’s oil paintings, signed «M. Krcha». Titles and original sizes are taken from the artist’s "
            "portfolio where known; otherwise the size is to be confirmed. Some works are oil on canvas "
            "(canvas paintings), and others are oil on panel, as stated on each card. "
            "Cards show the paintings in their original dark frames. Reproduction price on request."
        ),
        "de": (
            "Marias Ölgemälde mit der Signatur «M. Krcha». Titel und Originalmaße stammen, wo bekannt, "
            "aus der Mappe der Künstlerin; die übrigen Maße sind zu bestätigen. Ein Teil der Arbeiten "
            "ist Öl auf Leinwand, ein Teil Öl auf Holz, jeweils wie auf der Karte angegeben. "
            "Auf den Karten sehen Sie die Bilder in ihren originalen dunklen Rahmen. Preis der Reproduktion auf Anfrage."
        ),
        "fr": (
            "Huiles de Maria, signées «M. Krcha». Titres et dimensions d’origine sont repris du dossier "
            "de l’artiste lorsqu’ils sont connus ; les autres restent à confirmer. Certaines œuvres sont "
            "des peintures sur toile (huile sur toile), d’autres de l’huile sur panneau, comme l’indique "
            "chaque fiche. Les cartes montrent les tableaux dans leurs cadres sombres d’origine. Prix de reproduction sur demande."
        ),
        "zh": (
            "Maria 的油画，署有「M. Krcha」。已知的原作标题与尺寸取自艺术家的作品档案，其余尺寸待确认。"
            "部分作品为布面油画（画布），部分为木板油画，以各卡片上的记载为准。"
            "卡片展示装在原装深色画框中的作品。复制价格面议。"
        ),
    },
    "order.repro.body": {
        "pl": (
            "W ofercie są wyłącznie prace Marii Krcha. Ceny reprodukcji i oryginałów podajemy na zapytanie. "
            "Reprodukcje mogą być pamiątką z Krakowa; oryginalne prace można też włączyć do kolekcji "
            "jako inwestycję w sztukę — inwestycję kapitałową w sensie zbioru."
        ),
        "en": (
            "The offer includes only works by Maria Krcha. Prices of reproductions and originals are "
            "available on request. Reproductions also make an art souvenir from Krakow; original works "
            "can join a collection as a capital investment — art as an investment in the sense of collecting."
        ),
        "de": (
            "Im Angebot sind ausschließlich Werke von Maria Krcha. Preise für Reproduktionen und Originale "
            "auf Anfrage. Reproduktionen eignen sich auch als Souvenir aus Krakau; Originalarbeiten können "
            "in eine Sammlung eingehen — als Kapitalanlage und als Investition in Kunst im Sinne des Sammelns."
        ),
        "fr": (
            "L’offre ne comprend que les œuvres de Maria Krcha. Les prix des reproductions et des originaux "
            "sont communiqués sur demande. Les reproductions peuvent aussi être un souvenir de Cracovie ; "
            "les originaux peuvent rejoindre une collection, comme investissement dans l'art et investissement "
            "en capital au sens d'une collection."
        ),
        "zh": (
            "店内仅有 Maria Krcha 的作品。复制与原作价格面议。"
            "复制作品亦可作为克拉科夫纪念品；原作则可纳入收藏，作为艺术投资与资本投资意义上的藏品。"
        ),
    },
    "sec.zima.lead": {
        "pl": (
            "Akwarele i tusz z książki dla dzieci — obrazy dla dzieci, także jako wystrój pokoju dziecięcego: "
            "ślimak i walec, żurawie, ryby pod lodem, pomarańczowe auto, koparka."
        ),
        "en": (
            "Watercolour and ink from a children's book — paintings for children, and children's paintings "
            "suited to children's room decor: snail and roller, cranes, fish under the ice, an orange car, an excavator."
        ),
        "de": (
            "Aquarell und Tusche aus einem Kinderbuch — Bilder für Kinder und Kinderzimmer-Deko: "
            "Schnecke und Walze, Kraniche, Fische unter dem Eis, orangenes Auto, Bagger."
        ),
        "fr": (
            "Aquarelle et encre d'un livre pour enfants — tableaux pour enfants, aussi comme "
            "décoration de chambre d'enfant : escargot et rouleau, grues, poissons sous la glace, "
            "voiture orange, pelleteuse."
        ),
        "zh": (
            "出自儿童绘本的水彩与墨水——适合儿童的画，也可用作儿童房装饰："
            "蜗牛与压路辊、鹤、冰下的鱼、橙色汽车、挖掘机。"
        ),
    },
    "bio.p4": {
        "pl": (
            "Emil Krcha (1894–1972), malarz, był bratem jej dziadka — dziadkiem stryjecznym Marii. "
            "Łączy ich historia sztuki i historia rodziny artystów. W ofercie sklepu są wyłącznie "
            "reprodukcje prac Marii. Obrazy Emila Krcha nie są przedmiotem sprzedaży."
        ),
        "en": (
            "Emil Krcha (1894–1972), a painter, was her grandfather’s brother — Maria’s paternal great-uncle, "
            "a chapter of family art history and of the history of art. The shop offers only reproductions "
            "of Maria’s works. Paintings by Emil Krcha are not for sale."
        ),
        "de": (
            "Emil Krcha (1894–1972), Maler, war der Bruder ihres Großvaters — Marias Großonkel väterlicherseits. "
            "Sie verbindet eine Kunstgeschichte und die Geschichte einer Künstlerfamilie. Im Angebot des Shops "
            "sind ausschließlich Reproduktionen der Werke Marias. Bilder von Emil Krcha sind nicht Gegenstand des Verkaufs."
        ),
        "fr": (
            "Emil Krcha (1894–1972), peintre, était le frère de son grand-père — le grand-oncle paternel de Maria. "
            "Les relie une histoire de l'art et l'histoire d'une famille d'artistes. La boutique propose uniquement "
            "des reproductions des œuvres de Maria. Les tableaux d’Emil Krcha ne sont pas à vendre."
        ),
        "zh": (
            "Emil Krcha（1894–1972），画家，是她祖父的兄弟，即堂祖父。"
            "这是一段艺术史，也是家族艺术史。本店只提供 Maria 作品的复制。Emil Krcha 的画作不在销售之列。"
        ),
    },
    "order.ship.body": {
        "pl": "Sposób i koszt dostawy — do potwierdzenia.",
        "en": "The method and cost of delivery are to be confirmed.",
        "de": "Art und Kosten der Lieferung sind zu bestätigen.",
        "fr": "Le mode et le coût de la livraison restent à confirmer.",
        "zh": "配送方式与费用待确认。",
    },
    "form.note": {
        "pl": "Wyślij zapytanie o pracę, reprodukcję, oprawę lub dostawę.",
        "en": "Send an enquiry about a work, a reproduction, framing or delivery.",
        "de": "Senden Sie eine Anfrage zu einer Arbeit, einer Reproduktion, zur Rahmung oder Lieferung.",
        "fr": "Envoyez une demande au sujet d’une œuvre, d’une reproduction, de l’encadrement ou de la livraison.",
        "zh": "请通过表单咨询作品、复制件、装框或配送。",
    },
    "cart.note": {
        "pl": "Ceny podajemy na zapytanie.",
        "en": "Prices on request.",
        "de": "Preise auf Anfrage.",
        "fr": "Prix sur demande.",
        "zh": "价格面议。",
    },
    "insp.disclaimer": {
        "pl": (
            "Poniższe materiały są inspiracjami i próbami graficznymi: odrzucone próby AI, "
            "kolorowe grafiki powstałe na motywach prac Marii oraz kompozycje z prawdziwych kadrów "
            "Emila Krcha i Marii Krcha. Emil Krcha (1894–1972) był bratem dziadka Marii, czyli jej "
            "dziadkiem stryjecznym. Nic z tej zakładki nie jest na sprzedaż."
        ),
        "en": (
            "The materials below are inspirations and graphic experiments: rejected AI attempts, "
            "colour AI graphics based on Maria’s works, and compositions made from real frames by "
            "Emil Krcha and Maria Krcha. Emil Krcha (1894–1972) was the brother of Maria’s grandfather "
            "— her paternal great-uncle. Nothing in this section is for sale."
        ),
        "de": (
            "Die Materialien unten sind Inspirationen und grafische Versuche: verworfene KI-Versuche, "
            "farbige KI-Grafiken nach Motiven Marias sowie Kompositionen aus originalen Bildausschnitten "
            "von Emil Krcha und Maria Krcha. Emil Krcha (1894–1972) war der Bruder von Marias Großvater, "
            "also ihr Großonkel väterlicherseits. Nichts in diesem Bereich ist verkäuflich."
        ),
        "fr": (
            "Les documents ci-dessous sont des inspirations et des essais graphiques : essais d’IA rejetés, "
            "graphismes IA en couleur d’après les œuvres de Maria, et compositions faites de cadrages réels "
            "d’Emil Krcha et de Maria Krcha. Emil Krcha (1894–1972) était le frère du grand-père de Maria, "
            "autrement dit son grand-oncle paternel. Rien dans cette rubrique n’est à vendre."
        ),
        "zh": (
            "以下材料为灵感与图形尝试：被放弃的 AI 尝试、以 Maria 作品为动机的彩色 AI 图形，"
            "以及由 Emil Krcha 与 Maria Krcha 真实画面组成的构图。"
            "画家 Emil Krcha（1894–1972）是 Maria 祖父的兄弟，即堂祖父。本栏目内容均不出售。"
        ),
    },
    "insp.kolor.lead": {
        "pl": (
            "Przyjęte propozycje pokolorowania oryginalnych rysunków perspektywicznych Marii Krcha. "
            "To inspiracje i próby graficzne."
        ),
        "en": (
            "Accepted proposals for colouring Maria Krcha’s original perspective drawings. "
            "These are inspirations and graphic experiments."
        ),
        "de": (
            "Angenommene Vorschläge zur Kolorierung von Maria Krchas originalen Perspektivzeichnungen. "
            "Inspirationen und grafische Versuche."
        ),
        "fr": (
            "Propositions retenues de colorisation des dessins de perspective originaux de Maria Krcha. "
            "Ce sont des inspirations et des essais graphiques."
        ),
        "zh": "为 Maria Krcha 原创透视素描所采纳的 AI 上色方案。此为灵感与图形尝试。",
    },
    "insp.cap.grafika": {
        "pl": "Grafika AI inspirowana pracami Marii Krcha. Inspiracja, nie produkt i nie oryginał artystki.",
        "en": "An AI graphic inspired by the works of Maria Krcha. An inspiration, not a product and not the artist’s original.",
        "de": "Eine KI-Grafik, inspiriert von den Werken von Maria Krcha. Eine Inspiration, kein Produkt und kein Original der Künstlerin.",
        "fr": "Un graphisme IA inspiré des œuvres de Maria Krcha. Une inspiration, pas un produit ni un original de l’artiste.",
        "zh": "受 Maria Krcha 作品启发的 AI 图形。灵感，非商品，也非艺术家原作。",
    },
    "insp.spirala.cap": {
        "pl": "Kolorowa grafika AI na motywie «Spirali» Marii Krcha. Inspiracja, nie produkt i nie oryginał artystki.",
        "en": "A colour AI graphic based on the motif of Maria Krcha’s «Spirala». An inspiration, not a product and not the artist’s original.",
        "de": "Eine farbige KI-Grafik nach dem Motiv von Maria Krchas «Spirala». Eine Inspiration, kein Produkt und kein Original der Künstlerin.",
        "fr": "Un graphisme IA en couleur d’après le motif de « Spirala » de Maria Krcha. Une inspiration, ni un produit ni l’original de l’artiste.",
        "zh": "以 Maria Krcha《Spirala》为动机的彩色 AI 图形。仅为灵感，不是商品，也不是艺术家原作。",
    },
}

OG_IMAGE_ALT = {
    "pl": "Spirala — obraz Marii Krcha",
    "en": "Spirala — a painting by Maria Krcha",
    "de": "Spirala — ein Gemälde von Maria Krcha",
    "fr": "Spirala — une peinture de Maria Krcha",
    "zh": "Spirala——Maria Krcha 的画作",
}

PERSON_JOB = {
    "pl": "Malarka i scenografka",
    "en": "Painter and stage designer",
    "de": "Malerin und Bühnenbildnerin",
    "fr": "Peintre et scénographe",
    "zh": "画家与舞台美术家",
}

KNOWS_ABOUT = {
    "pl": [
        "malarstwo olejne",
        "obrazy olejne",
        "obrazy na płótnie",
        "stara technika laserunkowa",
        "laserunek",
        "akwarela",
        "rysunek",
        "ceramika",
        "scenografia",
        "sztuka polska",
        "obrazy dla dzieci",
        "wystrój pokoju dziecięcego",
        "historia sztuki",
        "historia rodziny artystów",
        "inwestycja kapitałowa",
    ],
    "en": [
        "paintings",
        "oil paintings",
        "oil painting",
        "oil on canvas",
        "canvas art",
        "old-master glazing",
        "glazing technique",
        "watercolour",
        "drawing",
        "ceramics",
        "stage design",
        "Polish art",
        "paintings for children",
        "children's paintings",
        "children's room decor",
        "history of art",
        "family art history",
        "capital investment",
    ],
    "de": [
        "Gemälde",
        "Ölgemälde",
        "Ölmalerei",
        "Ölgemälde auf Leinwand",
        "Lasurtechnik",
        "Lasurmalerei",
        "Aquarell",
        "Zeichnung",
        "Keramik",
        "Bühnenbild",
        "polnische Kunst",
        "Bilder für Kinder",
        "Kinderzimmer-Deko",
        "Kunstgeschichte",
        "Kapitalanlage",
    ],
    "fr": [
        "peintures",
        "peintures à l'huile",
        "peinture à l'huile",
        "peinture sur toile",
        "technique du glacis",
        "aquarelle",
        "dessin",
        "céramique",
        "scénographie",
        "art polonais",
        "tableaux pour enfants",
        "décoration de chambre d'enfant",
        "histoire de l'art",
        "investissement en capital",
    ],
    "zh": [
        "绘画",
        "油画",
        "布面油画",
        "罩染",
        "透明薄涂法",
        "釉彩技法",
        "水彩",
        "素描",
        "陶瓷",
        "舞台美术",
        "波兰艺术",
        "适合儿童的画",
        "儿童房装饰",
        "艺术史",
        "家族艺术史",
        "资本投资",
    ],
}

BOOT_SCRIPT = r"""<script id="krcha-boot">(function(){try{var q=new URLSearchParams(location.search);var demo=q.get("demo")==="1"||q.get("demo")==="true";if(demo)document.documentElement.classList.add("demo-fx");var path=location.pathname||"/";var m=path.match(/^\/(en|de|fr|zh)(?=\/|$)/i);var lang=m?m[1].toLowerCase():"pl";var qlang=(q.get("lang")||"").toLowerCase();var map={pl:"pl",en:"en",de:"de",fr:"fr",zh:"zh","zh-hans":"zh","zh-cn":"zh"};if(qlang&&map[qlang]&&map[qlang]!==lang){var dest=map[qlang]==="pl"?"/":"/"+map[qlang]+"/";q.delete("lang");var qs=q.toString();location.replace(dest+(qs?"?"+qs:"")+location.hash);return;}document.documentElement.lang=lang==="zh"?"zh-Hans":lang;}catch(e){}})();</script>"""

READLANG_NEW = """function readLang() {
    try {
      var m = (location.pathname || "/").match(/^\\\\/(en|de|fr|zh)(?=\\\\/|$)/i);
      if (m) return m[1].toLowerCase();
    } catch (e) {}
    var q = (qs().get("lang") || "").toLowerCase();
    if (q && LANGS[q]) return q === "zh-cn" || q === "zh-hans" ? "zh" : (q === "zh" ? "zh" : q);
    return "pl";
  }"""

# The above has too many backslashes if I'm not careful. I'll fix in Python after... 
# Actually I'll define readLang in the patcher function with a normal string.

BINDSWITCHERS_NEW = """function bindSwitchers() {
    decorateLangLinks();
    document.querySelectorAll(".lang-switch a[data-lang]").forEach(function (a) {
      a.addEventListener("click", function () {
        var lang = a.getAttribute("data-lang") || "";
        if (!LANGS[lang]) return;
        try { localStorage.setItem(LANG_KEY, lang === "zh-Hans" ? "zh" : lang); } catch (e) {}
      });
    });
    document.querySelectorAll(".currency-switch [data-currency]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var cur = (btn.getAttribute("data-currency") || "").toUpperCase();
        if (CURRENCIES.indexOf(cur) === -1 || cur === state.currency) return;
        state.currency = cur;
        persist();
        applyI18n();
        emit("krcha:currency");
      });
    });
  }

  function decorateLangLinks() {
    var hash = location.hash || "";
    var q = qs();
    var keep = [];
    var demo = q.get("demo");
    var cur = q.get("currency") || q.get("waluta");
    if (demo) keep.push("demo=" + encodeURIComponent(demo));
    if (cur) keep.push("currency=" + encodeURIComponent(String(cur).toUpperCase()));
    var suffix = (keep.length ? "?" + keep.join("&") : "") + hash;
    document.querySelectorAll(".lang-switch a[href]").forEach(function (a) {
      var base = a.getAttribute("data-lang-base") || (a.getAttribute("href") || "").split("?")[0].split("#")[0];
      if (!base) return;
      a.setAttribute("data-lang-base", base);
      a.setAttribute("href", base + suffix);
    });
  }"""

BOOT_FN_NEW = """function boot() {
    setDocLang();
    bindSwitchers();
    applyI18n();
    decorateLangLinks();
    fetchFx();
  }"""


def load_i18n_js() -> tuple[dict, str, str]:
    raw = I18N_JS.read_text(encoding="utf-8")
    m = re.search(r"window\.KRCHA_I18N_DATA\s*=\s*", raw)
    if not m:
        raise SystemExit("KRCHA_I18N_DATA not found")
    start = m.end()
    if raw[start] != "{":
        raise SystemExit("expected JSON object")
    depth = 0
    in_str = False
    esc = False
    end = None
    for j, ch in enumerate(raw[start:], start):
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
            continue
        if ch == '"':
            in_str = True
            continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                end = j + 1
                break
    data = json.loads(raw[start:end])
    prefix = raw[: m.start()]
    suffix = raw[end:]
    if suffix.startswith(";"):
        suffix = suffix[1:]
    return data, prefix, suffix


def attr_esc(value: str) -> str:
    # Escape for double-quoted HTML attributes; keep apostrophes literal
    # so French phrases such as "peintures à l'huile" stay greppable.
    return (
        value.replace("&", "&amp;")
        .replace('"', "&quot;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


def page_url(lang: str) -> str:
    return SITE + PATH[lang]


def json_ld(lang: str) -> dict:
    url = page_url(lang)
    in_lang = HTML_LANG[lang]
    return {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Person",
                "@id": SITE + "/#maria-krcha",
                "name": "Maria Krcha",
                "alternateName": "Maria Krcha-Radecka",
                "jobTitle": PERSON_JOB[lang],
                "description": DESCRIPTIONS[lang],
                "knowsAbout": KNOWS_ABOUT[lang],
                "url": SITE + "/",
            },
            {
                "@type": "WebSite",
                "name": TITLES[lang],
                "url": url,
                "inLanguage": in_lang,
                "description": DESCRIPTIONS[lang],
                "about": {"@id": SITE + "/#maria-krcha"},
            },
        ],
    }


def seo_head_block(lang: str) -> str:
    url = page_url(lang)
    title = TITLES[lang]
    desc = DESCRIPTIONS[lang]
    alts = []
    for L in LANGS:
        alts.append(
            f'<link rel="alternate" hreflang="{HREFLANG[L]}" href="{page_url(L)}"/>'
        )
    alts.append(f'<link rel="alternate" hreflang="x-default" href="{page_url("pl")}"/>')
    loc_alts = []
    for L in LANGS:
        if L == lang:
            continue
        loc_alts.append(
            f'<meta property="og:locale:alternate" content="{OG_LOCALE[L]}"/>'
        )
    ld = json.dumps(json_ld(lang), ensure_ascii=False, indent=2)
    return "\n".join(
        [
            f"<title>{attr_esc(title)}</title>",
            '<meta content="width=device-width, initial-scale=1" name="viewport"/>',
            f'<meta name="description" content="{attr_esc(desc)}"/>',
            f'<link rel="canonical" href="{url}"/>',
            *alts,
            '<meta property="og:type" content="website"/>',
            f'<meta property="og:url" content="{url}"/>',
            f'<meta property="og:title" content="{attr_esc(title)}"/>',
            f'<meta property="og:description" content="{attr_esc(desc)}"/>',
            f'<meta property="og:image" content="{SITE}/zasoby-w42/og/spirala-og-1200x630.jpg"/>',
            '<meta property="og:image:width" content="1200"/>',
            '<meta property="og:image:height" content="630"/>',
            f'<meta property="og:image:alt" content="{attr_esc(OG_IMAGE_ALT[lang])}"/>',
            f'<meta property="og:locale" content="{OG_LOCALE[lang]}"/>',
            *loc_alts,
            '<meta name="twitter:card" content="summary_large_image"/>',
            f'<meta name="twitter:title" content="{attr_esc(title)}"/>',
            f'<meta name="twitter:description" content="{attr_esc(desc)}"/>',
            f'<meta name="twitter:image" content="{SITE}/zasoby-w42/og/spirala-og-1200x630.jpg"/>',
            f'<script type="application/ld+json">\n{ld}\n</script>',
        ]
    )


def absolutize_paths(html: str) -> str:
    def url_sub(m: re.Match) -> str:
        quote, path = m.group(1), m.group(2)
        if path.startswith(("/", "http:", "https:", "data:", "//")):
            return m.group(0)
        return f"url({quote}/{path}{quote})"

    html = re.sub(r"url\((['\"]?)(zasoby-w42/[^'\")]+)\1\)", url_sub, html)

    def attr_sub(m: re.Match) -> str:
        attr, quote, path = m.group(1), m.group(2), m.group(3)
        if path.startswith(("/", "#", "http:", "https:", "mailto:", "data:", "javascript:")):
            return m.group(0)
        return f"{attr}={quote}/{path}"

    html = re.sub(
        r'\b(href|src|action|data-full)=(["\'])((?:zasoby-w42/|favicon\.ico|kontakt\.php))',
        attr_sub,
        html,
    )
    html = html.replace('fetch("kontakt.php"', 'fetch("/kontakt.php"')
    html = html.replace("fetch('kontakt.php'", "fetch('/kontakt.php'")
    return html


def patch_lang_switch_css(html: str) -> str:
    if ".lang-switch a" in html and ".lang-switch button,.lang-switch a" in html:
        return html
    html = html.replace(
        ".lang-switch button,.currency-switch button{",
        ".lang-switch button,.lang-switch a,.currency-switch button{",
    )
    html = html.replace(
        ".lang-switch button.is-active,.currency-switch button.is-active{",
        ".lang-switch button.is-active,.lang-switch a.is-active,.currency-switch button.is-active{",
    )
    return html


def lang_switcher_html(lang: str, dict_: dict) -> str:
    label = dict_["ui.lang"][lang]
    aria = attr_esc(label)
    parts = [
        f'<div aria-label="{aria}" class="lang-switch" role="navigation">',
        f'<span class="switch-label" data-i18n="ui.lang">{escape(label)}</span>',
    ]
    labels = [("pl", "pl", "PL"), ("en", "en", "EN"), ("de", "de", "DE"), ("fr", "fr", "FR"), ("zh", "zh-Hans", "中文")]
    for code, hreflang, text in labels:
        href = PATH[code]
        active = ' class="is-active"' if code == lang else ""
        parts.append(
            f'<a{active} href="{href}" hreflang="{hreflang}" lang="{hreflang}" data-lang="{code}">{text}</a>'
        )
    parts.append("</div>")
    return "".join(parts) if False else "\n".join(parts[:2] + parts[2:-1]) + "\n" + parts[-1]


def replace_lang_switcher(html: str, lang: str, dict_: dict) -> str:
    new = lang_switcher_html(lang, dict_)
    # Also update currency aria-label
    cur_label = dict_["ui.currency"][lang]
    html = re.sub(
        r'<div aria-label="[^"]*" class="currency-switch"',
        f'<div aria-label="{attr_esc(cur_label)}" class="currency-switch"',
        html,
        count=1,
    )
    pat = re.compile(
        r'<div aria-label="[^"]*" class="lang-switch" role="navigation">.*?</div>',
        re.S,
    )
    if not pat.search(html):
        raise SystemExit("lang-switch block not found")
    return pat.sub(new, html, count=1)


MANAGED_HEAD_PATTERNS = [
    r"<title>.*?</title>",
    r'<meta[^>]*name="viewport"[^>]*/?>',
    r'<meta[^>]*name="description"[^>]*/?>',
    r'<link[^>]*rel="canonical"[^>]*/?>',
    r'<link[^>]*rel="alternate"[^>]*/?>',
    r'<meta[^>]*property="og:[^"]+"[^>]*/?>',
    r'<meta[^>]*name="twitter:[^"]+"[^>]*/?>',
    r'<script type="application/ld\+json">.*?</script>',
]


def replace_head(html: str, lang: str) -> str:
    html = re.sub(r'(<html\s+lang=")[^"]*"', rf'\1{HTML_LANG[lang]}"', html, count=1, flags=re.I)
    # Remove managed tags (throughout head)
    head_end = html.find("</head>")
    if head_end < 0:
        raise SystemExit("no </head>")
    head, rest = html[:head_end], html[head_end:]
    for pat in MANAGED_HEAD_PATTERNS:
        head = re.sub(pat, "", head, flags=re.S)
    # Remove leftover boot script; re-insert later
    head = re.sub(r'<script id="krcha-boot">.*?</script>', "", head, flags=re.S)
    # Collapse excessive blank lines in the meta area only lightly
    head = re.sub(r"\n{3,}", "\n", head)
    block = seo_head_block(lang)
    # Insert after charset meta if present, else after <head>
    m = re.search(r"<meta charset=\"utf-8\"\s*/>", head, flags=re.I)
    if m:
        insert_at = m.end()
        head = head[:insert_at] + "\n" + block + "\n" + head[insert_at:]
    else:
        m = re.search(r"<head[^>]*>", head, flags=re.I)
        insert_at = m.end()
        head = head[:insert_at] + "\n" + block + "\n" + head[insert_at:]
    # Ensure boot script just before </head>
    rest = re.sub(r'<script id="krcha-boot">.*?</script>', "", rest, flags=re.S)
    # body data-lang
    rest = re.sub(
        r"<body\b([^>]*)>",
        lambda m: _set_body_lang(m.group(0), lang),
        rest,
        count=1,
        flags=re.I,
    )
    return head + BOOT_SCRIPT + rest


def _set_body_lang(tag: str, lang: str) -> str:
    if re.search(r'\bdata-lang="', tag):
        tag = re.sub(r'\bdata-lang="[^"]*"', f'data-lang="{lang}"', tag, count=1)
    else:
        tag = re.sub(r">$", f' data-lang="{lang}">', tag, count=1)
    return tag


def t(dict_: dict, key: str, lang: str) -> str | None:
    entry = dict_.get(key)
    if not entry:
        return None
    return entry.get(lang) or entry.get("pl")


def apply_i18n(html: str, lang: str, dict_: dict) -> str:
    def text_repl(m: re.Match) -> str:
        open_tag, key, text = m.group(1), m.group(2), m.group(3)
        val = t(dict_, key, lang)
        if val is None:
            return m.group(0)
        return open_tag + val

    html = re.sub(
        r'(<[^>]*\sdata-i18n="([^"]+)"[^>]*>)([^<]*)',
        text_repl,
        html,
    )

    def patch_tagged_attr(html: str, data_attr: str, target_attr: str) -> str:
        def repl(m: re.Match) -> str:
            tag = m.group(0)
            km = re.search(rf'\b{data_attr}="([^"]+)"', tag)
            if not km:
                return tag
            val = t(dict_, km.group(1), lang)
            if val is None:
                return tag
            if re.search(rf'\b{target_attr}="', tag):
                tag = re.sub(
                    rf'\b{target_attr}="[^"]*"',
                    f'{target_attr}="{attr_esc(val)}"',
                    tag,
                    count=1,
                )
            else:
                tag = re.sub(r"\s*/?>$", f' {target_attr}="{attr_esc(val)}"{tag[-2:] if tag.endswith("/>") else ">"}', tag, count=1)
                # The above can be messy if tag ends with />. Do it more carefully:
            return tag

        return re.sub(rf"<[^>]*\s{data_attr}=\"[^\"]+\"[^>]*>", repl, html)

    # Safer attribute patching
    def patch_attr(html: str, data_attr: str, target_attr: str) -> str:
        out = []
        last = 0
        for m in re.finditer(rf"<[^>]*\s{data_attr}=\"[^\"]+\"[^>]*>", html):
            out.append(html[last:m.start()])
            tag = m.group(0)
            km = re.search(rf'\b{data_attr}="([^"]+)"', tag)
            val = t(dict_, km.group(1), lang) if km else None
            if val is not None:
                if re.search(rf'\b{target_attr}="', tag):
                    tag = re.sub(
                        rf'\b{target_attr}="[^"]*"',
                        f'{target_attr}="{attr_esc(val)}"',
                        tag,
                        count=1,
                    )
                else:
                    if tag.endswith("/>"):
                        tag = tag[:-2] + f' {target_attr}="{attr_esc(val)}"/>'
                    elif tag.endswith(">"):
                        tag = tag[:-1] + f' {target_attr}="{attr_esc(val)}">'
            out.append(tag)
            last = m.end()
        out.append(html[last:])
        return "".join(out)

    html = patch_attr(html, "data-i18n-content", "content")
    html = patch_attr(html, "data-i18n-placeholder", "placeholder")
    html = patch_attr(html, "data-i18n-aria", "aria-label")
    html = patch_attr(html, "data-i18n-title", "title")

    # cart.close uses data-i18n on a button that also has aria-label
    # apply_i18n text already updates textContent; also sync aria-label if it's a close button
    # already handled when data-i18n-aria is present; cart.close has data-i18n + aria-label
    def sync_i18n_aria_from_text_key(m: re.Match) -> str:
        tag = m.group(0)
        if "data-i18n-aria=" in tag:
            return tag
        km = re.search(r'\bdata-i18n="([^"]+)"', tag)
        if not km:
            return tag
        val = t(dict_, km.group(1), lang)
        if val is None or "aria-label=" not in tag:
            return tag
        return re.sub(r'\baria-label="[^"]*"', f'aria-label="{attr_esc(val)}"', tag, count=1)

    html = re.sub(r"<[^>]*\sdata-i18n=\"[^\"]+\"[^>]*>", sync_i18n_aria_from_text_key, html)

    if lang != "pl":
        html = translate_tech_and_aria(html, lang, dict_)
    html = fill_img_alts(html)
    return html


def phrase_pairs(dict_: dict, lang: str) -> list[tuple[str, str]]:
    pairs: list[tuple[str, str]] = []
    seen = set()
    for pl, key in list(TECH_PHRASES) + list(EXTRA_TECH_ORDER):
        val = t(dict_, key, lang)
        if not val or (pl, val) in seen:
            continue
        seen.add((pl, val))
        pairs.append((pl, val))
    # Also map every dict pl->lang for titles (longest first), used in aria-labels
    title_pairs = []
    for key, entry in dict_.items():
        if not isinstance(entry, dict):
            continue
        pl = entry.get("pl") or ""
        val = entry.get(lang) or pl
        if pl and val and pl != val:
            title_pairs.append((pl, val))
    title_pairs.sort(key=lambda x: len(x[0]), reverse=True)
    return pairs, title_pairs


def apply_pairs(text: str, pairs: list[tuple[str, str]]) -> str:
    for src, dst in pairs:
        if src and src in text:
            text = text.replace(src, dst)
    return text


def translate_tech_and_aria(html: str, lang: str, dict_: dict) -> str:
    tech_pairs, title_pairs = phrase_pairs(dict_, lang)

    def trans_string(s: str) -> str:
        if not s:
            return s
        # prefixes first (longest already ordered)
        for src, table in ARIA_PREFIXES:
            if s.startswith(src) or src in s:
                s = s.replace(src, table[lang])
        s = apply_pairs(s, tech_pairs)
        s = apply_pairs(s, title_pairs)
        return s

    def tech_repl(m: re.Match) -> str:
        open_tag, body = m.group(1), m.group(2)
        return open_tag + trans_string(body)

    html = re.sub(
        r'(<[^>]*class="[^"]*\bjs-tech-text\b[^"]*"[^>]*>)([^<]*)',
        tech_repl,
        html,
    )

    # aria-label on any element
    def aria_repl(m: re.Match) -> str:
        prefix, val, suffix = m.group(1), m.group(2), m.group(3)
        return prefix + attr_esc(trans_string(val)) + suffix

    html = re.sub(r'(\baria-label=")([^"]*)(")', aria_repl, html)
    return html


def fill_img_alts(html: str) -> str:
    out = []
    last = 0
    for m in re.finditer(r"<img\b[^>]*>", html, flags=re.I):
        out.append(html[last:m.start()])
        tag = m.group(0)
        before = html[max(0, m.start() - 1200) : m.start()]
        # nearest aria-label before the img (typically the wrapping .photo)
        labels = re.findall(r'\baria-label="([^"]*)"', before)
        alt = labels[-1] if labels else ""
        if re.search(r'\balt="', tag):
            tag = re.sub(r'\balt="[^"]*"', f'alt="{attr_esc(alt)}"', tag, count=1)
        else:
            if tag.endswith("/>"):
                tag = tag[:-2] + f' alt="{attr_esc(alt)}"/>'
            else:
                tag = tag[:-1] + f' alt="{attr_esc(alt)}">'
        out.append(tag)
        last = m.end()
    out.append(html[last:])
    return "".join(out)


def write_i18n_js(data: dict, prefix: str, suffix: str) -> None:
    # Patch runtime
    # Fix READLANG — use a clean function
    readlang = """function readLang() {
    try {
      var m = (location.pathname || "/").match(/^\\/(en|de|fr|zh)(?=\\/|$)/i);
      if (m) return m[1].toLowerCase();
    } catch (e) {}
    var q = (qs().get("lang") || "").toLowerCase();
    if (q && LANGS[q]) return q === "zh-cn" || q === "zh-hans" ? "zh" : (q === "zh" ? "zh" : q);
    return "pl";
  }"""
    if "function readLang()" not in suffix:
        raise SystemExit("readLang missing")
    suffix, n = re.subn(
        r"function readLang\(\) \{.*?\n  \}",
        readlang,
        suffix,
        count=1,
        flags=re.S,
    )
    if n != 1:
        raise SystemExit(f"readLang replace count={n}")

    if "function decorateLangLinks" not in suffix:
        suffix, n = re.subn(
            r"function bindSwitchers\(\) \{.*?\n  \}",
            BINDSWITCHERS_NEW,
            suffix,
            count=1,
            flags=re.S,
        )
        if n != 1:
            raise SystemExit(f"bindSwitchers replace count={n}")
    suffix, n = re.subn(
        r"function boot\(\) \{.*?\n  \}",
        BOOT_FN_NEW,
        suffix,
        count=1,
        flags=re.S,
    )
    if n != 1:
        raise SystemExit(f"boot replace count={n}")

    # Always rewrite TECH_PHRASES so the runtime list matches the build list.
    phrases = list(TECH_PHRASES) + list(EXTRA_TECH_ORDER)
    seen = set()
    rows = []
    for pl, key in phrases:
        if (pl, key) in seen:
            continue
        seen.add((pl, key))
        rows.append(f'    {json.dumps([pl, key], ensure_ascii=False)}')
    array = "var TECH_PHRASES = [\n" + ",\n".join(rows) + "\n  ]"
    suffix, n = re.subn(
        r"var TECH_PHRASES = \[.*?\n  \]",
        array,
        suffix,
        count=1,
        flags=re.S,
    )
    if n != 1:
        raise SystemExit(f"TECH_PHRASES rewrite count={n}")

    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    text = prefix + "window.KRCHA_I18N_DATA = " + payload + ";" + suffix
    I18N_JS.write_text(text, encoding="utf-8")


def write_sitemap() -> None:
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"',
        '        xmlns:xhtml="http://www.w3.org/1999/xhtml">',
    ]
    for lang in LANGS:
        lines.append("  <url>")
        lines.append(f"    <loc>{page_url(lang)}</loc>")
        for L in LANGS:
            lines.append(
                f'    <xhtml:link rel="alternate" hreflang="{HREFLANG[L]}" href="{page_url(L)}"/>'
            )
        lines.append(
            f'    <xhtml:link rel="alternate" hreflang="x-default" href="{page_url("pl")}"/>'
        )
        lines.append("  </url>")
    lines.append("</urlset>")
    lines.append("")
    (ROOT / "sitemap.xml").write_text("\n".join(lines), encoding="utf-8")


def update_robots() -> None:
    path = ROOT / "robots.txt"
    text = path.read_text(encoding="utf-8") if path.exists() else "User-agent: *\nAllow: /\n"
    if "Sitemap:" not in text:
        if not text.endswith("\n"):
            text += "\n"
        text += "Sitemap: https://krcha.art/sitemap.xml\n"
    path.write_text(text, encoding="utf-8")



_ASSET_VER_RE = re.compile(
    r'((?:src|href)=")(/zasoby-w42/[^"?]+\.(?:js|css))(?:\?v=[^"]*)?(")'
)

# Shop images whose names stayed the same after a content change. Browsers
# keep them for max-age=2592000, immutable, so HTML must carry ?v=<hash>.
IMAGE_CACHE_BUST = (
    "zasoby-w42/obrazy/zima-slimak-800.jpg",
    "zasoby-w42/obrazy/zima-slimak-full.jpg",
    "zasoby-w42/obrazy/zima-ryby-800.jpg",
    "zasoby-w42/obrazy/zima-ryby-full.jpg",
    "zasoby-w42/obrazy/zima-koparka-800.jpg",
    "zasoby-w42/obrazy/zima-koparka-full.jpg",
    "zasoby-w42/obrazy/zima-zurawie-800.jpg",
    "zasoby-w42/obrazy/zima-zurawie-full.jpg",
    "zasoby-w42/obrazy/zima-auto-800.jpg",
    "zasoby-w42/obrazy/zima-auto-full.jpg",
    "zasoby-w42/obrazy/bajkowa-zima-800.jpg",
    "zasoby-w42/obrazy/bajkowa-zima-full.jpg",
    "zasoby-w42/obrazy/zima-z-rowerami-800.jpg",
    "zasoby-w42/obrazy/zima-z-rowerami-full.jpg",
)


def file_short_hash(path: Path, length: int = 10) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:length]


def apply_cache_bust(html: str) -> str:
    """Append ?v=<content hash> to JS/CSS and to versioned image references."""

    def repl(m: re.Match) -> str:
        url_path = m.group(2)
        fs_path = ROOT / url_path.lstrip("/")
        if not fs_path.is_file():
            return m.group(0)
        ver = file_short_hash(fs_path)
        return f"{m.group(1)}{url_path}?v={ver}{m.group(3)}"

    html = _ASSET_VER_RE.sub(repl, html)

    for rel in IMAGE_CACHE_BUST:
        fs_path = ROOT / rel
        if not fs_path.is_file():
            continue
        ver = file_short_hash(fs_path)
        url_path = "/" + rel
        html = re.sub(
            re.escape(url_path) + r"(?:\?v=[0-9a-fA-F]+)?",
            url_path + f"?v={ver}",
            html,
        )
    return html


def update_htaccess() -> None:
    path = ROOT / ".htaccess"
    text = path.read_text(encoding="utf-8")
    # Keep JS/CSS cache short so an old HTML tab without ?v= does not hold
    # a stale i18n dictionary for a week (previous max-age was 604800).
    shortened = text.replace(
        'Header set Cache-Control "public, max-age=604800"',
        'Header set Cache-Control "public, max-age=3600"',
        1,
    )
    if shortened != text:
        text = shortened
        path.write_text(text, encoding="utf-8")
    rule = "  RewriteRule ^(en|de|fr|zh)$ /$1/ [R=301,L]"
    if "RewriteRule ^(en|de|fr|zh)$" in text:
        return
    # Insert after RewriteEngine On in the existing HTTPS block if present
    if "RewriteEngine On" in text:
        text = text.replace("RewriteEngine On", "RewriteEngine On\n" + rule, 1)
    else:
        text += (
            "\n<IfModule mod_rewrite.c>\n"
            "  RewriteEngine On\n"
            + rule
            + "\n</IfModule>\n"
        )
    path.write_text(text, encoding="utf-8")


def update_readme() -> None:
    path = ROOT / "README.md"
    text = path.read_text(encoding="utf-8")
    # Refresh the language section intro if still describing JS-only switching
    old = (
        "Przełączniki w nagłówku: **PL | EN | DE | FR | 中文** oraz **EUR | PLN | USD** "
        "(niezależnie od języka). Domyślnie polski i euro."
    )
    new = (
        "Wersje językowe mają osobne adresy: [/](https://krcha.art/) (PL, domyślna), "
        "[/en/](https://krcha.art/en/), [/de/](https://krcha.art/de/), "
        "[/fr/](https://krcha.art/fr/), [/zh/](https://krcha.art/zh/). "
        "Przełącznik języka prowadzi na te adresy. Waluta (**EUR | PLN | USD**) jest niezależna od języka. "
        "Domyślnie polski i euro. Strony językowe buduje `python3 tools/build_lang.py` "
        "(szablon to polski `index.html` i słownik w `zasoby-w42/i18n-currency.js`)."
    )
    if old in text:
        text = text.replace(old, new)
        path.write_text(text, encoding="utf-8")


def apply_dict_overrides(data: dict) -> None:
    d = data.setdefault("dict", {})
    # SEO title/description used by JS setDocLang — keep in sync with static head
    d["doc.title"] = dict(TITLES)
    d["doc.desc"] = dict(DESCRIPTIONS)
    for key, trans in BODY_OVERRIDES.items():
        d[key] = dict(trans)
    for key, trans in EXTRA_PHRASES.items():
        d[key] = dict(trans)


def build() -> None:
    data, prefix, suffix = load_i18n_js()
    apply_dict_overrides(data)
    write_i18n_js(data, prefix, suffix)

    source = INDEX.read_text(encoding="utf-8")
    # If a previous build already translated root away from Polish, we still
    # treat root as the template; keys data-i18n let us restore PL first.
    template = absolutize_paths(source)
    template = patch_lang_switch_css(template)
    # After write_i18n_js so the hash matches the file we just wrote.
    template = apply_cache_bust(template)

    dict_ = data["dict"]
    for lang in LANGS:
        html = template
        html = replace_lang_switcher(html, lang, dict_)
        html = replace_head(html, lang)
        html = apply_i18n(html, lang, dict_)
        # Final safety: exactly one meta description
        descs = re.findall(r'<meta[^>]*name="description"[^>]*>', html)
        if len(descs) != 1:
            raise SystemExit(f"{lang}: expected 1 description, found {len(descs)}")
        if "wariant 42" in html.lower():
            # allowed only if it slipped into a comment; fail if in title/visible head
            head = html[: html.find("</head>")]
            if "wariant 42" in head.lower():
                raise SystemExit(f"{lang}: 'wariant 42' still in head")
        out = INDEX if lang == "pl" else (ROOT / lang / "index.html")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html, encoding="utf-8")
        print(f"wrote {out.relative_to(ROOT)} ({len(html)} bytes, lang={HTML_LANG[lang]})")

    write_sitemap()
    update_robots()
    update_htaccess()
    update_readme()
    print("wrote sitemap.xml, robots.txt, .htaccess, README.md")


if __name__ == "__main__":
    try:
        build()
    except Exception as exc:
        print("BUILD FAILED:", exc, file=sys.stderr)
        raise
