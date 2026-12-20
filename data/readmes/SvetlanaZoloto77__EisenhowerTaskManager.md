# Менеджер задач (Матрица Эйзенхауэра) 📱

Кроссплатформенное мобильное приложение для Android, разработанное на C# (.NET MAUI). Приложение помогает расставлять приоритеты в задачах, автоматически распределяя их по 4 квадрантам матрицы Эйзенхауэра.

## 🛠 Технологический стек
* **Язык:** C#
* **Фреймворк:** .NET MAUI (XAML для UI)
* **База данных:** SQLite (библиотека `sqlite-net-pcl`)
* **Среда разработки:** Visual Studio 2022, Android Emulator (Pixel 7, API 31)

## ✨ Функционал
* Добавление задачи с названием и описанием.
* Отметка признаков «Срочно» и «Важно» через чекбоксы.
* Автоматическое определение квадранта (Важно и срочно, Не срочно, Срочно но не важно, Не обязательно).
* Удаление конкретной задачи или полная очистка списка.
* **Сохранение данных в локальную БД SQLite** (задачи не исчезают после перезапуска приложения).

## 📸 Скриншоты
<img width="235" height="564" alt="image" src="https://github.com/user-attachments/assets/46ca8a56-3937-4591-aacb-cfa3e5154925" />
<img width="238" height="543" alt="image" src="https://github.com/user-attachments/assets/94f7ef98-0a5e-40bc-a940-7bbe9b301b5e" />
<img width="237" height="539" alt="image" src="https://github.com/user-attachments/assets/1d4fed5b-9f7e-40d2-a12c-fe06a7fef529" />

## 📊 Модель данных и бизнес-логика

### Новые возможности (Features)
- Добавлена кнопка смены темы оформления 
по пожеланию тестировщиков.
<img width="359" height="807" alt="10 202855" src="https://github.com/user-attachments/assets/05d750fd-7447-44e5-a712-0bcb63939981" />
<img width="356" height="799" alt="02803" src="https://github.com/user-attachments/assets/e0a35c56-7bca-42f2-aa6f-559483607d52" />

### Структура таблицы `Tasks` (SQLite)

| Поле | Тип данных | Ограничения | Описание |
| :--- | :--- | :--- | :--- |
| `Id` | `INTEGER` | `PRIMARY KEY, AUTOINCREMENT` | Уникальный идентификатор задачи |
| `Title` | `TEXT` | `NOT NULL` | Заголовок задачи |
| `Description` | `TEXT` | `NULL` | Подробное описание задачи |
| `IsUrgent` | `BOOLEAN` | `NOT NULL, DEFAULT 0` | Признак срочности |
| `IsImportant` | `BOOLEAN` | `NOT NULL, DEFAULT 0` | Признак важности |
| `CreatedAt` | `DATETIME` | `NOT NULL` | Дата и время создания записи |

### Правила распределения по квадрантам (Decision Table)

| Срочно (`IsUrgent`) | Важно (`IsImportant`) | Целевой квадрант | Рекомендуемое действие |
| :---: | :---: | :--- | :--- |
| `true` | `true` | **Квадрант I:** Важно и срочно | Выполнить немедленно |
| `false` | `true` | **Квадрант II:** Важно, но не срочно | Запланировать в календарь |
| `true` | `false` | **Квадрант III:** Срочно, но не важно | Делегировать |
| `false` | `false` | **Квадрант IV:** Не срочно и не важно | Исключить / отложить |

## 🚀 Как запустить
1. Склонируйте репозиторий.
2. Откройте файл решения `.sln` (или `.slnx`) в Visual Studio.
3. Выберите эмулятор Android в верхней панели и нажмите `F5` (Запустить).

## ⚠️ Решенные проблемы в процессе разработки
* Настроен атрибут `android:exported="true"` в `AndroidManifest.xml` (требование Android 12+).
* Настроено наследование `MauiAppCompatActivity` и атрибуты `[Activity]` для корректной точки входа.
* Настроен `<TargetFrameworks>net8.0-android</TargetFrameworks>` в `.csproj` для правильной сборки APK.

## 📬 Контакты
- **Email:** [sverchock-kungur@mail.ru](mailto:sverchock-kungur@mail.ru)
- **ВКонтакте:** [Написать мне](https://vk.com/id192747624)
