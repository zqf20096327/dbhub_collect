# Oblivion Mod Translator

Перевод модов для **Oblivion** с английского на русский. Экспортируйте мод в XML через ESP-ESM Translator, передайте файл агенту и импортируйте переведённую копию обратно.

**[Инструкция для агента](SKILL.md)** · [Настройки модели](config.example.json) ([описание](docs/CONFIG.md)) · [Проверка перевода](https://github.com/VadimGlinskiy/mod-translation-qa)

## Первый перевод

Понадобятся Python 3.10+ и агент, который умеет читать файлы и запускать команды. По умолчанию переводит сам агент. Отдельный API-ключ и локальный сервер не нужны.

1. Скачайте репозиторий целиком и откройте его папку в агенте.
2. В ESP-ESM Translator откройте мод и экспортируйте текст в XML.
3. Отправьте агенту сообщение, заменив пути на свои.

> Используй навык oblivion-mod-translate, прочитай его SKILL.md и переведи `D:\Mods\MyMod.xml` для Oblivion на русский. Если перевод этого мода уже начат, продолжай его существующую work-папку через progress и не запускай prepare повторно.

При первом запуске рабочая папка создаётся в `work\MyMod\` и содержит резервную копию, очередь и итоговый `MyMod_ru.xml`. При повторном запросе продолжайте в найденной существующей папке. Исходный XML остаётся нетронутым.

<details>
<summary>Если переводишь DLC, патч или дополнение к уже переведённому моду</summary>

Это нужно **только** когда есть основной мод и дополнение/патч к нему (для одиночного мода можно пропустить):
- `main_tm.sqlite` (память переводов) автоматически подставляет полностью совпавшие строки как `Auto-TM` **за 0 токенов**.
- `glossary.json` сохраняет те же имена NPC, локаций и терминов в новых строках.

**Промпт агенту (для связки «основной мод + DLC»):**

> Используй навык oblivion-mod-translate и прочитай его SKILL.md. Переведи `D:\Mods\DLC.xml` на русский как дополнение к `work\Main`. Если у этого DLC уже есть work-папка, продолжи её через `progress`. Подготовку из следующей строки выполняй только при первом запуске DLC.<br>
> Если `work\Main\main_tm.sqlite` ещё нет, сначала сделай `tm-import` из `work\Main\Main_ru.xml`. При первом `prepare` подключи `--tm "work\Main\main_tm.sqlite"` и `--extra-glossary "work\Main\glossary.json"`.

**Если нужно запустить команды вручную:**

```powershell
# 1. Сохранить переведённый основной мод в его память переводов
python eet_tool.py tm-import "work\Main\Main_ru.xml" --db "work\Main\main_tm.sqlite"

# 2. Подготовить DLC с этой памятью и глоссарием основного мода
python eet_tool.py prepare "D:\Mods\DLC.xml" --work "work\DLC" --tm "work\Main\main_tm.sqlite" --extra-glossary "work\Main\glossary.json"
```

</details>

Импортируйте `MyMod_ru.xml` в ESP-ESM Translator. Новые переводы получают особый статус `50`. Перед сохранением мода просмотрите спорные строки.

**Если сессия прервалась**, откройте ту же папку и попросите агента продолжить из `work\MyMod` через `progress`. В ней хранятся резервная копия, очередь и принятые переводы. Для другого мода создайте отдельную папку.

## Что учитывает переводчик

Для имён и названий используется перевод 1С. Например, *Champion of Cyrodiil* — «Защитник Сиродила». В книгах скрипт заменяет английские буквицы русскими. Для шрифтов 1С он проверяет `cp1251`, заменяет `ё` на `е`, длинное тире на дефис, а кавычки — на прямые.

Python подставляет известные переводы из базы и памяти переводов, убирает дубли и выдаёт оставшийся текст небольшими порциями. К репликам добавляет доступные сведения о говорящем и квесте. В диалогах агент обращается к игроку на «ты» и избегает указаний на его пол.

## Варианты запуска

<details>
<summary>Подключить навык для повторного использования</summary>

```powershell
git clone https://github.com/VadimGlinskiy/oblivion-mod-translator.git
Set-Location oblivion-mod-translator
```

Если агент читает навыки из `%USERPROFILE%\.agents\skills`, скопируйте [SKILL.md](SKILL.md) в `oblivion-mod-translate\SKILL.md` внутри этого каталога. В копии укажите фактический путь к `eet_tool.py`. Оставьте скрипт, папки `data` и `translator` вместе в репозитории.

</details>

<details>
<summary>Готовые промпты (часть мода, глоссарий, оценка, обновление, QA)</summary>

Для новой работы используется `work\<ИмяМода>\`. Уже начатый перевод продолжается в его существующей рабочей папке.

Промпты перевода используют навык `oblivion-mod-translate`, а промпт проверки вызывает навык `mod-translation-qa`. Перед `prepare` проверь, есть ли для этого XML уже начатая работа. При наличии рабочей папки продолжай её через `progress` и не создавай новую. `prepare` используй только для подтверждённого первого запуска. Для новой версии продолжай с переводов старой через `update-preview` и `update`.

**Только часть мода (`--only`):**

| Категория | Что переводится | Готовый промпт |
|---|---|---|
| `entity` | Предметы, места, NPC, фракции | `Используй навык oblivion-mod-translate, прочитай его SKILL.md и переведи только сущности (--only entity) из D:\Mods\MyMod.xml для Oblivion на русский. Если перевод этого мода уже начат, продолжай его существующую work-папку через progress и не запускай prepare повторно.` |
| `quest` | Названия и стадии квестов | `Используй навык oblivion-mod-translate, прочитай его SKILL.md и переведи только квесты (--only quest) из D:\Mods\MyMod.xml для Oblivion на русский. Если перевод этого мода уже начат, продолжай его существующую work-папку через progress и не запускай prepare повторно.` |
| `dialogue` | Темы диалогов и реплики | `Используй навык oblivion-mod-translate, прочитай его SKILL.md и переведи только диалоги (--only dialogue) из D:\Mods\MyMod.xml для Oblivion на русский. Если перевод этого мода уже начат, продолжай его существующую work-папку через progress и не запускай prepare повторно.` |
| `book` | Книги, записки, терминалы | `Используй навык oblivion-mod-translate, прочитай его SKILL.md и переведи только книги (--only book) из D:\Mods\MyMod.xml для Oblivion на русский. Если перевод этого мода уже начат, продолжай его существующую work-папку через progress и не запускай prepare повторно.` |
| `script` | Сообщения из скриптов | `Используй навык oblivion-mod-translate, прочитай его SKILL.md и переведи только скрипты (--only script) из D:\Mods\MyMod.xml для Oblivion на русский. Если перевод этого мода уже начат, продолжай его существующую work-папку через progress и не запускай prepare повторно.` |

Категории можно сочетать через запятую, например `--only entity,quest,script`.

**Только оценка объёма (`prepare`, без перевода):**
> Используй навык oblivion-mod-translate и прочитай его SKILL.md. Оцени `D:\Mods\MyMod.xml` без перевода. Если work-папка уже есть, возьми сводку через `progress`; запускай `prepare` только при подтверждённом первом запуске. Выведи сводку: всего записей, Auto-BDD, сколько чанков и слов осталось. Перевод пока не начинай.

**Подготовка глоссария (до перевода диалогов):**
> Используй навык oblivion-mod-translate и прочитай его SKILL.md. Найди work-папку этого мода. Если она уже есть, продолжи её через `progress`. Создай `glossary.json` только при его отсутствии и сохрани существующие записи и заметки при обновлении. Если работы ещё нет, подготавливай мод только после проверки, что это первый запуск. Диалоги пока не переводи.

**Продолжить прерванный перевод:**
> Используй навык oblivion-mod-translate и прочитай его SKILL.md. Найди существующую work-папку для `MyMod.xml`, проверь `progress` и продолжи только незавершённые задания. Не запускай `prepare` повторно и не создавай новую папку.

**Обновить перевод под новую версию мода:**
> Используй навык oblivion-mod-translate и прочитай его SKILL.md. Возьми старую work-папку `MyMod` и запусти `update-preview` для `D:\Mods\MyMod_v2.xml`. Затем перенеси завершённые переводы через `update` и продолжи только оставшиеся задания.

**Проверить готовый `_ru.xml` через `mod-translation-qa`:**
> Используй навык `mod-translation-qa`, прочитай его SKILL.md и проверь переведённый `MyMod_ru.xml`. Покажи критичные ошибки с контекстом соседних реплик, файл пока не патчь.

</details>

<details>
<summary>Перевести через LM Studio или llama-server</summary>

Загрузите модель и запустите совместимый сервер. В [config.example.json](config.example.json) указан адрес `http://127.0.0.1:1234/v1`. Сверьте адрес и размер контекста с настройками сервера. Выполните из папки проекта в PowerShell.

```powershell
python eet_tool.py translate "D:\Mods\MyMod.xml" --work "work\MyMod" --mode local --config config.example.json --output "D:\Mods\MyMod_ru.xml"
```

После обрыва повторите команду с `--resume`. Режим можно задать переменной `EET_TRANSLATOR_MODE`. Явный `--mode` имеет приоритет.

</details>

<details>
<summary>Команды Python для проверки и сборки</summary>

Запускайте команды по отдельности из корня репозитория. `prepare` создаёт очередь для нового проекта. Между подготовкой и сборкой агент должен перевести задания по [SKILL.md](SKILL.md).

```powershell
# Оценить объём до начала работы
python eet_tool.py estimate "D:\Mods\MyMod.xml" --config config.example.json --report estimate.json

# Подготовить новый проект
python eet_tool.py prepare "D:\Mods\MyMod.xml" --work "work\MyMod"

# Найти термин в базе игры
python eet_tool.py lookup "Champion of Cyrodiil" "Mundane Ring" "Blackwood Company"

# Проверить состояние и сохранить отчёт
python eet_tool.py progress --work "work\MyMod"
python eet_tool.py audit "D:\Mods\MyMod.xml" --work "work\MyMod" --report "work\MyMod\audit_report.json"

# Собрать перевод в новый файл
python eet_tool.py apply "D:\Mods\MyMod.xml" --work "work\MyMod" --output "work\MyMod\MyMod_ru.xml"
```

**Указывайте `--output` с новым именем файла.** Без этого параметра `apply` может перезаписать исходный XML.

Для вычитки экспортируйте спорные строки, отредактируйте JSONL и импортируйте решения. Для памяти переводов используйте только проверенные XML.

```powershell
# Ручная вычитка спорных строк
python eet_tool.py export-review --work "work\MyMod" --output "work\MyMod\reports\review_edit.jsonl"
python eet_tool.py import-review --work "work\MyMod" --input "work\MyMod\reports\review_edit.jsonl" --author "editor"

# Глоссарий, память переводов и точечная правка "вы/ты"
python eet_tool.py build-glossary --work "work\MyMod"
python eet_tool.py slice-all --work "work\MyMod"
python eet_tool.py slice-glossary --work "work\MyMod" --chunk dial_01
python eet_tool.py tm-import "D:\Mods\FinishedMod.xml"
python eet_tool.py extract-pronouns --work "work\MyMod" --mode vy
```

Облачные режимы `cloud` и `hybrid` требуют отдельной настройки провайдера, ключа, тарифов, разрешения `allow_cloud` и лимита `--max-cost-usd`. В этих режимах текст может передаваться внешнему сервису.

Полный список команд — `python eet_tool.py --help`. Справка по отдельной команде — например, `python eet_tool.py translate --help`.

</details>

<details>
<summary>Замеры на реальном моде</summary>

A/B-тест в двух пустых сессиях на **`thievery_DEE1AC14.xml`** (833 записи, 503 переведённые строки, без субагентов, данные из `opencode.db`):

| Показатель | Без скилла (A) | Со скиллом (B) | B, только перевод* |
|---|---:|---:|---:|
| Всего токенов | 12 165 419 | **10 181 571** (-16,3%) | **4 052 681** |
| Cache read | 11 774 208 | **9 757 440** (-17,1%) | **3 693 184** |
| Input (uncached) | 273 066 | 301 499 (+10,4%) | **260 561** |
| Output | 44 683 | 44 646 (-0,1%) | **33 965** |
| Reasoning | 73 462 | 77 986 (+6,2%) | **64 971** |
| Время | 20 мин 22 с | **17 мин 59 с** (-11,7%) | **14 мин 03 с** |
| Пропущено `SCPT.SCDA` | 119 | **0** | **0** |
| Затёрто старых `STATUS=98/52` | 136 | **0** | **0** |

*\*В «Со скиллом (B)» включён сбор подробного отчёта из `opencode.db` (как в A — для честного сравнения). В «B, только перевод» отчёт вычтен (`6,06M` cache read и `4 мин 17 с`).*

- **Без скилла (A):** пропущено 119 `SCPT.SCDA`, затёрто 136 старых статусов (`98`/`52`), канон 1С нарушен («Черный конь», «Тибер Септим I», «имп»), книга *The Real Barenziah* переведена с нуля, 3 ошибки пола ГГ.
- **Со скиллом (B):** все 503 строки переведены в `STATUS=50`, старые статусы целы, *The Real Barenziah* подхвачена по 1С (`1c_refs`, сходство `0,799`), `Auto-1C` сэкономил 21 строку и дедупликация — 12. Аудит чистый (`0` ошибок).

### Проверка очереди на втором моде

На живом прогоне мода `The Last Thundercat_EFC39925.xml` (119 записей, 84 переводимые строки: сущности, скрипты, журнал квеста, книга и 6 тем диалогов) весь перевод от `prepare` до готового XML уложился в **5 задач** и **11 вызовов инструментов** — 6 запусков скрипта и 5 записей файла ответа. Отдельно читать файлы задач агенту вообще не пришлось: все 5 пачек (от 717 Б до 7,2 КБ в компактном JSON) поместились в `--inline auto`, а все 6 диалоговых сцен ушли одной пачкой без разрывов. Для сравнения, по старой схеме (без упаковки целых сцен и без `--next --inline`) этот же мод требовал 11 задач и примерно 36–38 вызовов — больше чем в три раза чаще. Все 84 строки приняты с первой попытки, аудит прошёл с нулём ошибок и предупреждений.

</details>

<details>
<summary>Обновление перевода после новой выгрузки EET</summary>

У повторной выгрузки EET может измениться суффикс из восьми шестнадцатеричных символов в имени XML. Для `LondonWorldSpace_AC4EA662.xml` стабильный ключ мода — `LondonWorldSpace`. Новые рабочие папки используют этот ключ. Старую папку с суффиксом ищут по `manifest.json`, а программа сохраняет её без изменений.

Эти команды описывают работу агента. Пользователю не нужно запускать их вручную или переносить папки. Для уже начатого перевода агент сам проверит текущую работу через `progress`. При новом экспорте XML он сам выполнит предварительный просмотр и обновление. При пропуске `--work` программа сама выберет стабильную папку или следующую папку версии. В JSON-отчёте обновления поле `target_work` показывает выбранный путь. Повтор той же команды с тем же XML продолжит эту папку.

```powershell
# Для старой папки work\LondonWorldSpace_ABCD0001 и нового файла LondonWorldSpace_AC4EA662.xml
python eet_tool.py update-preview "LondonWorldSpace_AC4EA662.xml" --previous-work "work\LondonWorldSpace_ABCD0001"
python eet_tool.py update "LondonWorldSpace_AC4EA662.xml" --previous-work "work\LondonWorldSpace_ABCD0001"
# Возьмите путь target_work из JSON и продолжите перевод только в нём
python eet_tool.py progress --work "<target_work>" --json
```

Старая рабочая папка и оба XML остаются неизменными. Совпадения по изменившемуся FormID переносятся только при уникальной структурной идентичности. Если текст или контекст изменились, запись остаётся в очереди. Неоднозначные совпадения автоматически не переносятся.

Пример запроса агенту

> Продолжи перевод новой выгрузки `LondonWorldSpace_AC4EA662.xml` из существующей рабочей папки. Используй навык перевода нужной игры, сначала запусти `update-preview`, затем `update` без `--work`, возьми `target_work` из отчёта и продолжи перевод в этой папке. Сохрани прежнюю рабочую папку и не начинай перевод заново.

</details>

<details>
<summary>Portable-сборка для Windows (<code>dist\oblivion-translate\</code>)</summary>

Автономный запуск без установки Python — соберите папку скриптом `packaging/build_windows.ps1`:

```powershell
.\packaging\build_windows.ps1
.\dist\oblivion-translate\oblivion-translate.exe --help
```

Замените `python eet_tool.py` в командах выше на `.\dist\oblivion-translate\oblivion-translate.exe`. Рядом с исполняемым файлом должны лежать папки `_internal` и `data`.

</details>

## Что нового в Core v2.0.0

Основной цикл работы агента упрощён до **4 команд** (Python берёт на себя миграции, бэкапы, проверку глоссария и сборку):

```powershell
# 1. Продолжить существующий проект (с автомиграцией) или подготовить новый
python eet_tool.py start "<mod.xml>" --work "<work>"

# 2. Получить следующую партию
python eet_tool.py next-task --work "<work>" --pack-scenes --inline auto

# 3. Отправить ответ (файл или stdin через --response -) и сразу получить следующую задачу
python eet_tool.py submit-task --work "<work>" --task-id "<id>" --response - --next --inline auto

# 4. Финализация: glossary-sync -> apply -> verify-output -> опциональный --clean
python eet_tool.py finalize "<mod.xml>" --work "<work>" --output "<work>\<mod_ru.xml>"
```

### Глоссарий, диагностика и обслуживание

- **SQLite как единый источник истины** (`state/project.sqlite`, схема `v4`, версионируемые миграции `translator/migrations/` с автобэкапом через SQLite Backup API в `state/backups/`).
- **Компактный `GLOSSARY.md` (`glossary-view:2`)** — только полезные термины, повторы `×N`, гендерные пары (`М`/`Ж`), контекстные значения и утверждённые компоненты (без технического шума и ложных `homonym`). Открытые конфликты вынесены в `reports/GLOSSARY_CONFLICTS.md`.
- **Единое ядро `core v2.0.0`** — 24 общих модуля (`translator/core/`, `translator/profile/`, `translator/core/manifest.json`), двухуровневая проверка `tests/test_shared_contract.py`, 0 внешних Python-зависимостей.
- **Команды глоссария и обслуживания:** `doctor [--repair]`, `glossary-migrate`, `glossary-lookup --term <t> [--evidence]`, `glossary-render`, `glossary-auto-resolve [--apply]`, `glossary-review-next [--group-series]`, `glossary-review-submit --response <file|->`, `glossary-sync [--apply]`, `glossary-history`, `glossary-rollback [--apply]`, `verify-output`, `work-clean [--dry-run]`.
- Для новых проектов доступна чистая раскладка `v2`: `source/`, `state/{tasks,answers,backups}/`, `exports/translations/`, `reports/` (существующие папки `v1` работают без переименования).

<details>
<summary>Где что лежит</summary>

| Путь | Что это |
|---|---|
| `eet_tool.py` | Точка входа CLI (`start`, `prepare`, `progress`, `next-task`, `submit-task`, `finalize`, `doctor`, `glossary-*`, `update-preview`, `update`, `audit`, `apply`, `verify-output`, `work-clean`). |
| `translator/` | Ядро `v2.0.0` (`core/`, `profile/`, `migrations/`): единый источник SQLite (`glossary_store.py`, `state.py`), классификатор и представления (`glossary_classifier.py`, `glossary_view.py`), очередь и резервирование (`agent_queue.py`), надёжность и протокол (`project_reliability.py`, `project_state_machine.py`, `cli_protocol.py`, `domain_model.py`, `workspace_layout.py`), провайдеры и цены (`providers.py`, `cost.py`). |
| `data/` | База официального перевода (`BDD_*.xml.gz` → `bdd.sqlite`) и память переводов (`tm.sqlite`). |
| `config.example.json` + [docs/CONFIG.md](docs/CONFIG.md) | Шаблон настроек для локальной/облачной модели и описание всех полей. |
| `SKILL.md` | Короткая инструкция для агента (правила игры, формат ответов, команды). |
| `work\<ИмяМода>\` | Рабочая папка конкретного мода: `orig_backup.xml` (копия исходника), `manifest.json`, `output_registry.json`, `chunks\`, `out\`, `state\project.sqlite`, при обновлении — `update_report.json` и `update_conflicts.json`. |
| `packaging/` | Скрипты portable-сборки для Windows (`build_windows.ps1`). |
| `tests/` | Автотесты (`python -m unittest discover -s tests`). |

</details>

---

**Другие игры:**

[Morrowind](https://github.com/VadimGlinskiy/morrowind-mod-translator) · [Skyrim](https://github.com/VadimGlinskiy/skyrim-mod-translator) · [Fallout 3](https://github.com/VadimGlinskiy/fallout3-mod-translator) · [Fallout: New Vegas](https://github.com/VadimGlinskiy/vegas-mod-translator) · [Fallout 4](https://github.com/VadimGlinskiy/fallout4-mod-translator) · [Apache 2.0](LICENSE)

<details>
<summary>Автономная установка (Windows x64) и безопасное обновление одним промптом</summary>

Готовый архив релиза: `oblivion-translate-<version>-windows-x64.zip` вместе с `.sha256` и манифестом `version.json`. Пользовательские проекты (`--work`) всегда хранятся вне заменяемой папки навыка.

**Промпт установки / проверки:**
> Найди последний стабильный релиз `oblivion-translate-*-windows-x64.zip` в GitHub Releases репозитория `oblivion-mod-translator`, сверь SHA-256 по файлу `.sha256`, распакуй во временный каталог и установи в `%USERPROFILE%\.agents\skills\oblivion-translate` (не перезаписывая папки проектов пользователя). При ошибке проверки оставь предыдущую рабочую версию.

**Локальная сборка переносимого ZIP:**
```powershell
.\packaging\build_windows.ps1 -CreateZip
```

**Безопасное обновление / возврат версии (без затрагивания `--work`):**
```powershell
.\packaging\update_bundle.ps1 -InstallDir "<папка_навыка>" -CandidateDir "<новая_поставка>"
.\packaging\update_bundle.ps1 -InstallDir "<папка_навыка>" -Rollback
```

</details>
