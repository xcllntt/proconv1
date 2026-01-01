"""Response schemas."""
from typing import List
from pydantic import BaseModel, Field


class Question(BaseModel):
    """Schema for a clarifying question."""
    id: str = Field(..., description="Unique identifier for the question")
    text: str = Field(..., description="The question text")


class ClarifyResponse(BaseModel):
    """Schema for clarification response."""
    questions: List[Question] = Field(..., description="List of clarifying questions")


class YesNoAnalysisResponse(BaseModel):
    """Schema for yes/no analysis response."""
    pros: List[str] = Field(..., description="Pros of saying yes")
    cons: List[str] = Field(..., description="Cons of saying yes")
    disclaimer: str = Field(
        default="This is not professional advice. The final decision is yours.",
        description="Disclaimer text"
    )


class OptionAnalysis(BaseModel):
    """Schema for analyzing a single option."""
    pros: List[str] = Field(..., description="Pros of this option")
    cons: List[str] = Field(..., description="Cons of this option")


class DimensionComparison(BaseModel):
    """Schema for comparing two options on a dimension."""
    dimension: str = Field(..., description="The dimension being compared")
    option_a: str = Field(..., description="Assessment for option A")
    option_b: str = Field(..., description="Assessment for option B")


class TwoOptionAnalysisResponse(BaseModel):
    """Schema for two-option analysis response."""
    option_a: OptionAnalysis = Field(..., description="Analysis of option A")
    option_b: OptionAnalysis = Field(..., description="Analysis of option B")
    final_comparison: List[DimensionComparison] = Field(..., description="Side-by-side comparison")
    disclaimer: str = Field(
        default="This is not professional advice. The final decision is yours.",
        description="Disclaimer text"
    )

