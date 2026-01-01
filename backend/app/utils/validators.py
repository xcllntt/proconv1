"""Validation utilities."""
from typing import List
from fastapi import HTTPException, status
from app.schemas.decision import ClarifyRequest, YesNoAnalyzeRequest, TwoOptionAnalyzeRequest


def validate_clarify_request(request: ClarifyRequest) -> None:
    """
    Validate clarification request.
    
    Args:
        request: The clarification request
        
    Raises:
        HTTPException: If validation fails
    """
    if request.decision_type.value == "TWO_OPTION":
        if not request.option_a or not request.option_b:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="option_a and option_b are required for TWO_OPTION decisions"
            )
    
    if not request.dilemma or not request.dilemma.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="dilemma is required and cannot be empty"
        )


def validate_analyze_request(request: YesNoAnalyzeRequest | TwoOptionAnalyzeRequest) -> None:
    """
    Validate analysis request.
    
    Args:
        request: The analysis request
        
    Raises:
        HTTPException: If validation fails
    """
    if not request.clarifying_answers or len(request.clarifying_answers) == 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="clarifying_answers is required and cannot be empty"
        )
    
    if not request.dilemma or not request.dilemma.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="dilemma is required and cannot be empty"
        )
    
    if isinstance(request, TwoOptionAnalyzeRequest):
        if not request.option_a or not request.option_b:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="option_a and option_b are required"
            )

