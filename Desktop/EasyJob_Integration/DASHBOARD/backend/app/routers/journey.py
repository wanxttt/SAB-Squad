from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from typing import Optional, List
import httpx
from app.routers.auth import get_current_user

router = APIRouter(prefix="/api/journey", tags=["journey"])

class JourneyStatusResponse(BaseModel):
    user_id: str
    current_stage: str
    dashboard_locked: bool
    completed_milestones: List[str]

class JourneyAdvanceRequest(BaseModel):
    next_stage: str

AI_BACKEND_URL = "http://127.0.0.1:8001/process-stage"

@router.get("/status")
async def get_student_journey_status(current: dict = Depends(get_current_user)):
    user_id = str(current.get("id") or current.get("_id") or "test_user")
    
    # In a production layout, fetch this state from your Neon database model
    # For integration testing, we assume an initial onboarding path
    stage = "ONBOARDED"
    unlocked_stages = ["ROADMAP_READY", "DASHBOARD_READY", "LEARNING_ACTIVE"]
    
    return {
        "user_id": user_id,
        "current_stage": stage,
        "dashboard_locked": stage not in unlocked_stages,
        "completed_milestones": []
    }

@router.post("/advance")
async def advance_journey_stage(payload: JourneyAdvanceRequest, current: dict = Depends(get_current_user)):
    user_id = str(current.get("id") or current.get("_id") or "test_user")
    
    # Cross-service communication loop: HTTPX client bridges Port 8000 to Port 8001
    async with httpx.AsyncClient(timeout=10.0) as client:
        try:
            response = await client.post(
                AI_BACKEND_URL,
                json={"user_id": user_id, "current_stage": payload.next_stage}
            )
            if response.status_code != 200:
                raise HTTPException(status_code=500, detail="AI microservice state synchronization failed")
            
            ai_data = response.json()
            return {
                "success": True,
                "gateway_status": "synced",
                "ai_response": ai_data
            }
        except httpx.RequestError as e:
            raise HTTPException(status_code=503, detail=f"Cannot reach AI Backend service on port 8001: {str(e)}")
