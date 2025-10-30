Monexa 2.0 — Frontend (Vite + React)

Monexa 2.0 is the UI for your AI-powered expense & policy assistant. This README completes the setup, build, deploy, testing, and troubleshooting instructions for the frontend (Vite + React) and matches the backend API routes you already have running.

Prerequisites

Node.js v18+ and npm (or yarn)

Backend running at http://localhost:8000 for local development (or set VITE_API_BASE to your backend URL)

Optional: basic familiarity with Nginx for production deployment

Quick Start — Windows (development)

Open terminal in monexa-2.0/frontend

Install dependencies:

npm install


Start dev server:

npm run dev


Open: http://localhost:5173
Vite will proxy /api/* requests to http://localhost:8000 (see vite.config.js).

Quick Start — AlmaLinux / Production build

SSH into the server and go to project frontend folder.

Install Node.js (18+) and npm install.

Create production build:

npm run build


The build output will be in dist/. Serve dist/ via Nginx, Caddy, or any static host. Make sure to proxy /api/ to your backend.

Example Nginx snippet:

server {
  listen 80;
  server_name monexa.example.com;
  root /var/www/monexa/frontend/dist;
  index index.html;

  location / {
    try_files $uri $uri/ /index.html;
  }

  location /api/ {
    proxy_pass http://127.0.0.1:8000/;
    proxy_set_header Host $host;
    proxy_set_header X-Real-IP $remote_addr;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
  }
}

Directory structure
frontend/
├── index.html
├── package.json
├── vite.config.js
├── src/
│   ├── main.jsx
│   ├── App.jsx
│   ├── api.js
│   ├── styles.css
│   └── components/
│       ├── Sidebar.jsx
│       ├── Dashboard.jsx
│       ├── UploadCSV.jsx
│       ├── AIQuery.jsx
│       ├── Policies.jsx
│       └── Graphs.jsx
└── README_frontend.md

Environment variables

You can configure the API base for production builds:

Create .env or .env.local in the frontend/ folder:

VITE_API_BASE=https://api.monexa.example.com


api.js will use this VITE_API_BASE if present; otherwise it uses the dev proxy.

Features

Responsive sidebar UI (your provided design) with Inter + Roboto fonts and Font Awesome icons.

Upload CSV UI wired to /api/upload_csv.

AI Query UI wired to /api/ai_query.

Policy recommendations wired to /api/policy_insight (AI-aware recommendations).

Dashboard with /api/summary and /api/snapshot.

Graphs (Recharts) consuming /api/chart.

Lightweight, no heavy UI framework beyond React.

How the frontend talks to backend

Dev: Vite proxies /api/* to http://localhost:8000 (see vite.config.js).

Prod: VITE_API_BASE points to the backend hostname; the frontend will call ${VITE_API_BASE}/api/....

Important API endpoints used:

POST /api/upload_csv

POST /api/ai_query

GET /api/summary

GET /api/snapshot

GET /api/policy_insight

GET /api/chart

GET /api/expenses (for detailed rows)

Developer testing checklist (for demo / judges)

Start backend:
uvicorn app.main:app --reload --port 8000

Start frontend:
npm run dev

Upload CSV: Upload CSV → confirm rows_uploaded & total_amount.

Dashboard: Confirm Total Expense, Avg Daily, Top Category show values.

AI Query: Ask “How much did I spend on coffee this month?” → see computed result.

Policies: Check recommended programs and apply_links.

Graphs: Verify chart renders months/income/expenses.

Record these steps for your Devpost demo video (Start backend → open Swagger/docs → show Upload → show UI).

Troubleshooting & Common Fixes
CORS or network issues

Local dev: Vite dev server proxies /api — you typically won't need CORS changes.

If backend is remote, set VITE_API_BASE to remote URL and ensure backend allows origins.

API returns empty or 500

Make sure backend is running and expenses_store.json or required mock JSON files exist.

For 500 tracebacks, check backend logs and paste the stack trace to debug.

Chart shows “No chart data available”

Ensure GET /api/chart returns { months:[], expenses:[], income:[] } or similar. Use backend mock files to populate.

Font Awesome icons not showing

Make sure your HTML includes the Font Awesome CDN line. If blocked, fallback to simple text labels.

Accessibility & UX notes

Keyboard accessible sidebar (click + toggling).

Mobile-first layout — sidebar becomes horizontal nav on small screens.

High-contrast colors for KPIs and charts.

All interactive elements use clear labels for screen readers (you can add aria-label attributes in components if needed).

Production tips

Use a small CDN for static assets (fonts, icons) to speed up load.

Enable gzip or brotli compression in Nginx for dist/.

Serve the dist/index.html with try_files so client-side routing works (try_files $uri $uri/ /index.html;).

Use HTTPS + HTTP/2 in front of Nginx for better perf/security.

Add simple auth (basic token) to API calls in production if required.

Dev Helpers — useful commands
# Install dependencies
npm install

# Run dev server (with /api proxy)
npm run dev

# Build production
npm run build

# Preview production build locally
npm run preview

Contributing & Project Notes

Keep frontend and backend repos separate but linked in your Devpost submission.

In your submission README mention which endpoints are mocked and which are live (transparency for judges).

Include a short “How we tested” section in your Devpost video description (steps + sample CSV used).

License

MIT — Free to use for hackathons and demos. Include attribution for libraries (React, Recharts, Font Awesome) as required by their licenses.

Contacts / Credits

Suresh Kumar Thulasi Ram — Full stack / project lead
LinkedIn: https://www.linkedin.com/in/sureshkumarthulasiram3007