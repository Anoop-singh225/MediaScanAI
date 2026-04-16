from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from app.services.ai_service import ai_service
from app.db.database import add_log, get_recent_logs
from typing import Optional

router = APIRouter()

@router.post("/diagnose")
async def diagnose_image(
    image: UploadFile = File(...), 
    language: Optional[str] = Form("Hinglish"), 
    age: Optional[str] = Form("Adult"),
    scanType: Optional[str] = Form("Skin/Body Scan"),
    symptoms: Optional[str] = Form(""),
    condition: Optional[str] = Form("None")
):
    if not image.content_type.startswith('image/'):
        raise HTTPException(status_code=400, detail="File provided is not an image.")

    try:
        content = await image.read()
        report = await ai_service.analyze_medical_image(content, language, age, scanType, symptoms, condition)
        return {"report": report}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/health/log")
def create_health_log(
    date: str = Form(...),
    mood: str = Form(...),
    sleep_hours: int = Form(...),
    water_glasses: int = Form(...),
    pain_level: int = Form(...)
):
    try:
        add_log(date, mood, sleep_hours, water_glasses, pain_level)
        return {"status": "success"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/health/logs")
def fetch_health_logs():
    return {"logs": get_recent_logs()}

@router.get("/health/insights")
async def fetch_health_insights():
    try:
        logs = get_recent_logs()
        insight = await ai_service.generate_health_insights(logs)
        return {"insight": insight}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
