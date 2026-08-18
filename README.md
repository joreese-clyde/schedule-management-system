Here is a clean, professional, and well-structured `README.md` based directly on your provided details. I translated the notes into clean English and organized the build options so it's easy for anyone to follow.

```markdown
# Schedule Management System

A Python-based GUI application designed for managing and organizing schedules efficiently.

---

## Features

* **Schedule & Task Organization:** Keep track of daily events and routines.
* **Cross-Platform Setup:** Ready-to-use installation steps for both Windows and Linux.
* **Standalone Executable:** Build instructions included to convert the application into a standalone `.exe` for Windows.

---

## Quick Development Test

If you want to quickly test or experiment with the code during development:
Check the `Source-Code` folder and run the scripts directly inside your IDE (e.g., press `F5` in VS Code). Executing `run.py` is not required for quick testing.

---

## Installation & Setup

### 1. Clone the Repository

```bash
git clone [https://github.com/DanielCSjs/Schedule-Management-System.git](https://github.com/DanielCSjs/Schedule-Management-System.git)
cd Schedule-Management-System

```

### 2. Create a Virtual Environment

* **Windows:**
```cmd
py -m venv vir-e

```


* **Linux:**
```bash
python3 -m venv vir-e

```



### 3. Activate the Virtual Environment

* **Windows:**
```cmd
.\vir-e\Scripts\activate

```


* **Linux / macOS:**
```bash
source vir-e/bin/activate

```



### 4. Install Dependencies

* **Windows:**
```cmd
pip install -r requirements.txt

```


* **Linux:**
```bash
pip3 install -r requirements.txt

```



### 5. Run the Application

* **Windows:**
```cmd
py run.py

```


* **Linux:**
```bash
python3 run.py

```



---

## Building a Windows Executable (.exe)

You can build a standalone executable that runs without requiring Python to be installed.

### 1. Install PyInstaller

```cmd
pip install pyinstaller

```

### 2. Build Options

* **Basic Build:**
```cmd
pyinstaller --onefile --windowed main.py

```


* `--onefile`: Packages everything into a single `.exe` file.
* `--windowed`: Hides the console window for a clean GUI appearance.


* **Build with Icon (Optional):**
```cmd
pyinstaller --onefile --windowed --icon=myicon.ico main.py

```


* **Build with Assets & Modules (Recommended for full assets support):**
If your application uses custom assets, utility folders, or authentication modules, bundle them using `--add-data`:
```cmd
pyinstaller --noconsole --onefile --add-data "authActivity;authActivity" --add-data "assets;assets" --add-data "utils;utils" main.py

```



### 3. Locate the Executable

Once PyInstaller finishes processing, your output binary will be located in the `dist/` directory:

```text
dist/
 └─ main.exe

```

> **Note:** Always test the generated `.exe` on a computer without Python installed to make sure all bundle paths and assets resolve correctly.

---

Happy Coding!

```

```