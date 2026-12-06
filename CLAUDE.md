# PanelPilot: kontekst dla Claude

Streszczenie pierwszej rozmowy z właścicielem projektu (22–23.11.2026), żeby kolejna sesja wiedziała, gdzie skończyliśmy.

## Właściciel i sposób pracy

- Rozmawiamy po polsku. O właścicielu pisz w formie neutralnej („zrobiłeś/aś”), nie zgaduj płci.
- **Nic nie wybieraj za użytkownika.** Pulpit startowy jest pusty, ma tylko zegar. Pogodę, czujniki i inne encje wskazuje się z listy. Jest też pełna dowolność: HTML, CSS i JS z WebSocketem albo moduł JS. Tak właściciel poprawił wcześniejsze założenie, że pulpit wygeneruje się sam.
- Instalacja ma być jak najprostsza dla innych ludzi, nie tylko dla właściciela.
- Do repo nie trafiają encje właściciela, adresy IP, e-mail ani klucz podpisu APK.
- Wysyłka na GitHub tylko za zgodą właściciela.
- Do folderów Home Assistanta właściciela (udział `\\HOMEASSISTANT\config`) nie zaglądaj i nic tam nie zapisuj bez wyraźnej zgody.

## Skąd projekt

Właściciel używał [WallGlass](https://github.com/paweb88/wallglass), ale na **Sonoff NSPanel Pro 120** WallGlass się nie obraca: manifest wymusza `portrait`, a układ jest pod 480×480. Wcześniej właściciel miał własny pulpit `tablet-dashboard` w HTML, CSS i JS w `/config/www`. Postanowiliśmy napisać wszystko od nowa: integrację HA, APK na NSPanel Pro z wyborem kwadrat/prostokąt i edytor pulpitu w HA. Gotowa alternatywa to panel-assistant.io; właściciel o niej wie.

Fakty o NSPanel Pro 120: Android 8.1, 750×1334 przy 240 dpi. Czujniki światła i zbliżenia są dostępne przez SensorManager; na firmware 4.x zbliżenie jest binarne. Firmware 4.0.12 ma WebView 129.

## Budowa

- `custom_components/panelpilot`: integracja z konfiguracją z interfejsu. Daje:
  - parowanie 6-cyfrowym kodem: tylko z sieci lokalnej, kod ważny 10 minut, zatwierdza administrator; panel dostaje własne konto bez praw administratora, działające tylko lokalnie;
  - polecenia WebSocket i zapis w Store;
  - encje: ekran (light), strona, pulpit i obrót (select), natężenie światła (sensor), zbliżenie i połączenie (binary_sensor), przyciski odświeżenia i dzwonka;
  - usługi `show_message` i `open_doorbell`;
  - przekazywanie sygnalizacji WebRTC do go2rtc użytkownika.
- `frontend/`:
  - edytor w menu bocznym (`editor.js`) z zakładkami Kafelki, Wygląd, Wygaszacz, Domofon, CSS i JS, Eksport i Panele, z kreatorem „Wybierz, co pokazać”, cofaniem zmian i wykrywaniem konfliktów zapisu;
  - strona panelu (`index.html`, `panel.js`, `widgets.js` z 20 typami kafelków, `doorbell.js`, `code.js`);
  - formaty ekranu: kwadrat 480×480 (siatka 6×5), pion 500×889 (6×10), poziom 889×500 (10×5).
- `android/`: aplikacja `pl.panelpilot.app` w czystym Javie, bez bibliotek, minSdk 26. Ma:
  - WebView i tunel na `localhost:18123`, żeby mikrofon działał też przez http;
  - czujniki, jasność, obrót, wyszukiwanie HA przez mDNS;
  - ekran wyboru kształtu ekranu; aplikacja może zastąpić ekran główny.
- `tests/`: 13 testów modelu (`python tests/test_model.py`) i 6 testów na HA (`pytest tests`). `tests/editor.html` i `tests/panel.html` to atrapy do przeglądarki.
- `tools/`: `serve.ps1` (podgląd edytora), `build-apk.ps1`, `install-panel.ps1` (instalacja przez ADB).

## Stan na 23.11.2026

- Repo jest **prywatne**. Właściciel chce je upublicznić dopiero, gdy wszystko zadziała na prawdziwym panelu. Na pytanie o upublicznienie odpowiedział: „jeszcze nie”.
- Wydanie wstępne v0.1.0 z `panelpilot.apk` (SHA-256 `c3c0f592973c466acf1a511d7c4dce70d0c68a1e792bd9f0fec47d013bd156e9`).
- CI przechodzi: testy na HA 2026.10.4, hassfest i kompilacja APK.
- Edytor i panel sprawdzono tylko w przeglądarce, na atrapie HA.
- **Niesprawdzone:** fizyczny panel (obrót, czujniki, jasność, mikrofon, rozmowa, mDNS), prawdziwy HA właściciela, dźwięk domofonu przez go2rtc, Winamp, `tablet-dashboard` właściciela jako moduł, HACS.

### Aktualizacja 23.11.2026, po południu

- Repo `panelpilot` jest **publiczne**; integracja zainstalowana u właściciela przez HACS.
- APK zainstalowane na NSPanel Pro 120 przez `tools/install-panel.ps1`. Ekran konfiguracji działa, mDNS znalazł HA. Ekran zgłasza 750×1262 w pionie; panel wisi poziomo, więc potrzebny jest obrót 90° albo 270°.
- v0.1.1: ekran konfiguracji przepisany na HTML (`android/app/src/main/assets/setup.html`, most JS `Setup` w `SetupActivity`) w stylu terminala HUD inspirowanym Evangelionem (czarne tło, pomarańcz, sześciokąty, pasy ostrzegawcze). Bez logo i nazw z anime. Obrót działa od razu jako podgląd. Podgląd w przeglądarce: `tools/serve.ps1`, potem `/setup/setup.html`.
- Właściciel uznał v0.1.1 za „zbyt agresywne”. Spośród 4 pokazanych wariantów wybrał „D · Nocne szkło” (spokojne karty, cienkie linie, delikatne sześciokąty), ale w kolorach: **czysta czerń, intensywna czerwień #ee1c25, biały tekst**. Kolor ustala projekt, nie użytkownik (wyraźnie tak chciał). To jest v0.1.2.
- Tę estetykę można zaproponować jako motyw pulpitu.

### v0.1.3: uwagi właściciela po pierwszym użyciu (8 punktów)

1. Nie znalazł jasności → zakładka nazywa się „Panele i jasność”, a na panelu w ustawieniach (koło zębate) jest suwak jasności z „Automatycznie”.
2. Kolor tła ikon → motyw: „Tło ikon: kolorowe kółko” plus kolor; per kafelek `iconBg`.
3. „Formatowanie przycisków się rozjeżdża” (zrzut: kafelki ucięte z lewej) → `#root` bez obrotu ma teraz 100% zamiast px z `innerWidth`. **Nie potwierdzono**, czy to była przyczyna; zapytać, czy zrzut był z panelu, czy z edytora.
4. Ukrycie paska stron → `dashboard.nav = false` (wtedy przycisk ustawień w rogu).
5. Gesty → `dashboard.gestures.{up,down,left,right}` = default/none/next/prev/page/saver/bell/settings/service.
6. Ikony powiadomień na wygaszaczu → `saver.alerts` (pokazują się tylko aktywne encje).
7. Domofon: furtka, brama, rozmowa → przyciski z trybem `hold`/`tap`, szybkie „+ Furtka/+ Brama”, opis, że rozmowa wymaga go2rtc.
8. Edytor nie w menu bocznym → opcja integracji „Pokaż edytor w menu bocznym” (domyślnie wyłączona), link w „Konfiguruj”, `configuration_url` urządzenia, powiadomienie HA przy parowaniu.

### v0.1.4 i v0.1.5

- Punkt 3 wyjaśniony: chodziło o układ treści kafelka, nie ucinanie. v0.1.4: układ (`layout` row/center), wielkość ikony (`iconSize`), styl włączonego kafelka (`theme.onStyle = outline`). Wzór właściciela: ciemny kafelek, cienka żółta ramka, **poświata na zewnątrz** (bez żółtego środka; poprawione w 0.1.5).
- v0.1.5: zakładka „Panele i jasność” nie zapisuje od razu, tylko przyciskiem Zapisz (`pEdits`); przytrzymanie wygaszacza zbliżeniem najwyżej 3 min (u właściciela wygaszacz nie włączał się wcale; nie wiadomo, czy czujnik utknął na „blisko”); osobna zakładka Gesty; kafelki, które się nie mieszczą: wybór, × usuwa, „Przenieś na nową stronę”, „Wstaw w największe wolne miejsce”; wygaszacz: ikona i podpis każdej pozycji, wielkość, pogoda (ikona, temperatura, opis).
- Edytor otwiera się na zakładce paneli, gdy jakiś panel czeka na kod.

### v0.1.6 i v0.1.7

- 0.1.6: po przeładowaniu wpisu integracji panel zostawał przypięty do starego `Hub` (rozłączony w HA, stary kod). Teraz unload wysyła `reload`, panel co minutę robi `panelpilot/ping` i subskrybuje od nowa, a `config` niesie `version` (zmiana = przeładowanie strony). Edytor startuje w formacie panelu pokazującego dany pulpit.
- 0.1.7 (prośba właściciela: obsługa innych tabletów): **własne formaty** `c_…` (nazwa, w×h w px CSS do podglądu, siatka do 24×24, max 12) w `hub.formats`, WS `panelpilot/admin/formats_save`; panel dostaje je w `config.formats`; ustawienie panelu `settings.format` (auto / wbudowany / własny). W edytorze „+ Format”, „Edytuj format”, pole „Format ekranu” przy panelu.

### v0.1.8 (5 uwag właściciela)

1. Format pulpitu `dashboard.format` wybiera się przy „Nowy” i na górnym pasku (lista z „+ Nowy format…”). Panel: `settings.format` → `dashboard.format` → wykrycie z ekranu. Z ustalonym formatem pasek podglądu nie ma przełącznika.
2. Pasek stron `dashboard.nav` = `dots` (domyślnie, kropki) / `tabs` (pigułki na środku) / `none`; dawne true/false działają.
3. Domofon zawsze czarno-czerwony (#ee1c25), znacznik „Ktoś dzwoni”; po otwarciu nakładka „Otwarto” i okno zostaje `doorbell.after` s (domyślnie 10).
4. Wyrównanie `align` (left/center/right) i `valign` (top/center/bottom) w kafelku i w motywie.
5. `anim` (pulse/spin/blink/bounce/shake/glow) dla włączonego kafelka i w motywie; `rules`: [{entity?, op on/off/eq/ne/gt/lt, value, color, bg, lit, anim, icon}], działa pierwszy spełniony.

### v0.1.9 i v0.1.10

- 0.1.9: położenie treści kafelka to siatka 3×3 (`posPicker`), bo dwie osobne listy myliły (właściciel ustawił tylko pion).
- 0.1.10:
  - nagłówek strony `page.title` i `titleAlign` (#ptitle, wysokość pół wiersza przez flex 0.5 : liczba wierszy);
  - ukrywanie stanu: `tile.showState` (true/false) albo `theme.state = "hide"` (klasa `nost`);
  - panel pogody na wygaszaczu: `saver.weather` i `saver.days` (0–7);
  - w zakładce Gesty pola zależne są wcięte pod kierunkiem.

### v0.1.11

- Odtwarzacz:
  - `vol` = przyciski − i + ze wskaźnikiem (domyślnie) / `slider` / `none`, krok `volStep` (domyślnie 5%);
  - `perRow` ustala liczbę stacji w rzędzie, dzięki czemu mieszczą się w kilku rzędach;
  - okrągłe przyciski play/next.
- Strona główna `dashboard.home`: panel startuje na niej, wraca na nią po wygaszaczu i po jej zmianie. Jest gest `home`.
- Gest „Wybrana strona” zapamiętuje drogę powrotu (`back`): przeciwny kierunek wraca na stronę, z której przyszliśmy. Sprawdzone na atrapie: Dom ←Oświetlenie →Dom →Muzyka ←Dom.

### v0.1.12

Kafelek `section` (Sekcja) dzieli stronę na działy, np. „Kuchnia”, „Salon”.
- Ma flagę `thin` widżetu: wiersz z samymi sekcjami o h=1 ma 0.5fr (`DP.rowTracks`).
- Edytor (`geo`, `rowSpan`, `cell`) bierze rzeczywiste wysokości wierszy z `gridTemplateRows` podglądu.
- Nagłówek strony z 0.1.10 został, ale właścicielowi chodziło o sekcje w środku strony.

### v0.1.13

Zgłoszenie: o 23:14 panel świecił jasno, a „Zbliżenie” stale pokazywało „wykryto”.
- Tryb nocny: wcześniej z czujnikiem światła godziny były pomijane (liczyły się tylko lx). Teraz `settings.nightMode` = `both` (domyślnie: godziny nocne albo ciemno) / `hours` / `lux`. Przy zmianie dzień↔noc ręczna jasność (`manual`, z suwaka albo z encji ekranu) wraca na automatyczną.
- Zbliżenie: `settings.proximityInvert` odwraca odczyt w panel.js (`rawNear`, działa od razu po zapisie). APK bez zmian. **Nie potwierdzono** na panelu, czy czujnik jest odwrócony, czy zgłasza „daleko” poniżej `maximumRange` (wtedy odwrócenie nie pomoże i trzeba poprawić APK: `MainActivity.onSensorChanged`).

### v0.1.14

- Przyciski głośności 84×64 px (wspólne `volBox`/`volClick` w widgets.js).
- Kafelek `tv` (Telewizor): media_player + opcjonalny `remote` (Philips: `remote.send_command` z CursorUp/Down/Left/Right, Confirm, Back, Home; `keys` JSON nadpisuje kody). Zasilanie, wyciszenie, kanały (next/previous_track), źródło, głośność. Niesprawdzone z prawdziwym Philipsem.
- Kafelek `count` (Licznik włączonych): `entities`, napis „N włączone/włączonych”; w edytorze przycisk „+ Wszystkie światła” (pole `quick`, pomija grupy świateł).
- `navOrder()` w panel.js: przy `dashboard.home` i ≥3 stronach główna na środku paska; strona z gestu `left` po prawej, z `right` po lewej, reszta na zmianę. Gesty next/prev idą w tej kolejności.

### v0.1.15

Zgłoszenie: „mam najnowszą wersję, ale wielu funkcji nie mam w edytorze”. Przyczyna: podgląd w edytorze (iframe tworzony przez JS) i pliki index.html/widgets.js nie miały wersji w adresie, więc przeglądarka brała stare kopie; Ctrl+F5 ich nie odświeża. Teraz `StaticView` w http.py zamiast `register_static_paths`: `Cache-Control: no-cache`, a w index.html i w importach editor.js dopisuje `?v=VERSION`; iframe też ma `?v=`.

### v0.1.16 (APK 0.1.3)

- Przyciski głośności szersze, nie wyższe (96×48): wyższe rozjeżdżały kafelek.
- Kafelek `tv` od nowa: `sources` [{name, image, match?, service?, data?}] jako przyciski z logo (domyślnie `select_source`, aplikacje z własną akcją); bieżące źródło rozpoznawane po app_name → media_channel → media_title → source; tło `.tv-bg` = logo źródła albo `entity_picture`; przycisk zasilania; „Pilot” przełącza siatkę źródeł na strzałki; kanały opcjonalnie (`ch`). W edytorze `tvSources` z „+ Wszystkie źródła z telewizora”.
- Licznik: `.st.keep` nie chowa się przy `theme.state = hide` (u właściciela stan był ukryty, dlatego nie było liczby).
- Wygaszacz: `saver.alertText`, `saver.alertIcons`, `saver.alertStyle` (plain/frame/icon).
- APK 0.1.3: `Tunnel.open()` – jeden tunel na proces, ponowne użycie przy tym samym adresie HA, ponawianie bind, automatyczna ponowna próba zamiast stałego błędu EADDRINUSE. `build-apk.ps1` woła Gradle przez cmd (ostrzeżenia javac przerywały skrypt).

### v0.1.17

- Sekcje: wiersz z samymi sekcjami ma domyślnie 0,35 zwykłego (`DP.THIN`, pole sekcji `thin`: S 0,25 / M 0,35 / L 0,5). Właściciel uważał, że sekcja ma „wysokość kafelka” (na zrzucie miała 0,5).
- Domofon: „Otwarto” (`.bell-done`) to karta w prawej kolumnie nad przyciskami, nie nakładka na kamerę.
- go2rtc: `go2rtc_detect` w websocket.py szuka adresu w config entries `go2rtc`/`webrtc`, `hass.data["go2rtc"]` i typowych adresach (localhost:11984, :1984, a889bffc-go2rtc:1984), sprawdza `/api/streams`; WS `panelpilot/admin/go2rtc_detect`. Pusty `go2rtc` + `stream` = użyj wykrytego; `own` = sam `stream`. Edytor: lista strumieni. Niesprawdzone u właściciela.

### v0.1.18

- Warunki: `rule.text` (napis stanu, `{state}` = stan encji) w `ruleText()` w panel.js: dokłada `.st.keep.rule-st`, chowa zwykły `.st` klasą `rule-hid`.
- Przytrzymanie: `tile.holdTime` (s, 0,3–10, domyślnie 0,9) w kafelku `hold` i w przyciskach domofonu (`actions[].holdTime`, model `_hold_time`); pasek `.fill` przez `--hold`.
- Inspektor kafelka: zwijane działy `sec()` (Podstawowe, Wygląd, Warunki, Dotknięcie, Położenie; stan w localStorage `pp-sec`) i `lbl(label, tip)` z przyciskiem (i). Pola kafelków mogą mieć `tip` i `ph`.

### v0.1.19

- Motywy „Nocne szkło” (`theme.style = glass`, jak ekran konfiguracji) i „Terminal” (`hud`, pomarańczowy HUD inspirowany anime, bez nazw i logo). `DP.STYLES`, `root.dataset.style`, CSS na końcu panel.css. Zwykłe motywy zerują `style`, `radius`, `onStyle`. W Wyglądzie pole „Styl”.
- Domofon: „Podgląd na żywo (strumień go2rtc)” – lista wykrytych strumieni obok kamery HA (`streamPicker`, `go2rtcState`); kamera HA = zapas.
- Trzeci punkt wiadomości właściciela był pusty („3.”), dopytać.
- 0.1.20: w „Nocnym szkle” przy świecącej ramce wnętrze kafelka zostaje w kolorze kafelka (wcześniej było czerwonawe); pismo jak w „Terminalu” (wersaliki, Roboto Mono).

### v0.1.21 (APK 0.1.4)

- Odtwarzacz: tło `.mu-bg` z `entity_picture` (jak karta w telefonie), a bez niego logo ostatnio wybranej stacji (`picks`); pole `bg`. Stacja „aktywna” także po ostatnim wyborze, gdy media_title się nie zgadza.
- Wygaszacz: `.sv` zostaje, zmienia się tylko jej zawartość, więc przesunięcie przeciw wypalaniu jest płynne (6 s); wcześniej co minutę skok.
- Zbliżenie (APK 0.1.4): „daleko” = największy widziany odczyt, „blisko” = < 60% tego; surowy odczyt `proximity_raw` → atrybut `raw` encji Zbliżenie i kafelek „Czujniki panelu”. Po instalacji APK właściciel powinien wyłączyć „Odwróć czujnik”, jeśli włączył. **Nie potwierdzono** na panelu.
- Czcionki: `theme.font`, `theme.font2` (zegar, liczby, stany), `theme.caps` (on/off); `DP.FONTS` (systemowe kroje Androida); CSS `--font`, `--font2`, `data-caps`.
- Przejścia stron: `theme.pageAnim` ('' przesunięcie / fade / none), kopia siatki `.ghost-grid` odjeżdża, nowa wjeżdża (Web Animations), kierunek wg `navOrder`.

### v0.1.22

- Przesuwanie stron pod palcem: `pointermove` przesuwa `#grid` (`pageFor(dir)` mówi, czy gest zmienia stronę; bez strony opór ×0,25), `render.dragFrom` – animacja startuje z miejsca palca, `snapBack()` gdy bez zmiany strony.
- Usunięte: „Odwróć czujnik zbliżenia” (`proximityInvert` wycinane w `clean_settings`) i kreator „Wybierz, co pokazać”.
- Zakładka Panele: karta panelu to `<details class="pcard">`, domyślnie zwinięta, w nagłówku pulpit/format/obrót/jasność; otwarte zapamiętane w `this.pOpen`.
- „Ikona nad tekstem” (`layout: column`) zmienia niski kafelek (h=1) z `row` na `stack`; w motywie opcja „Automatycznie”.
- Domofon: Słuchaj i Rozmawiaj w jednym rzędzie, Zamknij pod spodem na całą szerokość.
- Głośność: przyciski 116 px, przycisk wyciszenia (`data-m=mute`, pole `mute`, domyślnie włączone) w odtwarzaczu.

### v0.1.23

- Właściciel pytał, czy NSPanel Pro nie ma więcej pikseli niż 889×500: to piksele CSS (1334×750 ÷ 1,5 przy 240 dpi).
- Edycja siatki: w liście formatów na górnym pasku „Zmień siatkę „Poziom” (10×5)…” także dla wbudowanych. `formatDialog(id)` dla wbudowanego tworzy kopię `c_…` (nazwa np. „Poziom 14×7”), przenosi `t.l[id]` tam, gdzie się mieści, i ustawia `doc.format`. Własne: „Edytuj … (rozmiar, siatka)”.
- Właściciel chciał wyboru siatki „jak w Androidzie”: `gridPicker(f)` – warianty z miniaturką zależne od proporcji ekranu, −/+ dla kolumn i wierszy (1–24), duży podgląd i wielkość kafelka 1×1 w px. Przycisk „Zmień siatkę” na pasku nad podglądem.

### v0.1.24

- Warunki: przycisk ⧉ „Powiel warunek” (kopia tuż pod spodem).
- Napis z warunku w kafelku z `.val` (czujnik, alarm) zastępuje wartość (`.val.rule-st`), w pozostałych dalej `.st`.
- `tile.showName = false` (Wygląd → „Nazwa na kafelku”: Ukryj) → klasa `nonm` chowa `.tx > .nm` i `.tx > .lbl`.

### v0.1.25 (APK 0.1.5)

- Nazwa wyświetlana „Panel Pilot” (ze spacją) w HA, HACS, APK, edytorze i dokumentacji; domena i pakiet bez zmian (`panelpilot`, `pl.panelpilot.app`). Stary tytuł wpisu „PanelPilot” zmienia się sam przy starcie.
- Ikona (wybór właściciela, wariant A z 4): czarny zaokrąglony kwadrat, ramka panelu, 4 kafelki, jeden czerwony #ee1c25, kropka pod spodem. Pliki: `custom_components/panelpilot/brand/` (icon/logo PNG 256 i 512), `frontend/icon.svg` (favicon), `docs/icon.png` (README), `android/.../drawable/icon.xml` (wektor). PNG rysuje skrypt bez bibliotek (był w scratchpadzie sesji). Lista integracji w HA pokazuje ikonę z repozytorium home-assistant/brands; czy HA bierze ją też z folderu `brand/`, zależy od wersji HA – **nie sprawdzono**.

### v0.1.26

- Kafelek TV: wszystkie przyciski (Pilot, CH, wyciszenie, −/+, zasilanie) w jednym rzędzie `.tv-top` obok nazwy; głośność kurczy się na wąskim kafelku (`.tv .mu-vol` flex 150px, max 240px), `.tv-bot` już nie istnieje.
- Pole „Kolor” w Wyglądzie kafelka nazywa się „Kolor podświetlenia” (`t.color` → `--on`/`--accent`); to nim zmienia się kolor licznika włączonych.

### v0.1.27

- Licznik czasu na kafelku: `tile.timer` = `up` (ile minęło) / `down` (odliczanie od `timerMin` min, domyślnie 60, pasek `.tmr-bar`, ostatnia minuta miga `.tmr-end`). Liczy od `state.changed` (ha.js zapisuje `lc` z subscribe_entities, czyli last_changed), dopóki encja kafelka jest włączona. `tileTimer()` w panel.js, odświeżanie w `tick()`. Edytor: Podstawowe → „Licznik czasu”. Prośba właściciela pod przycisk HVAC Zakład (Node-RED: input_boolean + stoptimer 60 min).

### v0.1.28 (APK 0.1.6)

- `dumpsys sensorservice` na panelu właściciela: tylko akcelerometr, zbliżenie, światło (brak czujnika obecności). Zbliżenie w spoczynku = 0, ruch ręki = krótki impuls 1 (odwrotnie niż w Androidzie). APK 0.1.4 („daleko” = największy odczyt) trzymało więc stale „wykryto”, a budziło przy końcu impulsu. APK 0.1.6: „daleko” = odczyt spoczynkowy (pierwszy albo trzymający się 30 s, `proxSettle`), „blisko” = różnica > 40%. Zainstalowane u właściciela przez adb; czy HA pokazuje teraz „nie wykryto”, **nie potwierdzono**.
- Zasięg czujnika to kilka cm, przejścia przez pokój nie wykryje. Zaproponowano opcję budzenia encją ruchu z HA (czeka na decyzję).
- Właściciel dostał gotowy przepływ Node-RED dla HVAC zakład (wyłączenie przycisku = stop timera + climate.turn_off).

### v0.1.29

- Zgłoszenie „panel się zresetował i uruchomił eWeLink”: to nie był restart. `adb install -r` APK 0.1.6 (21:44) zatrzymał aplikację, Android na chwilę uruchomił jako HOME eWeLink (`com.eWeLinkControlPanel`), a ten po ~2 s (prośba o uprawnienia, potem onResume) wyszedł nad Panel Pilot. Preferowany HOME został nasz. Naprawione klawiszem Home przez adb. `install-panel.ps1` po `am start` czeka 8 s i wysyła `KEYCODE_HOME`; opis w docs/instalacja-panelu.md (Problemy).
- Uwaga: logcat panelu zawiera klucze urządzeń eWeLink właściciela, nigdy ich nie przepisuj.

### v0.1.30

- Zgłoszenie: w HA „Zbliżenie” stale „wykryto”, choć budzenie machnięciem działa. `dumpsys sensorservice`: impulsy 1/0 po ~0,07 s; po wznowieniu (onResume) czujnik nie podaje stanu, więc „blisko” sprzed przykrycia przez eWeLink zostało w panel.js i w HA. Teraz panel.js raportuje `nearNow()`: „wykryto” 5 s po ostatnim impulsie (`NEAR_TAIL`), a „blisko” bez zmian dłużej niż `HOLD_MAX` (3 min) wygasa (`tick()` woła `report()`). APK bez zmian. Sprawdzone na atrapie, **nie potwierdzono** w HA właściciela.

### v0.1.31 (APK 0.1.7)

- Lagi: na panelu żyły **dwie kopie** MainActivity (stos HOME i zwykły stos po `am start`; na Androidzie 8 singleTask ich nie łączy). Obie renderowały pulpit, ~15 kl./s bez dotyku, 82% klatek z opóźnieniem. APK 0.1.7: statyczne `live` – nowa kopia zamyka starą; `web.onPause()` w onPause. Po instalacji: 1 kopia, ~1 kl./s, CPU ~0.
- Poświata (`anim-glow`) animuje cień krokami (`steps(6)`), pasek odliczania przez `scaleX` zamiast `width`.
- Przesuwanie stron: przy widocznym pasku gest „Wybrana strona”/„Strona główna” w poziomie idzie do sąsiedniej kropki (`kindOf()` w panel.js); na stronie głównej „Wybrana strona” dalej skacze do celu (stoi obok w `navOrder`). Wcześniej np. z lewej strony paska ← skakało na stronę z prawej, a z niej ← nic nie robiło.
- Na prawej krawędzi ekranu (ok. 1294,188, 99×99 px) wisi nakładka eWeLink (TYPE_APPLICATION_OVERLAY, uchwyt „(”) i przechwytuje dotyk w tym miejscu.

### v0.1.32

- Licznik czasu (z 0.1.27) rozszerzony: `tile.timerEntity` (licz według innej encji, np. kontaktron bramy przy kafelku z przekaźnikiem; dodane do `ENTITY_FIELDS`), `tile.timerText` (napis przed czasem, `.tmr-p`), `tile.timerFmt = 'words'` („7 min”, „2 h 5 min”, „1 d 3 h”). Pole dostępne też w kafelkach bez encji (`noEntity`), bez sekcji. Liczy, gdy `Panel.isOn` (on/open/opening/unlocked/heat…).
- Zaproponowano asystenta z modelem językowym przez Assist w HA (kafelek „Asystent”); czeka na decyzję.

### v0.1.33

- Wygaszacz: `saver.order` (kolejność bloków alerts/time/date/weather/items, `_saver_order` w model.py dopełnia brakujące), `saver.sizes` {encja: S/M/L/XL} nadpisuje wspólną `size` (klasa `sz-*` na pozycji w `.sv-items`). Edytor: lista „Kolejność na wygaszaczu” z ↑↓, przy każdej encji ↑↓ i „Wielkość”.

### v0.1.34

- Kafelek → Wygląd: „Kopiuj wygląd” / „Wklej wygląd” / „Wklej wygląd i warunki” / „Wklej na wszystkie na stronie” (na kafelku źródłowym). Pola `TILE_LOOK` w editor.js (bg, color, iconBg, text, layout, iconSize, align, valign, anim, showName, showState); schowek w localStorage `pp-style`.
- Kolory: `hexPick()` = próbnik + pole HEX (przyjmuje `ee1c25`, `#e12`); także kolory motywu. Kolory kafelka i warunku jeden pod drugim (w dwóch kolumnach pole HEX się nie mieściło).
- Właściciel potwierdził na panelu licznik czasu (Furtka/Brama „Otwarta od 26 min”).

### v0.1.35

- Warunki złożone: `rule.also` = [{entity?, op, value}], `rule.join` = `and` (domyślnie, wszystkie) / `or` (którykolwiek). panel.js: `ruleHit` łączy, `condHit` sprawdza jeden; encje z `also` w `entitiesOf`. Edytor: `alsoFields()` („+ Dodaj drugi warunek (i / lub)”, „Łączenie warunków”). Sprawdzone na atrapie.

### v0.1.36

- Zgłoszenie: licznik z `timerEntity: sensor.stan_bramy` (czujnik tekstowy, polskie stany) się nie pokazywał, bo liczył tylko przy `Panel.isOn` (on/open…). Teraz `timerRuns()` w panel.js: `tile.timerState` (stany po przecinku, bez wielkości liter), a bez niego `isOn` albo polskie stany (`TIMER_ON`: otwart…, otwier…, włącz…, uchyl…, aktywn…, grzej…, pracuj…, działa…). Edytor: pole „Licz, gdy stan to” z podpowiedzią „Teraz: …”. Dokładnego stanu `sensor.stan_bramy` właściciela nie znamy.

### v0.1.37

- `tile.timerPos`: '' = dyskretnie pod nazwą jak stan (`.tmr.t-line`, nowa wartość domyślna; wcześniej zawsze duże cyfry), `corner` = plakietka w prawym dolnym rogu (`.t-corner`, w kafelku, nie w `.tx`), `big` = jak dawniej. Edytor: „Wygląd licznika”. Właściciel uznał duże „Otwarta 0:00” za zbyt krzykliwe.

### v0.1.38

- Lista stron w edytorze (`palette()`): przy wybranej stronie ↑↓, każdą stronę można przeciągnąć na inną (`.prow`, HTML5 drag, `this._dragPage`). Właściciel nie znalazł „Wcześniej/Później” w ustawieniach strony. Strona główna i gesty odnoszą się do nazw stron, więc kolejność ich nie psuje.

### v0.1.39

- `navOrder()` = kolejność listy stron (koniec ze stroną główną na środku z v0.1.14; właściciel układa strony sam i oczekiwał, że pierwsza z listy będzie skrajnie lewa). `kindOf()`: przy widocznym pasku „Wybrana strona”/„Strona główna” w poziomie zawsze → sąsiednia kropka (bez wyjątku dla strony głównej). Opisy w zakładce Gesty zmienione.

### v0.1.40

- Kafelek kamery: dotknięcie otwiera `camFull()` w widgets.js (`.camfull` w `#root`, obraz co 1–2 s albo iframe `stream`); zamyka dotknięcie, ×, wygaszacz albo 3 min; w tym czasie `P.busy = true`. Pole `full` (domyślnie tak). Kamera domofonu dalej otwiera okno domofonu. Sprawdzone na atrapie bez obrazu.

### v0.1.41

- Zgłoszenie po 0.1.40: „Podjazd” otworzył domofon, inne kamery nic. Dokładnie tak działała wersja 0.1.39, a 0.1.40 działa na atrapie, więc panel najpewniej miał jeszcze stary kod (brak restartu HA po pobraniu w HACS). Ustawienia panelu (koło zębate) pokazują teraz „aplikacja X · integracja Y” (`loadedVersion`), żeby to sprawdzić. **Nie potwierdzono** u właściciela.

### v0.1.42

- Zgłoszenie: w dzień panel słabo widoczny. Motyw na dzień `theme.day` (nazwa z `DP.THEMES`), `theme.dayBy` ('' = nie-noc panelu wg `updateDark`, `sun` = sun.sun above_horizon, dodawane do `watched()`), `theme.dayTiles` ('' = w dzień pomija własne `t.bg` kafelków, `keep`). `themeNow()` w panel.js nakłada kolory i styl motywu dziennego na motyw pulpitu; `root.dataset.daytheme`. Nowy motyw „Dzienne szkło” (jasne glass, czerwień #d8121b); `root.dataset.light` (`DP.isLight(bg)`) daje ciemne sześciokąty i szare ramki. Edytor: Wygląd → „Dzień i noc”; przełącznik „Widok nocny” nad podglądem także w Kafelkach i Wyglądzie. Sprawdzone na atrapie, **nie potwierdzono** na panelu.

### v0.1.43

- Gotowe motywy w edytorze: bieżący zaznaczony (✓, `aria-pressed`; dopasowanie po bg/tile/ink/accent/on i stylu, inaczej „Teraz: własne kolory”), motyw na dzień oznaczony ☀ (przerywana ramka).
- Motyw „Błękit” (wzór właściciela: jasnoszare tło, wypukłe kafelki, włączone wypełnione błękitem #149ae0 z białym tekstem) i styl `soft` „Miękki (wypukłe kafelki)” w `DP.STYLES`; CSS na końcu panel.css przed czcionkami.

### v0.1.44

- Zgłoszenie: w jasnym motywie białe logo stacji radia na jasnych przyciskach niewidoczne. `logoTone()`/`toneLogos()` w widgets.js (odtwarzacz i TV): canvas 48 px, średnia jasność nieprzezroczystych pikseli → `button[data-logo]` = light / dark / mid (nasycone kolory) / box (logo z własnym tłem) / unknown. CSS: w jasnym motywie (`data-light`) `light` → ciemny przycisk, `unknown` → ciemny obrys; w ciemnym `dark` → jasny przycisk. `.mu-bg` w jasnym słabsze (0,22). Sprawdzone na atrapie testowymi PNG, **nie potwierdzono** z logo właściciela.

### v0.1.45

- Zgłoszenie: 10:34, „Według słońca”, panel dalej czarny (Czerń w nocy, Błękit w dzień). Przyczyna nieznana; na atrapie działa. Możliwe: brak `sun.sun` (wtedy było `!dark`, czyli też czujnik światła w ciemnym pokoju), stara wersja albo wygaszacz (zawsze czarny, `#saver` background #000). Teraz bez `sun.sun` liczą się same godziny nocne panelu; `themeNow()` też w `tick()`; `themeNow.why` w ustawieniach panelu („Motyw: dzienny „Błękit” – słońce nad horyzontem”). Edytor pokazuje stan sun.sun albo ostrzeżenie o jego braku i że wygaszacz jest zawsze czarny. **Czekamy**, co pokazuje linia „Motyw:” na panelu.

### v0.1.46

- Zgłoszenie: zmiana stron „strasznie laguje” (na oryginalnym oprogramowaniu panelu płynnie). Teraz `#grid.moving` i `.ghost-grid` mają `will-change: transform, opacity` (warstwa, bez przerysowywania kafelków z cieniami w każdej klatce), a w ghost wyłączone animacje i filtry. W `render()` stara strona odjeżdża od razu, a nowa buduje się (`build()`) po dwóch klatkach albo najpóźniej po 60 ms. `render.token` unieważnia zaległą budowę. Czas przejścia 300 ms (po przeciągnięciu 240). Na panelu **nie zmierzono** (adb nie był podłączony).
- Czytelność (zrzuty z Błękitem): `DP.inkOn(c)` (luminancja > 0,36 → #121518, inaczej biały). `--on-ink` z motywu i z koloru kafelka; styl `soft` pisze nim na wypełnionym kafelku. Własne tło kafelka ustawia `--ink`/`--ink2` (`.tile` ma teraz `color: var(--ink)`). Błękit: ink #22282e, ink2 #5d666f; `.nm` w soft ma grubość 500 i kolor ink, a `.val` grubość 400. W jasnych motywach bez soft i bez obramowania ikona i stan włączonego kafelka są przyciemnione.

### v0.1.47

- Dźwięk dzwonka: `doorbell.sound` (wbudowane `DP.SOUNDS`: gong/dingdong/trzy/melodia/dzwonek/cichy, generowane przez WebAudio; albo adres `/panelpilot_sounds/…`, `/local/…`, `http(s)`), `soundVol` (5–100, domyślnie 80), `soundRepeat` (1–5). Odtwarza `DP.playSound()` w core.js (wspólne z „Odsłuchaj” w edytorze). W doorbell.js `pointerdown` na oknie i `close()` wyciszają dźwięk (`quiet`).
- Wgrywanie: WS `panelpilot/admin/sounds`, `sound_upload` (base64, do 2 MB, nazwa przez `sound_file_name`), `sound_delete`. Pliki są w `config/panelpilot_sounds`, a `SoundView` udostępnia je bez logowania pod `/panelpilot_sounds/`. APK ma `setMediaPlaybackRequiresUserGesture(false)`, więc dźwięk gra bez dotyku. Na panelu **nie sprawdzono**.

## Instalacja przez HACS

Właściciel chce instalować PanelPilot z GitHuba przez HACS. To **integracja**, nie dodatek Supervisora. HACS nie widzi prywatnych repozytoriów. Kiedy właściciel się zgodzi:

1. Upublicznij repo.
2. Zmień v0.1.0 na zwykłe wydanie, bo HACS domyślnie pomija wydania wstępne.
3. W HA: *HACS → ⋮ → Niestandardowe repozytoria*, adres repo, typ „Integracja”, potem *Pobierz*, restart HA i dodanie integracji.

Później można zgłosić projekt do domyślnej listy HACS. Do tego czasu integrację można skopiować ręcznie do `config/custom_components/`.

## Pliki poza repo

Te pliki są w osobnym **prywatnym** repo `Jabol86/panelpilot-prywatne`, którego nigdy nie upubliczniamy. Jego README mówi, gdzie je skopiować. Nigdy nie wrzucaj ich do tego repo.

- `android/panelpilot.keystore` i `android/keystore.properties`: **klucz podpisu APK** (w prywatnym repo: `klucz/`).
  - **Uwaga:** `tools/build-apk.ps1` przy braku klucza tworzy nowy. APK podpisany nowym kluczem nie zainstaluje się na panelu z wersją z v0.1.0; trzeba by ją najpierw odinstalować.
  - Przed budowaniem wydania sprawdź, czy klucz z prywatnego repo jest w `android/`.
- `_private/moj-pulpit.json`: pulpit właściciela z jego encjami, do wczytania w edytorze w zakładce *Eksport*. Ma 3 strony: Dom, Energia i Muzyka. Stacje radia nie mają jeszcze akcji.
- `_private/prototyp`: stary prototyp z encjami właściciela.
- `_private/wydanie.md`: opis wydania v0.1.0.
- Narzędzia budowania (JDK 17, Gradle, Android SDK, Python, git, gh) były w `%TEMP%\dpb` na domowym komputerze. W biurze trzeba je zainstalować od nowa albo zdać się na CI.

## Czekamy od właściciela

- YAML karty Winampa: encja i akcje 8 stacji (Eska2, ZET, RMF, RMF Classic, RMF MAXX, Eska i dwie niepewne), ewentualnie logo stacji.
- Wersja firmware panelu i czy ADB jest włączone.
- Wynik pierwszej próby na panelu.

## Proponowane kolejne funkcje

1. Instalacja APK z poziomu HA przez ADB (wpisujesz IP panelu).
2. Aktualizacja aplikacji z HA jednym przyciskiem.
3. Angielska wersja interfejsu.
4. Alarm z klawiaturą PIN, interkom między panelami.
5. Asystent głosowy, komunikaty TTS, timery.
6. Gotowe szablony pulpitów, zdjęcia na wygaszaczu.

Kolejność zaproponowana właścicielowi: najpierw próba na panelu, potem punkty 1 i 3.
