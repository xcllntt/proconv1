"""Decision-related endpoints."""
from fastapi import APIRouter
from app.schemas.decision import (
    ClarifyRequest,
    YesNoAnalyzeRequest,
    TwoOptionAnalyzeRequest
)
from app.schemas.response import (
    ClarifyResponse,
    YesNoAnalysisResponse,
    TwoOptionAnalysisResponse
)
from app.services.clarification_service import clarification_service
from app.services.analysis_service import analysis_service
from app.utils.validators import validate_clarify_request, validate_analyze_request

router = APIRouter()


@router.post("/decision/clarify", response_model=ClarifyResponse)
async def clarify_decision(request: ClarifyRequest):
    """
    Generate clarifying questions for a decision.
    
    Args:
        request: Clarification request with dilemma and decision type
        
    Returns:
        Response containing list of clarifying questions
    """
    validate_clarify_request(request)
    return clarification_service.generate_questions(request)


@router.post("/decision/analyze/yes-no", response_model=YesNoAnalysisResponse)
async def analyze_yes_no(request: YesNoAnalyzeRequest):
    """
    Analyze a yes/no decision.
    
    Args:
        request: Analysis request with dilemma and clarifying answers
        
    Returns:
        Response containing pros and cons
    """
    validate_analyze_request(request)
    return analysis_service.analyze_yes_no(request)


@router.post("/decision/analyze/two-option", response_model=TwoOptionAnalysisResponse)
async def analyze_two_option(request: TwoOptionAnalyzeRequest):
    """
    Analyze a two-option decision.
    
    Args:
        request: Analysis request with dilemma, options, and clarifying answers
        
    Returns:
        Response containing analysis for both options and comparison
    """
    validate_analyze_request(request)
    return analysis_service.analyze_two_option(request)

