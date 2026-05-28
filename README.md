<img width="1919" height="917" alt="Screenshot 2026-05-28 155021" src="https://github.com/user-attachments/assets/f1137073-df4b-4186-85f3-2e94bcada171" />


<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=32&pause=1000&color=6C63FF&center=true&vCenter=true&width=600&lines=🎓+Student+Result+Analyzer;NumPy-Powered+Analytics;CLI+%2B+Web+Frontend" alt="Typing SVG" />

<br/>

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-Array%20Powered-013243?style=for-the-badge&logo=numpy&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-Frontend-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-Styled-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-22c55e?style=for-the-badge)

<br/>

> **A dual-interface student result analytics tool** — interactive CLI powered by NumPy arrays and a sleek dark-themed web frontend. Analyze marks, find toppers, track pass/fail rates, and add students on the fly.

<br/>

[🚀 Features](#-features) • [📁 Project Structure](#-project-structure) • [⚙️ Installation](#️-installation) • [▶️ Usage](#️-usage) • [🌐 Web Frontend](#-web-frontend) • [📊 Sample Data](#-sample-data) • [🛠️ Tech Stack](#️-tech-stack)

</div>

---

## ✨ Features

<table>
<tr>
<td width="50%">

### 🖥️ CLI Application
- ✅ Interactive menu-driven terminal interface
- ✅ View all student results in a formatted table
- ✅ Per-student average marks (NumPy axis-wise mean)
- ✅ Highest marks per subject & overall
- ✅ Topper detection via `np.argmax`
- ✅ Pass / Fail % with 40-mark threshold
- ✅ Add new students with live validation
- ✅ Pretty tables via `tabulate` (with plain fallback)

</td>
<td width="50%">

### 🌐 Web Frontend
- ✅ Dark-themed, fully responsive single-page app
- ✅ Overview dashboard with 6 stat cards
- ✅ Color-coded marks table (🟢 pass / 🔴 fail)
- ✅ Animated progress bars for averages
- ✅ Horizontal bar chart for highest marks
- ✅ 🥇🥈🥉 Ranked leaderboard
- ✅ SVG donut chart for pass/fail split
- ✅ Add student form with real-time validation

</td>
</tr>
</table>

---

## 📁 Project Structure

```
Student-Result-Analyzer/
│
├── 📄 index.html              ← Web frontend (open in any browser)
│
└── 📦 student_analyzer/
    ├── 🐍 main.py             ← Entry point & interactive menu loop
    ├── 🐍 data.py             ← Sample data & NumPy array initialization
    ├── 🐍 analyzer.py         ← All calculation functions (NumPy)
    └── 🐍 display.py          ← All print/formatting functions
```

---

## ⚙️ Installation

### Prerequisites
- Python 3.x
- pip

### 1 — Clone the repository

```bash
git clone https://github.com/ADARSH685-BOT/Student-Result-Analyzer.git
cd Student-Result-Analyzer
```

### 2 — Install dependencies

```bash
pip install numpy tabulate
```

> `tabulate` is optional — the CLI falls back to plain text formatting if it's not installed.

---

## ▶️ Usage

### Run the CLI

```bash
cd student_analyzer
python main.py
```

You'll see the interactive menu:

```
────────────────────────────────────────
     === Student Result Analyzer ===
────────────────────────────────────────
  1. View All Results
  2. Show Averages
  3. Show Highest Marks (per subject)
  4. Show Topper
  5. Show Pass/Fail Percentage
  6. Add New Student
  7. Exit
────────────────────────────────────────
  Enter your choice (1-7):
```

### Sample CLI Output

```
╭───────────┬────────┬───────────┬───────────┬───────────┬────────────╮
│ Student   │   Math │   Science │   English │   History │   Computer │
├───────────┼────────┼───────────┼───────────┼───────────┼────────────┤
│ Alice     │     88 │        92 │        75 │        65 │         95 │
│ Bob       │     55 │        48 │        62 │        70 │         58 │
│ Charlie   │     72 │        68 │        80 │        77 │         85 │
│ Diana     │     35 │        42 │        38 │        55 │         60 │
│ Evan      │     90 │        85 │        78 │        82 │         91 │
╰───────────┴────────┴───────────┴───────────┴───────────┴────────────╯

🏆  Topper : Evan
    Average : 85.20 marks
```

---

## 🌐 Web Frontend

No server required — just open the file directly in your browser:

```
Double-click  →  index.html
```

Or from the terminal:

```bash
# Windows
start index.html

# macOS
open index.html

# Linux
xdg-open index.html
```

### Frontend Views

| View | Description |
|------|-------------|
| 📊 **Overview** | Stat cards — total students, pass/fail rate, class average, highest mark + topper highlight |
| 📋 **All Results** | Full marks table with color-coded pass/fail cells |
| 📈 **Averages** | Animated progress bars per student with crown on topper |
| 🏅 **Highest Marks** | Horizontal bar chart per subject + detail table |
| 🏆 **Topper** | Trophy card + full ranked leaderboard with medals |
| ✅ **Pass / Fail** | SVG donut chart + per-student breakdown |
| ➕ **Add Student** | Form with name uniqueness check & 0–100 mark validation |

---

## 📊 Sample Data

Preloaded on startup — no setup needed.

| Student | Math | Science | English | History | Computer | **Average** |
|---------|------|---------|---------|---------|----------|-------------|
| Alice   | 88   | 92      | 75      | 65      | 95       | **83.00**   |
| Bob     | 55   | 48      | 62      | 70      | 58       | **58.60**   |
| Charlie | 72   | 68      | 80      | 77      | 85       | **76.40**   |
| Diana   | 35   | 42      | 38      | 55      | 60       | **46.00**   |
| Evan    | 90   | 85      | 78      | 82      | 91       | **85.20** 🏆 |

> Pass threshold: **40 marks per subject**
> Result: **4 passed (80%)** · **1 failed (20%)**

---

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Language** | Python 3.x | Core application logic |
| **Arrays & Math** | NumPy | All statistical calculations |
| **CLI Tables** | tabulate | Pretty terminal output |
| **Frontend** | HTML5 + CSS3 + Vanilla JS | Interactive web interface |
| **Charts** | Inline SVG | Donut chart, bar charts |

---

## 🧮 How NumPy Powers the Analytics

```python
# Average per student — axis-wise mean
averages = np.mean(marks, axis=1)

# Highest mark per subject
highest  = np.max(marks, axis=0)

# Topper — student with max average
topper   = names[np.argmax(averages)]

# Pass/Fail — threshold check across all subjects
passed   = np.all(marks >= 40, axis=1)
pass_pct = np.sum(passed) / len(names) * 100

# Add new student — vertical stack
marks    = np.vstack([marks, new_row])
```

---

## 📂 Module Breakdown

<details>
<summary><b>data.py</b> — Sample data & initialization</summary>

- Defines `SUBJECTS`, `STUDENT_NAMES`, and the 5×5 `SAMPLE_MARKS` NumPy array
- `get_initial_data()` returns a fresh copy so the original is never mutated

</details>

<details>
<summary><b>analyzer.py</b> — Calculation engine</summary>

| Function | Description |
|----------|-------------|
| `get_averages(marks)` | Per-student mean via `np.mean(axis=1)` |
| `get_highest_per_subject(marks)` | Column-wise max via `np.max(axis=0)` |
| `get_highest_overall(marks)` | Global max via `np.max` |
| `get_topper(names, marks)` | `np.argmax` on averages |
| `get_pass_fail_percentage(marks)` | `np.all` threshold check |
| `add_student(names, marks, ...)` | `np.vstack` append |

</details>

<details>
<summary><b>display.py</b> — Formatting & output</summary>

- Uses `tabulate` with `rounded_outline` style when available
- Falls back to manual fixed-width column formatting
- Separate `show_*` function for every feature

</details>

<details>
<summary><b>main.py</b> — Menu loop & input handling</summary>

- Validated menu choice input (range check)
- Duplicate name detection for new students
- Per-subject mark validation (0–100)
- State passed explicitly — no globals

</details>

---

## 🤝 Contributing

Contributions are welcome! Feel free to:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

<div align="center">

Made with ❤️ by [ADARSH685-BOT](https://github.com/ADARSH685-BOT)

⭐ **Star this repo if you found it useful!** ⭐

</div>
