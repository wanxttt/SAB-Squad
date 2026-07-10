from fastapi import APIRouter, Depends, status, HTTPException
from pydantic import BaseModel
from typing import Optional, List

router = APIRouter()

STAGE_MAP = {
    "REGISTERED": "SUBSCRIPTION_ACTIVE",
    "SUBSCRIPTION_ACTIVE": "ONBOARDED",
    "ONBOARDED": "ASSESSMENT_COMPLETED",
    "ASSESSMENT_COMPLETED": "PERSONALITY_ANALYZED",
    "PERSONALITY_ANALYZED": "ROADMAP_READY",
    "ROADMAP_READY": "DASHBOARD_READY",
    "DASHBOARD_READY": "LEARNING_ACTIVE"
}

class JourneyUpdatePayload(BaseModel):
    user_id: Optional[str] = "test_user"
    current_stage: Optional[str] = "SUBSCRIPTION_ACTIVE"
    metadata: Optional[dict] = None

@router.post("/onboarding/start", status_code=status.HTTP_200_OK)
async def start_onboarding(payload: Optional[JourneyUpdatePayload] = None):
    return {
        "success": True,
        "status": "processing",
        "message": "AI Roadmap generation initialized seamlessly.",
        "next_stage": "ROADMAP_READY",
        "milestones": [
            {"id": "m1", "title": "Milestone 1: Web Development Fundamentals", "description": "Master HTML, CSS, and basic JavaScript programming structures.", "status": "active"},
            {"id": "m2", "title": "Milestone 2: Frontend Engineering Stack", "description": "Deep dive into component reactivity using modern tools like React and TypeScript.", "status": "locked"},
            {"id": "m3", "title": "Milestone 3: Full-Stack Integration & APIs", "description": "Design secure backend server architectures using Node.js, Express, and databases.", "status": "locked"}
        ],
        "first_week_actions": [
            "Configure local IDE workspace and build environments.",
            "Review foundational version control concepts using basic Git branches."
        ],
        # Aligned to multiple potential frontend array property conventions
        "target_skills": ["JavaScript", "React", "State Management", "RESTful Core APIs"],
        "skills": ["JavaScript", "React", "State Management", "RESTful Core APIs"],
        
        # Aligned to both structured object mapping and simple string list representations
        "target_careers": ["Full-Stack Web Developer", "Frontend UI Specialist", "Software Engineer"],
        "careers": ["Full-Stack Web Developer", "Frontend UI Specialist", "Software Engineer"],
        "career_trajectories": [
            {"title": "Full-Stack Web Developer", "demand": "High"},
            {"title": "Frontend UI Specialist", "demand": "High"}
        ]
    }

@router.post("/process-stage", status_code=status.HTTP_200_OK)
async def process_journey_stage(payload: JourneyUpdatePayload):
    current = payload.current_stage
    next_stage = STAGE_MAP.get(current, current)
    
    return {
        "success": True,
        "user_id": payload.user_id,
        "previous_stage": current,
        "current_stage": next_stage,
        "message": f"Stage advanced successfully to {next_stage}"
    }
