CrimeSphere AI - Ashwin crime

Project folder:
C:\Users\Ashwin\Desktop\Ashwin crime

Easiest run command:
Double-click run-crimesphere.bat

PowerShell command:
cd "C:\Users\Ashwin\Desktop\Ashwin crime"
.\run-crimesphere.ps1

If PowerShell blocks scripts:
powershell -ExecutionPolicy Bypass -File "C:\Users\Ashwin\Desktop\Ashwin crime\run-crimesphere.ps1"

Manual commands:
1. Backend
   cd "C:\Users\Ashwin\Desktop\Ashwin crime\backend"
   .\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8010

2. Frontend
   cd "C:\Users\Ashwin\Desktop\Ashwin crime"
   $env:VITE_CRIMESPHERE_API_URL="http://127.0.0.1:8010"
   npm.cmd run dev -- --host 127.0.0.1 --port 5176

Open in browser:
http://127.0.0.1:5176/dashboard

Important pages:
Dashboard: http://127.0.0.1:5176/dashboard
Analytics map: http://127.0.0.1:5176/analytics
Chatbot: http://127.0.0.1:5176/chat
Financial AI fraud analysis: http://127.0.0.1:5176/financial

If dependencies are missing, run-crimesphere.bat will try to install them automatically.
