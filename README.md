# Python Development Portfolio 🐍

Welcome to my central repository for Python projects. This collection serves as a documentation of my journey in software engineering, featuring implementations ranging from **system automation scripts** and **utility tools** to **interactive applications** and **algorithmic experiments**.

## 📂 Project Categories

### 1. ⚙️ Automation & System Utilities
*Scripts designed to streamline workflows, manage file systems, and automate repetitive OS tasks.*

* **[Automated File System Organizer](./sort_files.py)**
    * **Description:** A system utility script that automates the organization of messy directories (like Downloads). It scans files, identifies extensions, and moves them into categorized folders (e.g., `_Images`, `_Docs`, `_Code`) to maintain a clean workspace.
    * **Tech Stack:** `os`, `shutil`, `pathlib`, Windows Batch Scripting.
    * **Key Features:** Scalable dictionary-based rulesets, error handling for file conflicts, and a `.bat` file for one-click execution on Windows.

### 2. 🎮 Interactive Applications & Simulations
*Logic-based applications that demonstrate control flow, state management, and user interaction.*

* **[Terminal Slot Machine](./slot-machine.py)**
    * **Description:** A command-line simulation of a slot machine game. It manages user sessions (balance/betting logic), implements probability via random number generation, and handles input validation.
    * **Tech Stack:** `random`, Python Standard Library.
    * **Key Concepts:** Game loops, state management, and conditional logic.
---

## 🛠️ Technology Stack
* **Languages:** Python 3.x, Windows Batch (Scripting)
* **Core Libraries:** `os`, `shutil`, `random`, `time`
* **Tools:** Git, VS Code

---

## 🚀 How to Run

### Running the Automation Script
To sort a directory (default is your Downloads folder), run:
```bash
python sort_files.py
