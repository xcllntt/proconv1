"""Service for analyzing decisions."""
from app.core.hf_client import hf_client
from app.core.prompts import build_yes_no_analysis_prompt, build_two_option_analysis_prompt
from app.schemas.decision import YesNoAnalyzeRequest, TwoOptionAnalyzeRequest
from app.schemas.response import (
    YesNoAnalysisResponse,
    TwoOptionAnalysisResponse,
    OptionAnalysis,
    DimensionComparison
)
from fastapi import HTTPException, status
import requests


class AnalysisService:
    """Service for analyzing decisions."""
    
    def analyze_yes_no(self, request: YesNoAnalyzeRequest) -> YesNoAnalysisResponse:
        """
        Analyze a yes/no decision.
        
        Args:
            request: The analysis request
            
        Returns:
            Response containing pros and cons
            
        Raises:
            HTTPException: If analysis fails
        """
        try:
            # Convert clarifying answers to dict format for prompt
            clarifying_answers = [
                {"question_id": qa.question_id, "answer": qa.answer}
                for qa in request.clarifying_answers
            ]
            
            prompt = build_yes_no_analysis_prompt(
                dilemma=request.dilemma,
                clarifying_answers=clarifying_answers
            )
            
            response = hf_client.generate(prompt)
            
            # Extract pros and cons
            pros = response.get("pros", [])
            cons = response.get("cons", [])
            
            # Ensure they are lists
            if not isinstance(pros, list):
                pros = [str(pros)] if pros else []
            if not isinstance(cons, list):
                cons = [str(cons)] if cons else []
            
            # Convert to strings if needed
            pros = [str(p) for p in pros]
            cons = [str(c) for c in cons]
            
            return YesNoAnalysisResponse(
                pros=pros,
                cons=cons,
                disclaimer="This is not professional advice. The final decision is yours."
            )
            
        except requests.RequestException as e:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="Failed to connect to AI service"
            )
        except ValueError as e:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="Failed to process AI service response"
            )
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="An error occurred while analyzing the decision"
            )
    
    def analyze_two_option(self, request: TwoOptionAnalyzeRequest) -> TwoOptionAnalysisResponse:
        """
        Analyze a two-option decision.
        
        Args:
            request: The analysis request
            
        Returns:
            Response containing analysis for both options
            
        Raises:
            HTTPException: If analysis fails
        """
        try:
            # Convert clarifying answers to dict format for prompt
            clarifying_answers = [
                {"question_id": qa.question_id, "answer": qa.answer}
                for qa in request.clarifying_answers
            ]
            
            prompt = build_two_option_analysis_prompt(
                dilemma=request.dilemma,
                option_a=request.option_a,
                option_b=request.option_b,
                clarifying_answers=clarifying_answers
            )
            
            response = hf_client.generate(prompt)
            
            # Extract option analyses
            option_a_data = response.get("option_a", {})
            option_b_data = response.get("option_b", {})
            
            # Build OptionAnalysis objects
            option_a_pros = option_a_data.get("pros", [])
            option_a_cons = option_a_data.get("cons", [])
            option_b_pros = option_b_data.get("pros", [])
            option_b_cons = option_b_data.get("cons", [])
            
            # Ensure they are lists and convert to strings
            if not isinstance(option_a_pros, list):
                option_a_pros = [str(option_a_pros)] if option_a_pros else []
            if not isinstance(option_a_cons, list):
                option_a_cons = [str(option_a_cons)] if option_a_cons else []
            if not isinstance(option_b_pros, list):
                option_b_pros = [str(option_b_pros)] if option_b_pros else []
            if not isinstance(option_b_cons, list):
                option_b_cons = [str(option_b_cons)] if option_b_cons else []
            
            option_a_analysis = OptionAnalysis(
                pros=[str(p) for p in option_a_pros],
                cons=[str(c) for c in option_a_cons]
            )
            
            option_b_analysis = OptionAnalysis(
                pros=[str(p) for p in option_b_pros],
                cons=[str(c) for c in option_b_cons]
            )
            
            # Extract final comparison
            final_comparison_data = response.get("final_comparison", [])
            if not isinstance(final_comparison_data, list):
                final_comparison_data = []
            
            final_comparison = []
            for comp in final_comparison_data:
                if isinstance(comp, dict):
                    final_comparison.append(DimensionComparison(
                        dimension=str(comp.get("dimension", "")),
                        option_a=str(comp.get("option_a", "")),
                        option_b=str(comp.get("option_b", ""))
                    ))
            
            return TwoOptionAnalysisResponse(
                option_a=option_a_analysis,
                option_b=option_b_analysis,
                final_comparison=final_comparison,
                disclaimer="This is not professional advice. The final decision is yours."
            )
            
        except requests.RequestException as e:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="Failed to connect to AI service"
            )
        except ValueError as e:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="Failed to process AI service response"
            )
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="An error occurred while analyzing the decision"
            )


analysis_service = AnalysisService()

