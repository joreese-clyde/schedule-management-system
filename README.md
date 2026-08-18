# Schedule Management System

A lightweight, Python-based GUI application designed for managing and organizing daily schedules and tasks efficiently.

---

## Features

* **Task & Schedule Management:** Organize daily events, routines, and reminders.
* **Cross-Platform:** Works seamlessly on both Windows and Linux environments.
* **Standalone Executable:** Includes PyInstaller build recipes to compile into a single `.exe` file.

---

## Rapid Development & Testing

> [!TIP]
> **Skip setup for quick testing:** Check the `Source-Code` directory and run your target scripts directly in VS Code (press `F5`). Running `run.py` is not required when experimenting.

---

## Setup & Installation

```bash
git clone https://github.com/joreese-clyde/Schedule-Management-System.git
cd Schedule-Management-System

```

* **Windows:**

```cmd
py -m venv vir-e

```

* **Linux / macOS:**

```bash
python3 -m venv vir-e

```

* **Windows:**

```cmd
.\vir-e\Scripts\activate

```

* **Linux / macOS:**

```bash
source vir-e/bin/activate

```

* **Windows:**

```cmd
pip install -r requirements.txt

```

* **Linux / macOS:**

```bash
pip3 install -r requirements.txt

```

* **Windows:**

```cmd
py run.py

```

* **Linux / macOS:**

```bash
python3 run.py

```

---

## Building Standalone Executable (.exe)

Convert the application into a standalone executable for distribution on systems without Python installed.

### Step 1: Install PyInstaller

```cmd
pip install pyinstaller

```

### Step 2: Choose Build Flag Strategy

| Build Goal | Command |
| --- | --- |
| **Standard GUI App** | `pyinstaller --onefile --windowed main.py` |
| **With Custom Icon** | `pyinstaller --onefile --windowed --icon=myicon.ico main.py` |
| **Full Asset Packaging** | `pyinstaller --noconsole --onefile --add-data "authActivity;authActivity" --add-data "assets;assets" --add-data "utils;utils" main.py` |

### Step 3: Output Binary

Locate your compiled executable inside the `dist/` directory:

```text
dist/
 └─ main.exe

```

> [!NOTE]
> Always verify the compiled `.exe` on a clean system without Python installed to ensure relative paths to assets (`authActivity`, `assets`, `utils`) resolve correctly.

---

Happy Coding!