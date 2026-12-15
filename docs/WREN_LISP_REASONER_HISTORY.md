# Wren + Lisp Reasoner — historia projektu i handoff

**Stan dokumentu:** 15 grudnia 2026  
**Repozytorium:** `jarohull-ai/wren-lisp-reasoner`  
**Cel:** przekazać przyszłej instancji pełny kontekst projektu bez polegania na historii czatu.

## 1. Punkt wyjścia

Projekt zaczął się od małego P.O.C. w Rust: host Rust miał osadzać Lisp,
wykonywać mutacje, zapisywać je w Git i przywracać poprzednią wersję. Pierwsza
implementacja używała `lisp = "0.0.2"`. Kompilacja przechodziła, ale uruchomienie
na Linux x86_64 kończyło się naruszeniem ochrony pamięci wewnątrz `lisp-vm`.

Wniosek: nie naprawialiśmy tego runtime'u na siłę. Wykonawcę Lisp zastąpiono
zewnętrznym procesem `elisp`, z timeoutem i przechwytywaniem stdout/stderr.
P.O.C. potwierdził główną ideę: kod może być generowany, wykonywany,
oceniany, zapisywany w Git i odtwarzany.

## 2. Od P.O.C. do silnika wymiennego

Później P.O.C. został uporządkowany jako silnik z czterema rolami:

- **Generator** — dostarcza kod lub propozycję;
- **Executor** — wykonuje kod w zewnętrznym procesie;
- **Evaluator** — ocenia wynik lub propozycję;
- **Memory** — zapisuje historię i umożliwia rollback.

Dodano generator CLI i plikowy, wykonawcę Elisp z timeoutem, evaluatory
pozytywnego wyniku, whitelisty, typu wyniku, eksploracji i watchdogów oraz
pamięć Git. W praktyce najważniejsza lekcja była prosta: LLM może proponować,
ale granice wykonania, walidacja i historia muszą być deterministyczne.

## 3. JFP i osobne procesy

Następny etap wprowadził JFP jako protokół stdio między hostem a pluginem.
Powstał długo żyjący plugin Elisp, obsługujący wiele poleceń, timeout,
MSG_ID i korelację odpowiedzi. Później dodano analogiczny kierunek dla
pluginu Python.

JFP nie jest hostem aplikacji. Jest kontraktem komunikacyjnym między hostem
a executorami. Reasoner i wykonawca mogą być osobnymi procesami, ale Wren
pozostaje właścicielem decyzji.

## 4. Wren i Lisp Reasoner

Równolegle powstał osobny `lisp-reasoner`: deterministyczna warstwa faktów,
reguł, zapytań i dowodów. Wren nie przekazuje jej władzy wykonawczej.

Główne statusy:

- `OK` — istnieje dowód z faktów i/lub reguł;
- `UNKNOWN` — brak wystarczających podstaw w aktualnym snapshotcie;
- `ERROR` — błąd techniczny, transportowy, timeout lub protokołu.

`UNKNOWN` nie oznacza zgody. `ERROR` nie oznacza braku dowodu. To rozróżnienie
jest częścią kontraktu i musi pozostać widoczne w logach oraz odpowiedziach.

## 5. Snapshot i dane runtime

Dodano snapshot wiedzy oraz generator faktów runtime, początkowo dla stanu
plików. Testowano idempotentne odświeżanie i konflikt danych. Fakty pochodne,
takie jak `plan-ready`, mogą wynikać z reguł; nie należy mylić ich z surowym
odczytem systemu.

Reasoner nie sprawdza prawdomówności modelu. Sprawdza tylko jawny atom względem
snapshotu i reguł. Deterministyczne bramki Wren nadal odpowiadają za weryfikację
rzeczywistego stanu plików i rezultatów.

## 6. Tryby bezpieczeństwa

Ustalony, zweryfikowany baseline:

```text
autonomous_loop=false
autonomy_mode=PLAN_ONLY
reasoning_mode=ADVISORY
```

`ADVISORY` zapisuje wynik Reasonera jako informację. `PLAN_ONLY` ogranicza
wykonywanie propozycji do planowania i walidacji. Pełna autonomia nie jest
obecnie uznana za bezpieczną produkcyjnie.

Nie włączać bez osobnej decyzji i testu na izolowanej kopii:

- `autonomous_loop`;
- `longrun_autonomous`;
- `initiative`;
- `unattended`;
- `automation`, `app_control`, `browser_control`;
- `parallel_act` i inne tryby automatycznego działania.

Przed eksperymentem autonomicznym potrzebne są: kopia projektu, katalog
testowy, backup, czytelny dziennik, ręczny stop i sprawdzony rollback.

## 7. Integracja z Wren

Wren ma klienta Reasonera, warstwę advisory, generator snapshotu i punkty
bridge'a `/reason`, `/prove`, `/reason-refresh`. Planner może wygenerować
`REASON:`, ale atom musi być walidowany składniowo przed wysłaniem.

Obserwacje pokazały, że planner potrafi generować poprawne atomy, ale czasem
dryfuje lub opisuje stan pliku niezgodnie z rzeczywistością. Dlatego tekst
modelu nie jest ground truth. Ground truth to odczyt systemu, deterministyczny
gate i odpowiedź Reasonera.

## 8. Porządkowanie repozytoriów

Stara gałąź Wren została zachowana jako historia i laboratorium. Utworzono
czystą gałąź/projekt:

```text
/home/jaro/Work/wren-lisp-reasoner
```

To jest kanoniczna instancja do dalszej pracy. Stare eksperymenty trafiły do
lokalnego archiwum, a niepotrzebne katalogi robocze usunięto dopiero po ich
zabezpieczeniu. Oryginalny Wren Bunny Xii jest opisany i przypisany w
`ORIGIN.md` oraz README.

## 9. Aktualny proces i uruchamianie

Kanoniczny launcher:

```text
/home/jaro/Work/wren-lisp-reasoner/run-wren-qt.sh
```

Kanoniczna binarka:

```text
/home/jaro/Work/wren-lisp-reasoner/ui_qt/build/wren-qt
```

Bridge uruchamia się z:

```text
/home/jaro/Work/wren-lisp-reasoner/tools/qt_bridge.py
```

Weryfikować zawsze ścieżkę binarki, `cwd`, `WREN_ROOT` i proces `qt_bridge.py`.
Nie zakładać, że podobne okno oznacza tę samą instancję.

## 10. Modele, klucze i TTS

Modele Ollama są globalne dla maszyny i są wykrywane przez `/api/tags`.
Aktualnie dostępne były m.in. `deepseek-coder-v2:16b`, `ornith-1.5-9b-q5`,
`jan-v35-4b-goose`, `jan-code4b-goose` i `gemma4:e4b-it-qat`.

Nowa instancja ma lokalny, ignorowany przez Git stan:

- `self/switches.json` — wybór modelu, TTS i trybów;
- `self/api_keys.json` — klucze providerów, prawa `0600`.

Kluczy nie wolno commitować ani wypychać na GitHuba. TTS może korzystać z
Edge Neural lub lokalnych plików Piper. Brak modelu w repo nie oznacza, że
model nie istnieje — modele Ollama i klucze są stanem maszyny, nie kodem.

## 11. Testy i wynik

Skupiony zestaw integracyjny Reasoner/Wren przechodził jako:

```text
44 passed, 2 skipped
```

Weryfikowano klienta Reasonera, advisory, snapshot plików, bridge i gate
`PLAN_ONLY`. Weryfikowano również uruchomienie właściwej binarki Qt oraz
backendu bridge.

## 12. Najważniejsze decyzje

1. Nie zmieniać wag modelu; rozwijać agenta i jego jawne warstwy danych.
2. Lisp traktować jako język reprezentacji faktów, reguł i dowodów.
3. Badać możliwość kontrolowanej redefinicji reguł bez przebudowy hosta.
4. Nie dawać Reasonerowi prawa wykonywania akcji.
5. Zachować `OK` / `UNKNOWN` / `ERROR` jako odrębne stany.
6. Dokumentować eksperyment jako laboratoryjny proof of concept / proof of work.
7. Trzymać kod, historię i lokalny stan maszyny osobno.

## 13. Następny rozsądny krok

Nie włączać jeszcze pełnej autonomii. Najpierw utrzymywać działający baseline,
testować ręczne przypadki advisory, sprawdzać logi i dopiero potem rozważać
pojedyncze, odwracalne rozszerzenia na izolowanym katalogu.

### Źródła w repo

- `PROJECT_CONTEXT.md`
- `REASONER_ARCHITECTURE.md`
- `LIMITATIONS_REASONER.md`
- `HISTORY_REASONER.md`
- `DECISIONS_REASONER.md`
- `WREN_INSTANCE.md`
- `CLEANUP_MAP.md`
- `TEST_REPORT_REASONER.md`
