# Monexa 2.0 - Backend README
-----------------------------

An AI-powered financial insights backend built with **FastAPI**, providing APIs for expense tracking, AI-based insights, and policy recommendations.  
This backend is designed for the **HackNomics 2025** submission as part of the Monexa 2.0 project.

---

## ⚙️ Folder Structure

backend/
├── app/
│ ├── main.py # FastAPI entry point
│ ├── config.py # Environment and settings
│ ├── routes/ # All API routes
│ ├── services/ # Logic services (policy, loan, csv parser)
│ ├── schemas/ # Pydantic request/response models
│ ├── mock_data/
│ │ ├── json/ # Static mock data (API responses)
│ │ └── sample_expenses.csv
│ └── init.py
├── requirements.txt
├── .env.example
└── README_backend.md

yaml
Copy code

---

## 🚀 How to Run (Development)

### 1️⃣ Create a virtual environment

#### On **Windows**:
```powershell
cd monexa-2.0\backend
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
On AlmaLinux / Linux / macOS:

cd monexa-2.0/backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

2️⃣ Start the server
uvicorn app.main:app --reload --port 8000
3️⃣ Open the interactive API docs
Visit:

Swagger UI: http://localhost:8000/docs

ReDoc (read-only view): http://localhost:8000/redoc

All endpoints are fully testable via Swagger — no frontend required.

💾 Mock Data Setup
Place JSON mock files under:

app/mock_data/json/
Example:
app/mock_data/json/summary.json, ai_query.json, us_policies.json

Place sample CSV file under:


app/mock_data/sample_expenses.csv
You can modify mock data or upload your own expense CSV during testing.

🔗 API Endpoints
Method	Endpoint	Description
GET	/api/health	Returns system health info
POST	/api/upload_csv	Upload CSV file of expenses
POST	/api/expense	Add a single expense entry
POST	/api/ai_query	Ask natural language finance questions (mock AI)
GET	/api/summary	Retrieve monthly summary
GET	/api/loan_score	Get mock loan-readiness score
GET	/api/cashflow	Cashflow forecast data
GET	/api/benchmark	Industry benchmark data
GET	/api/chart	Returns mock chart data
GET	/api/snapshot	Quick summary of KPIs
GET	/api/us_policies	List U.S. government SME programs
POST	/api/policy_insight	AI-based personalized policy recommendations
GET	/api/tts	Generate (mock) text-to-speech result

🧠 AI Query Behavior
The /api/ai_query endpoint currently runs in mock mode for hackathon demo.

If query contains “gas” and “milk” → returns realistic sample response.

Otherwise → returns a demo stub message.

Works offline, no API key needed.

To enable real AI mode later (Gemini / GPT), update this endpoint in:



app/routes/ai_query.py
and add your API key in .env.

🧩 Mock vs Real Mode
Mode	Description	Requires API Key
Mock Mode (default)	Reads static JSONs, simulates AI & finance results	❌ No
Real Mode (optional)	Connects to Gemini / OpenAI / GPT APIs for live responses	✅ Yes

You can toggle via .env:

USE_REAL_AI=false

🧰 Example cURL Tests

# Health
curl http://localhost:8000/api/health

# Upload CSV
curl -X POST -F "file=@app/mock_data/sample_expenses.csv" http://localhost:8000/api/upload_csv

# AI Query
curl -X POST -H "Content-Type: application/json" \
     -d "{\"query\":\"How much did I spend on Gas and Milk this month?\"}" \
     http://localhost:8000/api/ai_query

# Policy Insight
curl -X POST -H "Content-Type: application/json" \
     -d "{\"user\":\"radha_tea_stall\",\"loan_readiness_score\":58,\"sector\":\"Retail\"}" \
     http://localhost:8000/api/policy_insight

🔧 Deployment Guide (AlmaLinux)
Install dependencies:

sudo dnf install -y python3 python3-venv python3-devel gcc
Create a system user and clone repo:

cd /opt
git clone <your-repo-url> monexa-2.0
cd monexa-2.0/backend
Setup environment:


python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
Run with Uvicorn:


uvicorn app.main:app --host 0.0.0.0 --port 8000
(Optional) Create a systemd service:

/etc/systemd/system/monexa.service

ini
[Unit]
Description=Monexa 2.0 FastAPI
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/opt/monexa-2.0/backend
Environment="PATH=/opt/monexa-2.0/backend/venv/bin"
ExecStart=/opt/monexa-2.0/backend/venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000
Restart=always

[Install]
WantedBy=multi-user.target
Enable it:

sudo systemctl daemon-reload
sudo systemctl enable monexa
sudo systemctl start monexa
Access at: http://<server-ip>:8000/docs

🧩 Testing Without Frontend
FastAPI’s interactive Swagger UI (/docs) allows testing every endpoint directly.
You can upload CSVs, send queries, and view real JSON outputs — no frontend required.

🪪 Environment Variables
Example .env.example:

ini

APP_NAME=Monexa 2.0 - Demo
DEBUG=true
OPENAI_API_KEY=your_api_key_here
USE_REAL_AI=false
TTS_ENGINE=pyttsx3

🚨 Troubleshooting
Issue	Solution
ModuleNotFoundError: app.config	Run from backend root: uvicorn app.main:app
OSError: [Errno 98] Address already in use	Change port: uvicorn app.main:app --port 8010
No response on browser	Ensure venv is active and mock data files exist
404 error for /api/us_policies	Verify file exists: app/mock_data/json/us_policies.json

🏆 Hackathon Tips
Run your demo locally and record /docs live interaction as proof of functionality.

Mention “mock-based prototype” clearly in your Devpost writeup.

Use /api/policy_insight + /api/upload_csv + /api/ai_query in demo to show complete flow.

No API keys required for judges.

Author: Suresh Kumar Thulasi Ram
Project: Monexa 2.0 — AI Finance & Policy Assistant
Hackathon: HackNomics 2025
License: MIT