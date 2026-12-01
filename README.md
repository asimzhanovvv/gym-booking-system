<div align="center">

<a href="https://quatgym.pythonanywhere.com"><img src="docs/readme/banner.svg" width="100%" alt="QUAT gym · Gym Booking System"></a>

<img src="docs/readme/typing.svg" width="760" alt="Book classes, enter by QR, train with the AI trainer">

<p>
  <a href="https://quatgym.pythonanywhere.com"><img src="https://img.shields.io/badge/LIVE_DEMO-quatgym.pythonanywhere.com-D7192A?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Live demo"></a>
</p>

<p>
  <img src="https://img.shields.io/badge/Python-3.12+-0B0B0C?style=for-the-badge&logo=python&logoColor=FFD43B" alt="Python">
  <img src="https://img.shields.io/badge/Django-6-0B0B0C?style=for-the-badge&logo=django&logoColor=white" alt="Django">
  <img src="https://img.shields.io/badge/SQLite-20_tables-0B0B0C?style=for-the-badge&logo=sqlite&logoColor=5CB8E6" alt="SQLite">
  <img src="https://img.shields.io/badge/PWA-installable-0B0B0C?style=for-the-badge&logo=pwa&logoColor=white" alt="PWA">
  <img src="https://img.shields.io/badge/AI-OpenRouter-0B0B0C?style=for-the-badge&logo=openai&logoColor=white" alt="OpenRouter">
  <img src="https://img.shields.io/badge/Hosted_on-PythonAnywhere-0B0B0C?style=for-the-badge&logo=python&logoColor=D7192A" alt="PythonAnywhere">
</p>

<p>
  <a href="https://github.com/asimzhanovvv/gym-booking-system/actions/workflows/tests.yml"><img src="https://img.shields.io/github/actions/workflow/status/asimzhanovvv/gym-booking-system/tests.yml?branch=main&style=flat-square&label=92%20tests&logo=githubactions&logoColor=white&color=1FA463" alt="Tests"></a>
  <img src="https://img.shields.io/github/last-commit/asimzhanovvv/gym-booking-system?style=flat-square&color=D7192A&label=last%20commit" alt="Last commit">
  <img src="https://img.shields.io/github/commit-activity/t/asimzhanovvv/gym-booking-system?style=flat-square&color=D7192A&label=commits" alt="Commits">
  <img src="https://img.shields.io/github/contributors/asimzhanovvv/gym-booking-system?style=flat-square&color=D7192A" alt="Contributors">
  <img src="https://img.shields.io/github/languages/top/asimzhanovvv/gym-booking-system?style=flat-square&color=0B0B0C" alt="Top language">
  <img src="https://img.shields.io/github/repo-size/asimzhanovvv/gym-booking-system?style=flat-square&color=0B0B0C" alt="Repo size">
  <img src="https://img.shields.io/badge/languages-EN_·_RU_·_KZ_·_中文-0B0B0C?style=flat-square" alt="Languages">
</p>

**[Live demo](https://quatgym.pythonanywhere.com)** · **[Demo logins](LOGINS.md)** · **[Features](#-features)** · **[Quick start](#-quick-start)** · **[Team](#-team-10)** · **[Documents](#-project-documents)**

</div>

<br>

## 🏋️ About

**QUAT gym** is a web app for a fitness club. Members buy a membership, book group classes, enter the gym with a dynamic QR code and train with a personal program that an AI trainer can rebuild. Trainers see who came by the pass scan, the front desk scans and activates cash payments, a tablet works as the turnstile, and the manager gets reports.

It installs on a phone like a native app (PWA, works offline for the pass) and speaks four languages: English, Русский, Қазақша, 中文.

> Built by **Team 10** for the *Business Information Systems* course at **KBTU** (Monday 16:00 to 19:00 group), weeks 9 to 14 of the fall 2026 semester.

<div align="center">
  <img src="docs/readme/app-mobile.png" width="100%" alt="QUAT gym on the phone: home, training, pass, live class, profile">
</div>

<br>

<table>
<tr>
<td width="38%" align="center">
  <img src="docs/readme/app-demo.webp" width="300" alt="The member app in motion">
</td>
<td width="62%">

### 📱 One app for the member

- **Home**: membership status, season of flames, quick links
- **Training**: group classes and a personal program in one tab
- **Pass**: QR code that changes every 30 seconds, also offline
- **Flames**: gym days, weekly streak, levels, monthly rating
- **Profile**: activity calendar, workouts, weight history

Liquid Glass tab bar with a sliding lens on the phone, tabs in the header on the computer. Dark, light or system theme. The next tab is loaded while your finger is still on it, so pages open at once.

</td>
</tr>
</table>

## ✨ Features

<table>
<tr>
<td width="50%" valign="top">

#### 🙋 Member
- Register with body data and a goal, password hashing
- 5 wrong passwords lock the email for 5 minutes
- Buy a plan: Kaspi / card *(demo)* or cash at the front desk
- Cancel a reservation, refund within 3 days
- Book and cancel classes (2 hour rule), **no overbooking**
- **Waiting list**: the first in the queue is booked automatically when a place opens, with a notification
- Live class ring with the time left and 100 motivating lines, 1 to 5 star rating after the class

</td>
<td width="50%" valign="top">

#### 🤖 Personal training + AI
- Program by days per week with split advice (full body, upper / lower, push / pull / legs)
- Workout of the day from our research table of **45 exercises** (tier 1 to 5 per goal)
- **AI trainer** (OpenRouter, DeepSeek) rebuilds the workout as checked JSON, 3 redos a day
- Your wish is **checked by code**: "no barbell", "the bench is busy", "knee hurts", "no jumping" in 4 languages
- Exercise library with photos, filters and favorites
- Without an API key it still works: another variant from our table

</td>
</tr>
<tr>
<td width="50%" valign="top">

#### 🚪 Front desk and turnstile
- **Dynamic QR**: HMAC signature of a 30 second window, made on the phone
- A screenshot gets old in a minute, every code opens the gate **once**
- Camera scanner at the front desk, USB scanner or typed code
- Turnstile tablet: full screen camera, green or red
- One counted visit per day, the scan also marks class attendance
- Cash payments activated or cancelled at the desk

</td>
<td width="50%" valign="top">

#### 📊 Trainer and manager
- Trainer **My classes**: who is in the gym right now, by the scan
- Trainer statistics: rating trend by week, advice, member comments
- Manager: weekly classes, main trainer + co-trainers, busy trainer and hall checks, change or cancel with a notification
- Reports: fill rate, show rate, no-shows, revenue, busiest hours
- Month report with the best trainers and advice
- Staff accounts with a temporary password, roles with **403** for a wrong role, Django admin for every table

</td>
</tr>
</table>

## 🔐 Entry by dynamic QR

<table>
<tr>
<td width="55%">
  <img src="docs/readme/gate-demo.webp" width="100%" alt="Turnstile tablet: green for a valid pass, red for an old code">
</td>
<td width="45%">

```mermaid
sequenceDiagram
    autonumber
    participant P as 📱 Member phone
    participant G as 🚪 Gate tablet
    participant S as 🖥 Django
    P->>P: QR = code + window + HMAC (every 30 s)
    G->>S: scanned text
    S->>S: signature, window, used before?
    S->>S: active membership?
    alt valid
        S-->>G: green · visit counted
    else old / used / no membership
        S-->>G: red + reason
    end
```

</td>
</tr>
</table>

## 🖥 For the staff

<div align="center">
  <img src="docs/readme/app-desktop.png" width="100%" alt="Classes, reports, trainer profile and front desk on the computer">
</div>

<br>

<div align="center">
  <img src="docs/readme/numbers.svg" width="100%" alt="Project in numbers">
</div>

## 🏗 Architecture

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#1A1A1E','primaryTextColor':'#F4F1EC','primaryBorderColor':'#D7192A','lineColor':'#D7192A','secondaryColor':'#2A0C10','tertiaryColor':'#121214','fontFamily':'Inter, sans-serif'}}}%%
flowchart LR
    subgraph Clients
        M["📱 Member PWA<br/>service worker · offline pass"]
        D["🖥 Staff browser<br/>desk · classes · reports"]
        T["🚪 Gate tablet<br/>camera scanner"]
    end
    subgraph Server["PythonAnywhere"]
        V["Django views<br/>roles · 403"]
        SV["services.py<br/>transactions · rules"]
        I["i18n<br/>EN · RU · KZ · 中文"]
        W["wish.py + ai_coach.py<br/>checked AI output"]
    end
    DB[("SQLite<br/>20 tables")]
    AI["OpenRouter<br/>DeepSeek"]
    M --> V
    D --> V
    T --> V
    V --> SV --> DB
    V --> I
    V --> W --> AI
```

More: [architecture diagram](docs/architecture.svg) · [ER diagram](docs/er_diagram.svg) · [use-case diagram](docs/use_case_diagram.svg)

## 🧰 Tech stack

<div align="center">
  <img src="https://skillicons.dev/icons?i=python,django,sqlite,js,html,css,git,github&theme=dark" alt="Python, Django, SQLite, JavaScript, HTML, CSS, Git, GitHub">
</div>

| Layer | What we use |
|---|---|
| Backend | Python, Django 6, Django ORM, transactions, `select_for_update` for bookings |
| Database | SQLite, 20 tables, 16 migrations, unique constraints (one visit per day) |
| Frontend | Django templates, our own CSS (no framework), vanilla JavaScript |
| PWA | manifest, service worker with versioned cache and tab prefetch, offline pass |
| QR | segno (server), qrcode-generator + WebCrypto (phone), jsQR + BarcodeDetector (scanner) |
| AI | OpenRouter API (DeepSeek), strict JSON, wish parser in 4 languages |
| Tests | Django TestCase, 92 tests, GitHub Actions on every push |
| Hosting | PythonAnywhere (HTTPS), settings from `.env` |

## 🚀 Quick start

**Windows:** double click **`run.bat`**. It installs the requirements, creates the database with test data and opens http://127.0.0.1:8000

<details>
<summary><b>macOS / Linux / manual</b></summary>

```bash
git clone https://github.com/asimzhanovvv/gym-booking-system.git
cd gym-booking-system
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed          # test data: classes, members, ratings, visits
python manage.py runserver
```
</details>

<details>
<summary><b>AI trainer key (optional)</b></summary>

Copy `.env.example` to `.env` next to `manage.py` and put your key in `OPENROUTER_API_KEY=`. Never commit `.env`. Without a key the app works, the AI button gives another variant from our exercise table.
</details>

| Script | What it does |
|---|---|
| `run.bat` | install, migrate, seed, start the server |
| `run_tests.bat` | run the 92 automated tests |
| `reset_data.bat` | restore the test data |

## 🔑 Demo logins

Password for every demo account: **`gym12345`**. Full list with what to show: **[LOGINS.md](LOGINS.md)**

| Role | Login | Try this |
|---|---|---|
| 🙋 Member | `member1@gym.kz` | Training → Personal · AI → Redo with AI |
| 🙋 Member in a class today | `member2@gym.kz` | Pass → scan at the gate → live class ring |
| 🏋️ Trainer | `aliya@gym.kz` | Profile: rating trend and advice |
| 🧾 Front desk | `reception@gym.kz` | Scan with camera, cash payments |
| 🚪 Turnstile tablet | `gate@gym.kz` | full screen scanner: green / red |
| 📈 Manager | `manager@gym.kz` | Classes, Reports, Month report, Staff |

## 👥 Team 10

<table>
<tr>
<td align="center" width="20%"><a href="https://github.com/asimzhanovvv"><img src="https://github.com/asimzhanovvv.png?size=160" width="88" alt="Radmir"><br><b>Radmir Assimzhanov</b></a><br><sub>Application &amp; Development</sub></td>
<td align="center" width="20%"><a href="https://github.com/Assan-Bakhyt"><img src="https://github.com/Assan-Bakhyt.png?size=160" width="88" alt="Bakhyt"><br><b>Bakhyt Assan</b></a><br><sub>Architecture &amp; Security</sub></td>
<td align="center" width="20%"><a href="https://github.com/Rusikkooo"><img src="https://github.com/Rusikkooo.png?size=160" width="88" alt="Ruslan"><br><b>Ruslan Myrzabayev</b></a><br><sub>Data &amp; Database</sub></td>
<td align="center" width="20%"><a href="https://github.com/AushetAskhat"><img src="https://github.com/AushetAskhat.png?size=160" width="88" alt="Askhat"><br><b>Askhat Aushet</b></a><br><sub>Systems Analysis &amp; Requirements</sub></td>
<td align="center" width="20%"><a href="https://github.com/Nizhatt"><img src="https://github.com/Nizhatt.png?size=160" width="88" alt="Nizhat"><br><b>Nizhat Yussupzhanov</b></a><br><sub>Testing, Analytics &amp; Integration</sub></td>
</tr>
</table>

| Student ID | Member | Main contribution |
|---|---|---|
| 24B031653 | [Radmir Assimzhanov](https://github.com/asimzhanovvv) | frontend (pages, design, PWA), payments, waiting list, AI trainer with wish check, theme and language, trainer "My classes", deploy |
| 24B031652 | [Bakhyt Assan](https://github.com/Assan-Bakhyt) | roles and 403, login attempt limit, gamification, server settings, dynamic QR pass, camera scanner, turnstile tablet, architecture diagram |
| 24B031910 | [Ruslan Myrzabayev](https://github.com/Rusikkooo) | membership + payment transaction, one visit per day, staff accounts, attendance by scan, class and trainer management, ER diagram |
| 24B031660 | [Askhat Aushet](https://github.com/AushetAskhat) | requirements FR-01 to FR-35, use-case diagram, KZ and ZH languages, AI research table and prompts, Training tab and exercise library |
| 24B030323 | [Nizhat Yussupzhanov](https://github.com/Nizhatt) | tests and test reports, statistics and dashboard, live class ring, class ratings, trainer statistics, month report |

Details by file: **[WHO_DID_WHAT.md](WHO_DID_WHAT.md)**

> **Our GitHub history.** In the first weeks most members had problems with GitHub (Git not set up, no access to the repository yet), so they sent their parts as zip archives in our Telegram chat and Radmir uploaded everything. That is why all week 12 commits (16.11) are from `asimzhanovvv`. From week 13 every member commits his own part from his own account.

## 📚 Project documents

| Document | Link |
|---|---|
| Aim, objectives, competitors, SWOT | [project_overview.md](docs/project_overview.md) |
| Requirements FR-01 to FR-35 | [askhat_requirements.md](docs/askhat_requirements.md) |
| Use-case · ER · architecture diagrams | [use case](docs/use_case_diagram.svg) · [ER](docs/er_diagram.svg) · [architecture](docs/architecture.svg) |
| Weekly team reports | [week 12](docs/WEEK12_TEAM_REPORT.md) · [week 13](docs/WEEK13_TEAM_REPORT.md) · [week 14](docs/WEEK14_TEAM_REPORT.md) |
| Test reports | [week 12](docs/nizhat_week12_test_report.md) · [week 13](docs/nizhat_week13_test_report.md) · [week 14](docs/nizhat_week14_test_report.md) |
| AI research table (45 exercises) | [AI_Research_Exercises.xlsx](docs/ai_research/AI_Research_Exercises.xlsx) |
| How we used AI tools | [AI_USAGE.md](AI_USAGE.md) |

<details>
<summary><b>Demo components checklist</b></summary>

| Component | Status |
|---|---|
| 5+ functions: login with lock, membership purchase, dynamic QR entry, group classes with waiting list and ratings, personal training with AI, class management, statistics and reports | ✅ Works |
| Multi-language: EN / RU / KZ / 中文 | ✅ Works |
| Search: classes, trainers, plans in any language; exercise library search and filters | ✅ Works |
| Admin panel: CRUD for every table, staff accounts, roles (403) | ✅ Works |
</details>

## 🙏 Credits

Exercise photos: [free-exercise-db](https://github.com/yuhonas/free-exercise-db) (public domain) · QR reader: [jsQR](https://github.com/cozmo/jsQR) (Apache 2.0) · QR on the phone: [qrcode-generator](https://github.com/kazuhikoarase/qrcode-generator) (MIT) · QR on the server: [segno](https://github.com/heuer/segno)

Payments are a demo, no real money is charged. The AI trainer gives no medical advice.

<div align="center">
<br>
<img src="booking/static/booking/icons/mark.svg" width="44" alt="QUAT">
<br>
<sub><b>QUAT gym</b> · Team 10 · Business Information Systems · KBTU · 2026</sub>
</div>
