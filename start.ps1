$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
function Check { if ($LASTEXITCODE -ne 0) { throw 'Falló un comando de instalación o compilación.' } }
python -m venv .venv
Check
& .\.venv\Scripts\python.exe -m pip install -r requirements.txt
Check
Push-Location frontend
try { npm install; Check; npm run build; Check } finally { Pop-Location }
& .\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
