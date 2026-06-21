# 💧 AquaGuard AI — Water Leak Detection System

Pure HTML/CSS/JS frontend + Python FastAPI backend. No frameworks, no build tools.

---

## 🏗️ Stack

| Layer    | Tech                        |
|----------|-----------------------------|
| Frontend | HTML + CSS + Vanilla JS     |
| Chart    | Chart.js 4 (CDN)            |
| Backend  | Python 3.10+ + FastAPI      |
| Server   | Uvicorn                     |

---

## 📁 Structure

```
aquaguard/
├── backend/
│   ├── main.py             ← FastAPI app
│   ├── requirements.txt
│   └── start.bat           ← Windows quick-start
└── frontend/
    └── index.html          ← Entire frontend (single file)
```

---

## 🚀 Run in 3 steps

### Step 1 — Install Python deps

```bash
cd backend
pip install -r requirements.txt
```

### Step 2 — Start backend

```bash
uvicorn main:app --host 0.0.0.0 --port 5000 --reload
```

Or double-click `backend/start.bat` on Windows.

API runs at: **http://localhost:5000**
Swagger docs: **http://localhost:5000/docs**

### Step 3 — Open frontend

Just open `frontend/index.html` in your browser. No server needed.

> **If browser blocks the API call** (CORS on file://), serve it locally:
> ```bash
> cd frontend
> python -m http.server 8080
> # then open http://localhost:8080
> ```

---

## 🌐 API Endpoints

| Method | URL                          | Description              |
|--------|------------------------------|--------------------------|
| GET    | `/api/water`                 | Current reading + status |
| POST   | `/api/water/simulate-leak`   | Force next spike         |
| GET    | `/api/water/report`          | Session stats            |
| POST   | `/api/water/reset`           | Clear session stats      |

---

## 🎮 Demo Flow

1. Open `index.html` → live chart starts updating every 2 seconds
2. Click **🚨 SIMULATE LEAK** → next reading spikes to 30–40 L/min
3. Status turns **red** and pulses
4. SMS Alert modal auto-appears and auto-dismisses after 5s
5. Leak location shown (Block A / B / C)
6. Session report updates in real time
7. Click **↺ RESET** to clear everything

---

## 🛠️ Troubleshooting

| Problem | Fix |
|---------|-----|
| Chart shows "—" | Make sure backend is running on port 5000 |
| CORS error in browser console | Serve index.html via `python -m http.server 8080` |
| `uvicorn` not found | Run `pip install uvicorn` |
| Port 5000 in use | Change `--port 5001` and update `const API` in index.html |
