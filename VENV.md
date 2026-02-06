# Python venv setup

This project uses a local virtual environment to avoid conflicts with system Python.

## Create the venv

```powershell
python -m venv .venv
```

## Activate (PowerShell)

```powershell
.\.venv\Scripts\Activate.ps1
```

## Install deps

```powershell
pip install -r requirements.txt
```

## Run

```powershell
flask run --host 0.0.0.0
```