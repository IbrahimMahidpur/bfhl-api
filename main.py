# pip install fastapi uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
import statistics

app = FastAPI()

# CORS — required so evaluator's browser/server can call your API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Fill these in with YOUR details ──────────────────────────
USER_ID     = "zahara_rangwala_DDMMYYYY"  # name_ddmmyyyy format
EMAIL       = "your@college.edu"
ROLL_NUMBER = "YOUR_ROLL_NUMBER"
# ─────────────────────────────────────────────────────────────

# Request model
class DataInput(BaseModel):
    data: List[str]

# ── POST /bfhl — main processing endpoint ──────────────────
@app.post("/bfhl")
async def process_data(body: DataInput):
    numbers   = [x for x in body.data if x.isdigit()]
    alphabets = [x for x in body.data if x.isalpha()]

    lowercase = [x for x in alphabets if x.islower()]
    highest_lowercase = [max(lowercase)] if lowercase else []

    return {
        "is_success": True,
        "user_id": USER_ID,
        "email": EMAIL,
        "roll_number": ROLL_NUMBER,
        "numbers": numbers,
        "alphabets": alphabets,
        "highest_lowercase_alphabet": highest_lowercase,
    }

# ── GET /bfhl — metadata/health endpoint ───────────────────
@app.get("/bfhl")
async def get_operation_code():
    return {"operation_code": 1}

# ── BONUS: Statistics endpoint (DS variant) ─────────────────
@app.post("/bfhl/stats")
async def compute_stats(body: DataInput):
    nums = [float(x) for x in body.data if x.replace('.','').isdigit()]
    if not nums:
        return {"is_success": False, "error": "No numbers found"}

    try:
        mode_val = [statistics.mode(nums)]
    except statistics.StatisticsError:
        mode_val = []  # multimodal — return empty or all modes

    return {
        "is_success": True,
        "count": len(nums),
        "min": min(nums),
        "max": max(nums),
        "mean": round(statistics.mean(nums), 2),
        "median": statistics.median(nums),
        "mode": mode_val,
        "std_dev": round(statistics.stdev(nums), 2) if len(nums)>1 else 0,
    }

# Run locally: uvicorn main:app --reload
# Docs at: http://127.0.0.1:8000/docs