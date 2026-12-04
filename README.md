# Redis + Python Setup on Windows 11

A step-by-step guide to install Memurai (Redis-compatible server),
create a Python virtual environment, and install project dependencies in
VS Code.

## 1. Install the Redis Server (Memurai)

Memurai provides a Redis-compatible server for Windows.

1.  Open the [Memurai download
    page](https://www.memurai.com/get-memurai).
2.  Download **Memurai Developer Edition**.
3.  Run the installer and complete the installation.
4.  Make sure the Memurai server/service is running.

### Check that the server is running

Open **Command Prompt** or the VS Code terminal and run:

``` powershell
memurai-cli ping
```

Expected response:

``` text
PONG
```

If Windows says that `memurai-cli` is not recognized, either add the
Memurai installation folder to your Windows `Path` and reopen the
terminal, or run the CLI using its full path. For a typical
installation, try:

``` powershell
& "C:\Program Files\Memurai\memurai-cli.exe" ping
```

If the command reports that it cannot connect, check that the Memurai
service is running. You can inspect its status in **Services**
(`services.msc`).

> `PONG` confirms that the Redis-compatible server is responding to the
> CLI.

## 2. Open your Python project in VS Code

1.  Open VS Code.
2.  Select **File → Open Folder**.
3.  Open your project folder, for example:

``` text
C:\Users\Welcome\OneDrive\Desktop\python-redis-project
```

4.  Open the integrated terminal with **Ctrl + \`**.

If the terminal is not already in the project folder, change to it.
Example:

``` powershell
cd C:\Users\Welcome\OneDrive\Desktop\python-redis-project
```

If you are already in the project folder, do not run `cd` again.

## 3. Check Python

Run:

``` powershell
python --version
```

If that command is unavailable but the Python Launcher is installed,
try:

``` powershell
py --version
```

Use the command that works in the following steps. The examples below
use `python`.

## 4. Create a virtual environment

Run this from the project folder:

``` powershell
python -m venv venv
```

This creates a `venv` folder containing an isolated Python environment
for this project.

## 5. Activate the virtual environment

In the VS Code PowerShell terminal, run:

``` powershell
.\venv\Scripts\Activate.ps1
```

After activation, the terminal prompt normally begins with `(venv)`, for
example:

``` text
(venv) PS C:\Users\Welcome\OneDrive\Desktop\python-redis-project>
```

Do not type the `(venv) PS ...>` prompt yourself. It is displayed by the
terminal.

### If PowerShell blocks activation

Run this once in PowerShell:

``` powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

Confirm if prompted, then try the activation command again.
Alternatively, use Command Prompt and activate with:

``` cmd
venv\Scripts\activate.bat
```

## 6. Select the virtual environment in VS Code

1.  Press **Ctrl + Shift + P**.
2.  Search for **Python: Select Interpreter**.
3.  Select the interpreter inside your project:

``` text
.\venv\Scripts\python.exe
```

This helps VS Code run your code using the project's virtual
environment.

## 7. Install dependencies from requirements.txt

First, make sure `requirements.txt` exists in the project root (the same
folder as your project code).

With the virtual environment activated, run:

``` powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

This installs the packages and versions listed in `requirements.txt`
into the active virtual environment.

### If the project does not contain requirements.txt

Check the project's `README.md` or `pyproject.toml` first; the project
may document a different installation method.

If you are managing the dependencies yourself, install the packages you
need, for example:

``` powershell
python -m pip install redis
```

Then create a requirements file:

``` powershell
python -m pip freeze > requirements.txt
```

`pip freeze` records all packages currently installed in the active
environment. Review the generated file before committing it.

## 8. Verify the Python Redis package

Run:

``` powershell
python -m pip show redis
```

If the package is installed, its package details will be displayed.

## 9. Test the connection from Python

Make sure Memurai is running. Create a file named `main.py` in the
project folder:

``` python
import redis

client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True,
)

try:
    print("Redis connected:", client.ping())

    client.set("username", "Dip")
    print("Username:", client.get("username"))

except redis.RedisError as error:
    print("Redis connection error:", error)
```

Run it from the activated environment:

``` powershell
python main.py
```

Expected output when the server is running and listening on the default
port:

``` text
Redis connected: True
Username: Dip
```

## 10. Suggested project structure

``` text
python-redis-project/
│
├── venv/                 # Local virtual environment; do not commit to Git
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

Add these entries to `.gitignore`:

``` gitignore
venv/
__pycache__/
.env
```

## Useful commands

  Task                      Command
  ------------------------- ---------------------------------------------
  Check Python              `python --version`
  Create environment        `python -m venv venv`
  Activate in PowerShell    `.\venv\Scripts\Activate.ps1`
  Deactivate environment    `deactivate`
  Upgrade pip               `python -m pip install --upgrade pip`
  Install one package       `python -m pip install redis`
  Install requirements      `python -m pip install -r requirements.txt`
  Generate requirements     `python -m pip freeze > requirements.txt`
  List installed packages   `python -m pip list`
  Run a Python file         `python main.py`
  Check Memurai             `memurai-cli ping`

## Important notes

-   Run virtual-environment commands from the project folder.
-   Activate the virtual environment before installing packages or
    running the project.
-   `requirements.txt` must already exist before you can install from
    it.
-   Do not copy or upload the `venv` folder to GitHub. Share
    `requirements.txt` instead.
-   The `memurai-cli ping` check tests the server; it does not install
    the Python `redis` package. These are two separate setup steps.



# Complete Git Clone Workflow (Python)

### 1. Clone Repository
```bash
git clone https://github.com/diproylive/Redis-python.git
```

### 2. Enter Project Directory
```bash
cd project-name
```

### 3. Create Virtual Environment
```bash
py -3.14 -m venv venv
```

### 4. Activate Virtual Environment
```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies
```bash
pip install -r requirements.txt
```

### 6. Run Project
```bash
python main.py
```










