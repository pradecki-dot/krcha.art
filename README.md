# Krcha Art

Statyczna strona galerii i sklepu **Maria Krcha** (wariant 42, „Ciemna galeria”) przeznaczona do publikacji pod domeną [krcha.art](https://krcha.art).

W ofercie są wyłącznie prace Marii Krcha. Emil Krcha (brat dziadka Marii, jej dziadek stryjeczny) jest wspomniany w biogramie; jego obrazy nie są przedmiotem sprzedaży.

## Zawartość

- `index.html` — kompletna strona (katalog, o artystce, zamówienie, inspiracje AI, koszyk-makieta, karta pracy)
- `zasoby-w42/` — obrazy (wersje web), fonty używane przez stronę, skrypt języków i walut, grafiki z działu Inspiracje AI
- `.htaccess` — UTF-8, `DirectoryIndex`, cache obrazów/fontów/JS, gzip, przekierowanie HTTP→HTTPS
- `robots.txt`

## Język i waluta

Przełączniki w nagłówku: **PL | EN | DE | FR | 中文** oraz **EUR | PLN | USD** (niezależnie od języka). Domyślnie polski i euro.

W zwykłym widoku ceny są podawane **na zapytanie** — na stronie nie ma kwot. Przeliczanie walut można obejrzeć wyłącznie w trybie demonstracyjnym: dodaj `?demo=1` do adresu (np. `https://krcha.art/?demo=1`). Kwoty demo są przykładowe, ustawione w euro i przeliczane według bieżącego kursu Frankfurter (EBC). Nie stanowią oferty. Kurs jest cache’owany w przeglądarce na 12 godzin; gdy kurs jest niedostępny, kwota zostaje w EUR z odpowiednią adnotacją.

Tłumaczenia interfejsu i biogramu są maszynowe i warto je sprawdzić natywnie.

## Wdrożenie na OVH (hosting WWW)

1. Włącz certyfikat SSL (Let’s Encrypt) dla domeny `krcha.art` i ewentualnie `www`.
2. Wgraj **zawartość tego katalogu** do katalogu WWW (np. `www/`), tak aby `index.html` i folder `zasoby-w42/` leżały w korzeniu domeny.
3. Nie wgrywaj katalogu `.git`.
4. Jeśli pojawi się pętla przekierowań HTTP↔HTTPS (zanim SSL zacznie działać), zakomentuj blok `RewriteRule` w `.htaccess`.
5. Po publikacji otwórz `https://krcha.art/`, sprawdź język, walutę i podgląd `?demo=1`.

Strona jest całkowicie statyczna (HTML + CSS + JS). Nie wymaga bazy danych ani backendu. Formularz zapytania jest makietą i nic nie wysyła — adres kontaktowy sklepu trzeba jeszcze uzupełnić.

## Licencja materiałów

Prace Marii Krcha oraz zdjęcia na stronie są materiałami artystki / rodziny. Nie kopiować i nie publikować poza tą witryną bez zgody.
