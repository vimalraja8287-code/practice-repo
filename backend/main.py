"""
AquaGuard AI — Water Leak Detection Backend
FastAPI + Python, runs on http://localhost:5000
"""

import random
from datetime import datetime, date
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="AquaGuard AI", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── In-memory state ──────────────────────────────────────────────
state = {
    "simulate_leak_next": False,
    "total_water_used": 0.0,
    "total_leaks_detected": 0,
    "total_water_wasted": 0.0,
}

LEAK_LOCATIONS = [
    "Block A — Pipeline 3",
    "Block B — Main Supply Line",
    "Block C — Junction Valve 7",
]

# ── Models ───────────────────────────────────────────────────────
class Reading(BaseModel):
    flowRate: float
    status: str          # "Normal" | "Leak Detected"
    timestamp: str
    leakLocation: str | None = None

class Report(BaseModel):
    totalWaterUsed: float
    totalLeaksDetected: int
    estimatedWaterWasted: float
    reportDate: str

class Msg(BaseModel):
    message: str

# ── Routes ───────────────────────────────────────────────────────
@app.get("/api/water", response_model=Reading)
def get_reading():
    if state["simulate_leak_next"]:
        flow = round(random.uniform(30, 40), 2)
        state["simulate_leak_next"] = False
    else:
        is_natural_leak = random.random() < 0.15
        flow = (
            round(random.uniform(25, 40), 2)
            if is_natural_leak
            else round(random.uniform(3, 10), 2)
        )

    leak = flow > 20
    tick = 2.0 / 60.0                          # 2-second poll → minutes
    state["total_water_used"] += flow * tick
    if leak:
        state["total_leaks_detected"] += 1
        state["total_water_wasted"] += (flow - 6.5) * tick

    return Reading(
        flowRate=flow,
        status="Leak Detected" if leak else "Normal",
        timestamp=datetime.utcnow().isoformat() + "Z",
        leakLocation=random.choice(LEAK_LOCATIONS) if leak else None,
    )

@app.post("/api/water/simulate-leak", response_model=Msg)
def simulate_leak():
    state["simulate_leak_next"] = True
    return Msg(message="Leak simulation queued.")

@app.get("/api/water/report", response_model=Report)
def get_report():
    return Report(
        totalWaterUsed=round(state["total_water_used"], 2),
        totalLeaksDetected=state["total_leaks_detected"],
        estimatedWaterWasted=round(state["total_water_wasted"], 2),
        reportDate=date.today().isoformat(),
    )

@app.post("/api/water/reset", response_model=Msg)
def reset():
    state.update(simulate_leak_next=False, total_water_used=0.0,
                 total_leaks_detected=0, total_water_wasted=0.0)
    return Msg(message="Reset successful.")

@app.get("/")
def root():
    return {"status": "AquaGuard API running", "docs": "/docs"}
