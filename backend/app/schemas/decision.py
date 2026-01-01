"""Decision-related schemas."""
from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, Field


class DecisionType(str, Enum):
    """Decision type enumeration."""
    YES_NO = "YES_NO"
    TWO_OPTION = "TWO_OPTION"


class ClarifyingAnswer(BaseModel):
    """Schema for a clarifying answer."""
    question_id: str = Field(..., description="The ID of the question being answered")
    answer: str = Field(..., description="The answer to the question")


class ClarifyRequest(BaseModel):
    """Schema for clarification request."""
    decision_type: DecisionType = Field(..., description="Type of decision")
    dilemma: str = Field(..., description="The decision dilemma")
    option_a: Optional[str] = Field(None, description="First option (required for TWO_OPTION)")
    option_b: Optional[str] = Field(None, description="Second option (required for TWO_OPTION)")


class YesNoAnalyzeRequest(BaseModel):
    """Schema for yes/no analysis request."""
    dilemma: str = Field(..., description="The decision dilemma")
    clarifying_answers: List[ClarifyingAnswer] = Field(..., description="Answers to clarifying questions")


class TwoOptionAnalyzeRequest(BaseModel):
    """Schema for two-option analysis request."""
    dilemma: str = Field(..., description="The decision dilemma")
    option_a: str = Field(..., description="First option")
    option_b: str = Field(..., description="Second option")
    clarifying_answers: List[ClarifyingAnswer] = Field(..., description="Answers to clarifying questions")

