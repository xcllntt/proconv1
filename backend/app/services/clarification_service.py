"""Service for generating clarifying questions."""
from app.core.hf_client import hf_client
from app.core.prompts import build_clarification_prompt
from app.schemas.decision import DecisionType, ClarifyRequest
from app.schemas.response import ClarifyResponse, Question
from fastapi import HTTPException, status
import requests


class ClarificationService:
    """Service for generating clarifying questions."""
    
    def generate_questions(self, request: ClarifyRequest) -> ClarifyResponse:
        """
        Generate clarifying questions for a decision.
        
        Args:
            request: The clarification request
            
        Returns:
            Response containing list of questions
            
        Raises:
            HTTPException: If generation fails
        """
        try:
            prompt = build_clarification_prompt(
                decision_type=request.decision_type.value,
                dilemma=request.dilemma,
                option_a=request.option_a,
                option_b=request.option_b
            )
            
            response = hf_client.generate(prompt)
            
            # Validate and extract questions
            if "questions" not in response:
                raise ValueError("Response missing 'questions' field")
            
            questions_data = response["questions"]
            if not isinstance(questions_data, list):
                raise ValueError("'questions' must be a list")
            
            if len(questions_data) < 3 or len(questions_data) > 6:
                # Still return what we got, but log if needed
                pass
            
            questions = []
            for idx, q in enumerate(questions_data, 1):
                if isinstance(q, dict):
                    q_id = q.get("id", f"q{idx}")
                    q_text = q.get("text", str(q))
                else:
                    q_id = f"q{idx}"
                    q_text = str(q)
                
                questions.append(Question(id=q_id, text=q_text))
            
            return ClarifyResponse(questions=questions)
            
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
                detail="An error occurred while generating questions"
            )


clarification_service = ClarificationService()

