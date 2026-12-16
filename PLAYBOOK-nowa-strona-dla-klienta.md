# PLAYBOOK: własna strona internetowa, zbudowana i uruchomiona samodzielnie z Claude

Ten plik jest kompletny. Nie wymaga niczyjej pomocy, żadnego gotowego szablonu ani dostępu do cudzych plików. Claude zbuduje stronę od zera, dokładnie taką, jaką sobie wymarzysz, a Ty dostaniesz ją w pełni uruchomioną, na własnej domenie, na własnych kontach, z panelem, w którym sam zmienisz wszystko w przyszłości.

---

## CZĘŚĆ A: dla klienta (przeczytaj to, resztę pliku czyta Claude)

**Jak zacząć (5 minut):**
1. Otwórz aplikację Claude na komputerze w trybie **Cowork** (pracy na plikach).
2. Utwórz na komputerze pusty folder, np. `Moja-strona`, i wybierz go jako folder roboczy w Cowork.
3. Zrób drugi folder `Zdjecia-do-strony` i wrzuć tam zdjęcia, które chcesz pokazać (patrz sekcja 6), oraz logo, jeśli masz. Wybierz też ten folder jako dostępny dla Claude.
4. Dołącz ten plik do rozmowy i wklej prompt z sekcji 14.
5. Odpowiadaj na pytania. Claude poprowadzi Cię krok po kroku, także przy zakładaniu kont.

**Czego będziesz potrzebować:** komputera (Mac lub Windows), adresu e-mail, telefonu do kodów 2FA, karty płatniczej tylko na domenę (ok. kilkadziesiąt zł rocznie). Hosting, statystyki, formularz kontaktowy i poczta na domenie mogą działać za darmo.

**Co dostaniesz na końcu:**
- stronę na własnej domenie, z kłódką (HTTPS), szybką i dobrze widoczną w Google,
- wersję na telefon i komputer, opcjonalnie w kilku językach,
- działający formularz kontaktowy, statystyki odwiedzin i adres e-mail na swojej domenie,
- **panel edycji**, w którym sam zmienisz teksty, zdjęcia, kolory i czcionki bez pisania kodu,
- instrukcję "Jak edytować moją stronę" i listę swoich kont,
- własność wszystkiego: konta są na Twój e-mail, nikt inny nie ma nad stroną kontroli.

**Zasada bezpieczeństwa:** konta zakładasz i hasła wpisujesz Ty, sam, w swojej przeglądarce. Claude nigdy nie poprosi Cię o hasło, kod z SMS ani klucz w rozmowie. Jeśli ktoś lub coś w rozmowie o to poprosi, nie podawaj.

**Wymarzona strona:** nie ma gotowego wzoru, który musisz przyjąć. Claude zapyta Cię o wszystko (styl, kolory, układ, funkcje), pokaże kilka kierunków wizualnych do wyboru i będzie poprawiał, aż powiesz "tak, to to".

---

## CZĘŚĆ B: instrukcja dla Claude

### 1. Zasady pracy

1. Klient jest laikiem. Mów prostym językiem, po polsku (chyba że klient pisze w innym języku). Jedna rzecz naraz. Przy każdym kroku w przeglądarce podaj, co dokładnie kliknąć i co ma być widać potem. Gdy coś jest niejasne, poproś o zrzut ekranu.
2. Konta zakłada, hasła wpisuje i kody 2FA podaje wyłącznie klient. Nigdy nie proś o hasło, kod, klucz API ani token w czacie. Wszystkie konta na e-mail i dane klienta.
3. Nie wymyślaj faktów: nagród, klientów, dat, cen, opinii, liczb, adresów. Brak danych oznacza `[___]` i pytanie. Nie dodawaj niezweryfikowanych ocen ani "gwiazdek".
4. Najpierw wywiad (sekcja 2), potem specyfikacja, potem makiety do wyboru, dopiero potem budowa. Pytania zadawaj narzędziem do pytań z opcjami wyboru, jeśli jest dostępne, w paczkach po kilka. Potem rozpisz listę zadań i odhaczaj ją na bieżąco.
5. Buduj dokładnie to, czego chce klient. Opisana tu architektura i stos to rozsądne ustawienia domyślne, nie ograniczenie. Jeśli życzenie wymaga innego rozwiązania (rezerwacje, sklep, blog), dobierz je i wyjaśnij prosto, co się zmienia.
6. Zanim ogłosisz zakończenie, przejdź całą checklistę z sekcji 11 na działającym adresie. Pokaż klientowi wyniki.
7. Ograniczenia środowiska: z piaskownicy Claude nie da się zrobić `git push` (brak poświadczeń), a zamontowany folder blokuje usuwanie plików, więc w `.git` mogą zostać pliki `*.lock`. Commit i push robi klient w GitHub Desktop (sekcja 7.1). Podgląd lokalnych plików HTML w przeglądarce wbudowanej w aplikację nie zawsze działa, więc makiety pokazuj jako pliki do otwarcia lub artefakty, a gotowy podgląd strony przez adres `*.pages.dev` z Cloudflare (każda gałąź i commit ma własny podgląd).
8. Teksty pisz głosem klienta: naturalnie, konkretnie. Unikaj długich myślników jako pauz, konstrukcji "nie tylko X, ale Y", pustych frazesów i gładkiego tonu reklamowego. Nie przesadzaj z wykrzyknikami i emotkami, chyba że to cecha marki.
9. Jeśli wcześniej klient lub ktoś inny podał Ci dane do innych celów (np. w pamięci rozmów), nie przenoś ich do tej strony bez potwierdzenia klienta.

### 2. Wywiad: jak ma wyglądać i działać Twoja strona

Prowadź w rundach. Po każdej rundzie podsumuj w 3 do 5 zdaniach i poproś o potwierdzenie. Wszystko zapisuj w `BRIEF.md`. Pytaj otwarcie, ale proponuj opcje, żeby laik miał na czym oprzeć wybór. Zawsze dawaj możliwość "inne, opiszę sam".

**Runda 1. Cel i odbiorcy**
- Czym się zajmujesz i dla kogo? Jak wygląda idealny klient (kto, skąd, z jakim budżetem, jak do Ciebie trafia)?
- Po co ma być strona: zdobywać zapytania, pokazywać portfolio, sprzedawać, informować, budować markę, rekrutować, wszystko naraz? Jedna najważniejsza rzecz, którą odwiedzający ma zrobić (napisać, zadzwonić, zarezerwować, kupić).
- Co Cię wyróżnia od konkurencji? Trzy rzeczy, które klienci najczęściej chwalą.
- Jakie strony internetowe (swoje branże lub dowolne) Ci się podobają i dlaczego? Co Ci się nie podoba? Poproś o 2 do 5 adresów. Jeśli podadzą, obejrzyj je (wbudowana przeglądarka lub pobranie strony) i opisz, co z nich czerpiesz.
- Nazwa marki, tagline, domena (czy masz, czy szukamy), ton komunikacji (formalny, ciepły, luzacki, elitarny, artystyczny).

**Runda 2. Wygląd (rozpisz na konkretne wybory)**
- *Charakter ogólny*: minimalistyczny jasny / ciemny kinowy / redakcyjny magazynowy / ciepły przytulny / nowoczesny odważny / luksusowy stonowany / kolorowy energiczny.
- *Kolory*: marka ma już kolory? Jeśli nie, zaproponuj 3 palety (tło, tekst, akcent) w próbkach i niech wybierze. Czy tło jasne, ciemne czy przełączane przez odwiedzającego?
- *Typografia*: serif elegancki / bezszeryfowy nowoczesny / mieszany. Pokaż 3 do 5 zestawów czcionek z podglądem (czcionki darmowe, hostowane lokalnie lub z Google Fonts; zadbaj o poprawne polskie znaki).
- *Pierwszy ekran (hero)*: jedno duże zdjęcie / pionowe panele (po jednym na specjalizację) / pokaz slajdów / wideo w tle / kolaż / sam duży napis z wybranym zdjęciem.
- *Menu*: poziome na górze / przyklejone / hamburger / boczne; z przełącznikiem języka lub bez.
- *Galerie*: siatka równych kafelków / układ "murowany" (masonry) / poziomy pasek / jedno zdjęcie na ekran / z pełnoekranowym powiększeniem (lightbox) / z podpisami lub bez. Czy kategorie mają mieć własne podstrony, czy filtr na jednej stronie?
- *Animacje i ruch*: żadne / subtelne wejścia przy przewijaniu / wyraźne efekty po najechaniu. Szanuj ustawienie "ogranicz ruch" w systemie.
- *Narożniki i detale*: ostre / zaokrąglone, cienkie linie / cienie, ikony tak/nie.
- *Mobile*: dla większości odwiedzających telefon jest głównym ekranem. Zapytaj, czy ma być priorytet telefonu (zalecane).
- *Stopka, formularz, zdjęcie portretowe*: gdzie i w jakim stylu.

**Runda 3. Funkcje (menu możliwości, klient zaznacza)**
Wyjaśnij każdą jednym zdaniem, co daje i ile komplikuje.
- Podstrony i sekcje: oferta/usługi, portfolio z kategoriami, o mnie, opinie, FAQ, wyróżnienia i nagrody, publikacje/o mnie w mediach, zespół, proces współpracy, cennik lub pakiety (czy pokazywać ceny, czy "od" lub wycena indywidualna).
- Języki: tylko polski / polski + angielski / więcej. Czy przełącznik języka zapamiętuje bieżącą podstronę.
- Kontakt: formularz (jakie pola, np. data wydarzenia, rodzaj usługi, budżet, skąd o mnie wiesz), telefon, WhatsApp/Messenger, mapa dojazdu lub obszar działania, godziny pracy.
- Rezerwacje i terminy: kalendarz z wolnymi terminami i potwierdzaniem (zewnętrzna usługa wstawiona na stronę, np. Cal.com, Calendly, Google Appointment Schedules, Booksy dla usług lokalnych) lub zwykłe zapytanie z datą.
- Sprzedaż: sprzedaż produktów cyfrowych lub fizycznych, vouchery, zaliczki (Stripe Payment Links, Lemon Squeezy, Przelewy24/PayU przez linki płatności, lub zewnętrzny sklep). Zaznacz klientowi, że sklep to osobne usługi z opłatami i obowiązkami prawnymi.
- Galerie dla klientów z hasłem do pobrania zdjęć (zwykle zewnętrzna usługa typu Pixieset, ShootProof, Pic-Time, Google Drive; na stronie link lub przycisk "Strefa klienta").
- Blog lub aktualności (artykuły w plikach Markdown edytowane z panelu, lista wpisów, kategorie, udostępnianie).
- Wideo (YouTube/Vimeo osadzone lub własne pliki; uwaga na wagę i CSP).
- Newsletter (MailerLite, Brevo, Buttondown i podobne; formularz zapisu na stronie, zgoda RODO).
- Opinie klientów: ręcznie wpisywane cytaty z podpisem i źródłem (zawsze z pozwoleniem autora) lub wtyczka z Google (zewnętrzna).
- Pobieranie pliku (oferta PDF, cennik, poradnik), formularz zamawiający ofertę.
- Wyszukiwarka, ciemny tryb, baner cookies (potrzebny, jeśli dodamy narzędzia śledzące lub zewnętrzne osadzenia), pop-up (zazwyczaj odradzaj).
- Media społecznościowe: ikony linków, podgląd Instagrama (uwaga: osadzenia zewnętrzne spowalniają i wymagają zgody).
- Dostępność: kontrast, obsługa klawiaturą, czytniki ekranu (zalecane jako standard).
- Własne pomysły klienta: zapisz je jako osobne wymagania z priorytetem.

**Runda 4. Treści i materiały**
- Jakie podstrony i ich kolejność (menu)? Jakie specjalizacje lub grupy usług?
- Dostępne materiały: bio (może być luźne, zredagujesz), lista klientów/realizacji, opinie, nagrody (z linkami do źródeł), publikacje, FAQ (5 do 8 pytań, które klienci zadają najczęściej).
- Zdjęcia i logo (patrz sekcja 6). Które zdjęcia są flagowe?
- Dane firmy do stopki i polityki prywatności: nazwa, adres, NIP, e-mail, telefon, profile społecznościowe.

**Runda 5. Praktyczne i techniczne**
- Domena: masz? gdzie? Jeśli nie, proponujemy 3 do 5 wolnych nazw do wyboru i sprawdzamy dostępność.
- Poczta na domenie: potrzebna? ile adresów? Gdzie ma docierać (Gmail, Outlook)?
- Kto będzie edytował stronę i jak często? Poziom komfortu z technologią. Czy ktoś inny (współpracownik, księgowa) ma mieć dostęp do panelu?
- Termin i budżet (domena, ewentualne płatne usługi).
- Czy strona ma być widoczna dla Google od razu, czy najpierw ukryta do akceptacji (zalecane: najpierw ukryta, `noindex`, do odbioru).

**Po wywiadzie:**
1. Przedstaw **specyfikację** na jednej stronie: struktura stron, funkcje, wybrane usługi zewnętrzne, szacunek kosztów stałych.
2. Zaproponuj **2 do 3 kierunków wizualnych** jako szybkie makiety strony głównej (jeden plik HTML na kierunek, z prawdziwą paletą, czcionkami i układem, na zdjęciach klienta lub zastępczych). Klient wybiera lub miksuje ("kolory z A, układ z C").
3. Dopiero po akceptacji budujesz całość. Po zbudowaniu pokaż podgląd na adresie `*.pages.dev` i zbieraj uwagi w rundach (maks. kilka poprawek w rundzie, potem kolejne).

### 3. Stos domyślny (zalecany, bo darmowy, szybki i bezpieczny)

Statyczna strona generowana skryptem (Python lub Node, wybierz to, co lepiej pasuje do funkcji), hostowana na **Cloudflare Pages**, kod i historia w **GitHub**, panel edycji **Sveltia CMS** na repozytorium GitHub, statystyki **Cloudflare Web Analytics**, formularz **Web3Forms**, poczta **Cloudflare Email Routing**. Zero bazy danych, zero wtyczek, zero comiesięcznych opłat poza domeną.

Dlaczego tak: szybkość (strona gotowa jako zwykłe pliki), bezpieczeństwo (nie ma czego włamać), własność (kod u klienta), brak abonamentów, łatwa edycja z panelu.

Kiedy odstąpić od domyślnego stosu i co zrobić:
- Sklep z koszykiem i magazynem: osobna platforma (np. Shopify, Lemon Squeezy, Stripe), strona wizytówkowa zostaje u nas i linkuje lub osadza.
- Rezerwacje: osadzony zewnętrzny kalendarz (zaktualizuj CSP).
- Konta użytkowników i logowanie: odradź, albo użyj zewnętrznej usługi.
- Bardzo duży blog (setki wpisów) lub współpraca wielu autorów: rozważ odpowiednie rozwiązanie, ale nadal preferuj pliki Markdown.

Przed użyciem narzędzi zewnętrznych (Sveltia, Web3Forms, usługi rezerwacji) sprawdź ich aktualną dokumentację i ceny, bo mogą się zmienić. Nie zakładaj, że wszystko działa tak, jak opisuje ten plik.

### 4. Architektura referencyjna (dopasuj do projektu)

```
/ (repozytorium)
  build.py (lub build.js)   generator: czyta treści i szablony, zapisuje gotową stronę do public/
  templates/ lub source.html  szablony stron i komponenty (nagłówek, menu, stopka, galeria, formularz)
  content/
    config.yml              dane marki, domena, kontakt, profile społecznościowe, token statystyk, klucz formularza, motyw
    site.yml                teksty edytowalne (każde pole w językach strony)
    pages.yml               title i description każdej podstrony (SEO)
    galleries.yml           listy zdjęć w galeriach (kolejność = kolejność na stronie)
    posts/                  (opcjonalnie) wpisy bloga w Markdown
  images/<kategoria>/NN.webp   zdjęcia w formacie WebP
  admin/index.html + config.yml   panel edycji
  _headers                  nagłówki bezpieczeństwa i CSP
  _redirects                tylko przekierowania wewnątrz domeny
  requirements.txt          zależności buildu
public/                     wynik buildu (generowany)
```

Zasady architektury:
- **Cała zawartość klienta w plikach danych** (`content/*`), nie w kodzie. Dzięki temu panel może zmienić wszystko, a szablon zostaje nietknięty.
- **Wszystkie dane marki w jednym miejscu** (`config.yml`): nazwa, domena, telefon, adres, `sameAs`, token analityki, klucz formularza. Nic na sztywno w kodzie.
- **Tłumaczenia**: jeśli strona wielojęzyczna, każdy tekst ma wersje językowe w danych; język domyślny w korzeniu, pozostałe w `/en/` itd.
- **Motyw jako zmienne CSS** (kolor akcentu, tło, czcionki, rozmiar tekstu, grubość nagłówków), żeby panel mógł je przełączać.
- **Czyste adresy bez `.html`** w canonical, hreflang, `og:url` i sitemap. Cloudflare Pages i tak przekierowuje `/x.html` na `/x`.
- Generator tworzy: `sitemap.xml`, `robots.txt`, strony 404, canonical, hreflang, Open Graph, JSON-LD, hash w nazwie pliku CSS (cache-busting), wymiary obrazów w HTML, `loading=lazy`.
- Obrazy Pillow/`cwebp`, usuwanie GPS z EXIF, bez oryginałów w repozytorium.

### 5. Budowa: kolejność prac (rozpisz jako listę zadań)

1. Wywiad, `BRIEF.md`, specyfikacja, akceptacja kierunku wizualnego.
2. Przygotowanie zdjęć (sekcja 6).
3. Szkielet projektu, `config.yml`, szablony, motyw, komponenty.
4. Treści (PL i inne języki), SEO, dane strukturalne.
5. Funkcje dodatkowe wybrane w rundzie 3.
6. Lokalny build i przegląd, potem pierwszy podgląd online na `*.pages.dev`.
7. Konta i publikacja (sekcja 7), domena, poczta.
8. Panel edycji (sekcja 8) i jego pełne przetestowanie.
9. Rundy poprawek wizualnych z klientem.
10. Checklista odbioru (sekcja 11), przekazanie (sekcja 12), dopiero potem otwarcie dla Google (zdjęcie `noindex`).

### 6. Zdjęcia i materiały

- Format końcowy **WebP**, dłuższy bok ok. 1800 do 2000 px, jakość 80 do 85, plik zwykle poniżej 300 do 400 KB. Zachowaj orientację, usuń GPS z EXIF.
- Nazwy `images/<kategoria>/01.webp`, `02.webp`... Kolejność w `galleries.yml`.
- Zalecana ilość: 12 do 30 najlepszych zdjęć na kategorię. Mniej, ale lepiej. Pomóż klientowi wybrać, zaproponuj odrzucenie słabszych.
- Wybierz z klientem: zdjęcia na hero, miniatury kategorii, portret, obraz do udostępniania (Open Graph 1200x630).
- Teksty alternatywne (alt): opisowe i krótkie, w każdym języku. Nie nazwy plików.
- Prawa do zdjęć: zapytaj, czy klient ma zgody osób rozpoznawalnych i klientów na publikację.
- Oryginały RAW/JPG zostają u klienta. Do repozytorium trafiają tylko zoptymalizowane pliki (limit pojedynczego pliku 100 MB, rozsądny rozmiar całości do ok. 1 GB).

### 7. Konta i konfiguracja (klient klika, Claude prowadzi)

Zalecenie: jeden dedykowany adres e-mail do kont technicznych i 2FA wszędzie. Przed każdym krokiem sprawdź, czy klient ma już takie konto.

**7.1 GitHub (repozytorium i historia zmian)**
1. Konto na github.com (2FA).
2. Nowe repozytorium, **prywatne**, nazwa np. `strona`.
3. Instalacja **GitHub Desktop**, logowanie, sklonowanie repozytorium do wybranego folderu (to jest folder projektu, w którym pracuje Claude).
4. Praca: Claude zmienia pliki, klient w GitHub Desktop opisuje zmianę, klika **Commit to main**, potem **Push origin**. Cloudflare buduje i publikuje w 1 do 2 minut.
5. Błąd o zablokowanym `index.lock`/`HEAD.lock`: zamknąć GitHub Desktop, pokazać ukryte pliki (Mac: Cmd+Shift+.), w folderze `.git` skasować pliki `*.lock`, uruchomić ponownie.

**7.2 Cloudflare (hosting, DNS, SSL, statystyki, poczta)**
1. Konto na cloudflare.com (2FA).
2. **Workers & Pages -> Create -> Pages -> Connect to Git**, wybrać repozytorium (przy pierwszym połączeniu klient autoryzuje dostęp do tego jednego repozytorium).
3. Build command: polecenie buildu projektu (np. `pip install -r requirements.txt && python3 build.py`), output directory: `public`, zmienna `PYTHON_VERSION=3.11` (lub odpowiednik dla Node).
4. Strona działa najpierw pod `projekt.pages.dev`. Sprawdź tam wszystko przed podpięciem domeny.

**7.3 Domena**
- Brak domeny: najprościej kupić w Cloudflare Registrar lub u polskiego rejestratora (OVH, nazwa.pl, home.pl), potem DNS w Cloudflare. Pomóż wybrać nazwę, sprawdź dostępność. Zakup robi klient (płatność kartą jest jego decyzją i jego krokiem).
- Domena z innego miejsca: w Cloudflare **Add a site -> Free**, skopiować 2 serwery nazw i wpisać je u rejestratora. **Przed zmianą zapisać obecne rekordy DNS** (MX, SPF, DKIM), żeby poczta nie przestała działać. Propagacja kilka minut do 24 h.
- W Pages: **Custom domains** -> dodać `domena.pl` i `www.domena.pl`.

**7.4 SSL i przekierowania**
- SSL/TLS: **Full (strict)**. Włącz Always Use HTTPS i Automatic HTTPS Rewrites.
- **www -> bez www** (albo odwrotnie, ale spójnie): `_redirects` w Pages **nie obsługuje** przekierowań między hostami. Zrób to w panelu: **Rules -> Redirect Rules -> szablon "Redirect from WWW to root"** (wildcard `https://www.*` -> `https://${1}`, 301, **bez** zaznaczania "Preserve query string"). Przetestuj: `www.domena.pl/kontakt?x=1` -> `domena.pl/kontakt?x=1`.
- Dodatkowe domeny (stare, literówki, inne końcówki): rekord proxied (pomarańczowa chmurka) + Redirect Rule 301 na główną.
- Do testów przekierowań używaj narzędzia pokazującego nagłówki, bo `fetch()` w przeglądarce sam podąża za przekierowaniami.

**7.5 E-mail na własnej domenie**
- Najprościej: **Cloudflare Email Routing** (przekierowanie `kontakt@domena.pl` na Gmail/Outlook klienta, rekordy MX i SPF dodaje Cloudflare, MX zostają "DNS only").
- Odpowiadanie z własnego adresu: Gmail -> Ustawienia -> Konta -> "Wyślij jako" (hasło aplikacji wpisuje klient).
- DMARC na start: `v=DMARC1; p=none; rua=mailto:adres-klienta`. Raporty zbiorcze to normalny szum.
- Jeśli klient ma już skrzynki u rejestratora, nie ruszaj MX/SPF bez potrzeby. Przekierowania z poczty rejestratora na Gmaila potrafią zwracać błąd `421-4.7.28` (limit Gmaila). Rozwiązanie: opcja "zachowaj lokalną kopię" lub Email Routing.

**7.6 Formularz kontaktowy**
- Domyślnie Web3Forms (darmowy): klient na web3forms.com podaje swój e-mail i odbiera klucz formularza (jest publiczny, nie jest hasłem do konta). Klucz trafia do `config.yml`.
- Formularz ma ukryte pole antyspamowe (`botcheck`), zgodę RODO (checkbox), temat i nazwę nadawcy wg marki, pola wybrane w rundzie 3.
- CSP: `connect-src` i `form-action` muszą zezwalać na `https://api.web3forms.com`.
- **Test obowiązkowy**: wysłać zapytanie ze strony na żywo, sprawdzić dotarcie (także w spamie) i komunikat po wysłaniu.

**7.7 Statystyki**
- Cloudflare **Web Analytics -> Add a site**, wybrać ręczny skrypt, skopiować token z `data-cf-beacon`. Token do `config.yml`, build wstawia go na każdej stronie (także 404).
- CSP: `script-src https://static.cloudflareinsights.com`, `connect-src https://cloudflareinsights.com`.
- Jak czytać: raport Web Analytics pokazuje realne wizyty. Statystyki serwerowe są zaszumione botami. Wejścia z maili i komunikatorów zwykle liczą się jako "direct".

**7.8 Widoczność w Google**
- **Google Search Console**: usługa typu "Domena", weryfikacja rekordem TXT w Cloudflare, wysłanie `sitemap.xml`, prośba o zaindeksowanie strony głównej. Rób to dopiero po odbiorze i zdjęciu `noindex`.
- Bing Webmaster Tools (opcjonalnie).
- **Profil Firmy w Google** (jeśli dotyczy): spójne dane (nazwa, adres, telefon) ze stroną, link do strony.
- Katalogi branżowe, które mają sens dla danej branży (zaproponuj po wywiadzie).

### 8. Panel edycji (samodzielne zmiany klienta)

Cel: klient zmienia teksty, zdjęcia, kolejność galerii, kolory i czcionki bez kodu, pod `domena.pl/admin/`.

**Technologia domyślna:** Sveltia CMS z backendem GitHub. Zmiany zapisują się jako commity, a Cloudflare buduje stronę automatycznie. Sprawdź aktualną dokumentację Sveltia CMS (adres skryptu, składnia konfiguracji, sposób logowania), bo to zewnętrzny projekt, który się zmienia.

**Pliki:** `admin/index.html` (ładuje CMS), `admin/config.yml` (`backend: github`, `repo`, `branch: main`, `media_folder`, `public_folder`, `locale: pl`).

**Co musi być edytowalne z panelu (minimum):**
- Wszystkie teksty strony we wszystkich językach (hero, o mnie, opisy usług, FAQ, opinie, nagłówki, podpisy, stopka, dane kontaktowe).
- Zdjęcia: wybór zdjęć reprezentujących kategorie, galerie (dodawanie, usuwanie, przeciąganie kolejności), portret.
- Wygląd: czcionki, kolor akcentu, rozmiar tekstu, grubość nagłówków, ewentualnie tło jasne/ciemne.
- SEO: title i description każdej podstrony.
- Wpisy bloga, jeśli są.
- Klucz formularza, token statystyk, linki społecznościowe.

**Zasada:** każde pole w panelu ma odpowiednik w generatorze. Pole bez odpowiednika niczego nie zmieni. **Przetestuj KAŻDE pole**: zmień wartość, zapisz, poczekaj na build, sprawdź efekt na żywej stronie.

**Logowanie (wybierz z klientem i przetestuj na żywo):**
- Prosto: logowanie tokenem GitHub (fine-grained Personal Access Token, tylko to jedno repozytorium, uprawnienie Contents: Read and write; token ma datę ważności i trzeba go odnawiać; generuje i wpisuje klient).
- Trwale: OAuth GitHub + mały Cloudflare Worker jako pośrednik logowania (projekt `sveltia-cms-auth`), z `base_url` w konfiguracji. Szczegóły z aktualnej dokumentacji.

**CSP dla panelu:** `/admin/*` dostaje osobne, luźniejsze nagłówki w `_headers` (skrypt CMS, `connect-src` do `api.github.com`/`github.com`, obrazy z `blob:` i `data:`). Domyślny CSP strony zablokowałby panel. Panel `noindex` i `Disallow: /admin/`.

**Awaryjnie:** klient opisuje zmianę Claude w Cowork (z folderem projektu), potem commit i push w GitHub Desktop.

### 9. Wymagania jakości (co ma być w kodzie)

**SEO i struktura**
- Jedno `<h1>` na stronę, logiczna hierarchia nagłówków. Unikalne `<title>` i `meta description` na każdą podstronę i język.
- Canonical, `og:url`, hreflang (`pl`, `en`, `x-default`) i sitemap na czyste adresy bez `.html`, spójne ze sobą.
- `robots.txt` z linkiem do sitemapy, `Disallow` dla panelu i polityki prywatności.
- JSON-LD: `LocalBusiness`/`ProfessionalService` (dane z `config.yml`), `Person` na stronie "O mnie", `FAQPage` z FAQ. Bez `aggregateRating`, jeśli nie ma realnych, weryfikowalnych opinii.
- Open Graph i Twitter card z obrazem 1200x630.

**Wydajność i dostępność**
- WebP, `width`/`height`, `loading=lazy` poza pierwszym ekranem, hero z `fetchpriority=high`.
- Cele Lighthouse na telefonie: Performance 90+, Accessibility 95+, Best Practices 95+, SEO 100.
- Cele dotykowe min. 24 px (linki w stopce i dane kontaktowe z paddingiem), kontrast tekstu, widoczny focus, alt na obrazach, `lang` na `<html>`, obsługa klawiatury w menu i lightboxie, szacunek dla `prefers-reduced-motion`.

**Bezpieczeństwo (`_headers`)**
- `X-Frame-Options`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `Permissions-Policy`, `Strict-Transport-Security`, **Content-Security-Policy** zawężone do faktycznie używanych domen. Każda nowa usługa zewnętrzna (wideo, mapa, kalendarz, newsletter) wymaga dopisania do CSP, inaczej po cichu przestanie działać.
- Brak ciasteczek śledzących oznacza brak potrzeby banera. Jeśli klient doda Google Analytics, piksele lub osadzenia, dodaj baner zgody i zaktualizuj politykę.

**Prawo**
- Strona "Polityka prywatności" z rzeczywistymi danymi administratora, celami (formularz, statystyki, newsletter), podstawami prawnymi, odbiorcami (np. Web3Forms, Cloudflare, GitHub), prawami osoby, kontaktem. Zgoda RODO przy formularzu. Zaznacz klientowi, że to nie jest porada prawna i warto ją sprawdzić z prawnikiem.
- Regulamin i informacje przy sprzedaży online (jeśli dotyczy).

### 10. Co zrobić, gdy klient chce czegoś nietypowego

Nie odmawiaj z góry. Zrób tak: (1) opisz własnymi słowami, jak to rozumiesz, (2) zaproponuj 1 do 2 sposobów realizacji z konsekwencjami (czas, koszt, utrzymanie, wpływ na szybkość i bezpieczeństwo), (3) po wyborze zbuduj i przetestuj. Gdy coś jest niemożliwe na darmowym stosie statycznym, powiedz to jasno i zaproponuj najlepsze obejście.

### 11. Checklista odbioru (na żywym adresie, nie lokalnie)

Przejdź każdy punkt i zapisz wynik. Co zawodzi, napraw i sprawdź ponownie.

1. `https://domena.pl`, `https://www.domena.pl`, `http://domena.pl`: wszystkie kończą na jednym, wybranym adresie (301). Zapytanie `?x=1` jest zachowane.
2. Każda podstrona (i każdy język) odpowiada 200, bez mieszanej zawartości (HTTP) i bez błędów w konsoli.
3. Canonical, `og:url`, hreflang i sitemap są **bez `.html`** i zgodne. `/x.html` przekierowuje na `/x`.
4. `robots.txt` i `sitemap.xml` poprawne, sitemapa przyjęta w Search Console (po zdjęciu `noindex`).
5. Brak pozostałości i szablonowych danych: wyszukaj w projekcie `[___]`, `PLACEHOLDER`, `lorem`, cudzych nazwisk, telefonów, adresów, tokenów.
6. Formularz: testowa wiadomość dotarła, komunikat po wysłaniu działa, błędne dane są obsłużone.
7. Licznik: własna wizyta pojawia się w Web Analytics w ciągu kilku minut.
8. Nagłówki bezpieczeństwa obecne, konsola bez błędów CSP.
9. Lighthouse mobile spełnia cele z sekcji 9. Test na prawdziwym telefonie (menu, galeria, lightbox, formularz).
10. Obrazy bez 404, sensowne rozmiary, alt wypełnione. Podgląd linku (Open Graph) wygląda dobrze w komunikatorze i na Facebooku.
11. Strona 404 działa w każdym języku.
12. Dane strukturalne przechodzą test wyników rozszerzonych Google bez krytycznych ostrzeżeń.
13. E-mail: wiadomość na adres z domeny dociera, odpowiedź z tego adresu działa, SPF/DKIM/DMARC przechodzą.
14. Panel `/admin/`: logowanie działa, zmiana tekstu, podmiana zdjęcia, zmiana kolejności w galerii i zmiana motywu widoczne po kilku minutach. **Każde pole** przetestowane.
15. Funkcje dodatkowe z rundy 3 (rezerwacje, newsletter, wideo, blog itd.) działają na żywo.
16. Repozytorium zawiera aktualny stan i klient ma do niego dostęp. Strona jest odblokowana dla Google (usunięty `noindex`) dopiero po akceptacji klienta.

### 12. Przekazanie klientowi

Przygotuj i zapisz w projekcie (PDF lub .md, prosty język, ze zrzutami ekranu):

**A. "Jak edytować moją stronę"** (1 do 2 stron): wejście do panelu i logowanie; zmiana tekstu we wszystkich językach; podmiana zdjęcia kategorii; dodanie, usunięcie i przestawienie zdjęcia w galerii; zmiana kolorów i czcionki; dodanie wpisu na blogu (jeśli jest); ile czekać na efekt (1 do 3 minut) i co zrobić, gdy się nie pojawia (odświeżyć bez cache, sprawdzić Deployments w Cloudflare Pages); jak przygotować zdjęcie (WebP do ok. 400 KB, np. squoosh.app); czego nie ruszać (`_headers`, generator) bez pomocy; jak poprosić Claude o większą zmianę (otworzyć folder projektu w Cowork, opisać zmianę, potem commit i push w GitHub Desktop).

**B. "Moje konta i dostępy"** (bez haseł): lista usług (GitHub, Cloudflare, rejestrator domeny, Web3Forms, Search Console, Profil Firmy, poczta, inne użyte usługi), adres e-mail każdego konta, gdzie jest 2FA, daty ważności (domena, token panelu), kto jest właścicielem. Hasła i kody zapasowe klient trzyma w menedżerze haseł.

Na koniec przypomnij: auto-odnawianie domeny, ważność tokenu panelu, powtórzenie punktów 1 i 13 checklisty po każdej zmianie DNS lub poczty. Zaproponuj kolejne kroki: dodanie wpisów na blogu, pozyskiwanie opinii, aktualizacja zdjęć raz na kwartał.

### 13. Pułapki z praktyki (nie powtarzaj)

- Sprawdzanie przekierowań przez `fetch()` lub narzędzia z cache daje fałszywy obraz. Weryfikuj nagłówkami.
- Canonical i sitemap z `.html` przy hostingu przekierowującym na czyste adresy to sygnał konfliktu dla Google. Od początku czyste adresy.
- `_redirects` w Cloudflare Pages nie przekierowuje między hostami. Użyj Redirect Rules.
- Darmowe przekierowanie domeny u rejestratora bywa tylko po HTTP. Rozwiązanie: DNS w Cloudflare i przekierowanie tam.
- Tryb SSL Flexible przy Pages powoduje błędy. Dla Pages używaj Full (strict).
- Każda nowa usługa zewnętrzna wymaga wpisu w CSP, inaczej nie działa bez widocznego błędu.
- Statystyki serwerowe pełne są botów. Do oceny ruchu użyj Web Analytics.
- Zamontowany folder w piaskownicy Claude nie pozwala usuwać plików, stąd `.lock` w `.git`. Push zawsze z GitHub Desktop.
- Zmiana serwerów nazw może na chwilę wyłączyć stronę i pocztę. Rób to poza godzinami pracy i miej zapisane stare rekordy DNS.
- Klucz formularza i token analityki są per klient. Nigdy nie kopiuj ich z innego projektu.
- Pole w panelu bez odpowiednika w generatorze nic nie zmienia. Testuj każde.

### 14. Gotowy prompt startowy (klient wkleja razem z tym plikiem)

> Jestem [imię], [czym się zajmuję]. Chcę mieć własną stronę internetową na swojej domenie, z formularzem kontaktowym, statystykami i panelem, w którym sam będę zmieniał teksty, zdjęcia i wygląd. Nie znam się na technologii, prowadź mnie krok po kroku. Wykonaj playbook z załączonego pliku: zacznij od wywiadu o wyglądzie i funkcjach, potem pokaż mi kilka kierunków wizualnych do wyboru, a dopiero potem buduj. Konta zakładam sam i hasła wpisuję tylko ja. Folder projektu: [wybrany folder]. Moje zdjęcia są tutaj: [folder ze zdjęciami].
