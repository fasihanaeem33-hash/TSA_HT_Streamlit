# Project Environment Setup

This project uses a Python virtual environment to manage dependencies.

## Creating the virtual environment

If you don't already have a virtual environment, run:

PowerShell (use the provided script):
```
cd "c:\Users\admin\Desktop\Time_Series_Analyssi and Hypothesis testing"
.\create_venv.ps1
```

Or run directly:
```
py -3 -m venv .venv
```

## Activating the virtual environment

PowerShell (recommended):
```
cd "c:\Users\admin\Desktop\Time_Series_Analyssi and Hypothesis testing"
.\.venv\Scripts\Activate.ps1
```

Command Prompt:
```
.\.venv\Scripts\activate.bat
```

Git Bash/Cygwin (POSIX):
```
source .venv/bin/activate
```

## Upgrading pip

After activation, run:

```
python -m pip install --upgrade pip setuptools wheel
```

## Installing requirements

Create/Update `requirements.txt` with the packages needed, then run:

```
pip install -r requirements.txt
```

## Notes

- There's a small helper script `create_venv.ps1` that contains the "py -3 -m venv venv" command to create a `venv` (not `.venv`) if you prefer that name.
- `venv` file was previously in the repository and is now converted to `create_venv.ps1` to avoid name conflict with the directory.
