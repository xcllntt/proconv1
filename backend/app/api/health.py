"""Health check endpoint."""
from fastapi import APIRouter
from typing import Dict

router = APIRouter()


@router.get("/health", response_model=Dict[str, str])
async def health_check():
    """
    Health check endpoint.
    
    Returns:
        Status dictionary with "status": "ok"
    """
    return {"status": "ok"}

