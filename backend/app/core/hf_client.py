"""Hugging Face Inference API client."""
import json
import re
from typing import Dict, Any, Optional
import requests
from app.core.config import settings


class HuggingFaceClient:
    """Client for interacting with Hugging Face Inference API."""
    
    def __init__(self):
        self.api_token = settings.HF_API_TOKEN
        self.api_url = settings.HF_API_URL
        self.timeout = settings.REQUEST_TIMEOUT
    
    def _normalize_json(self, text: str) -> str:
        """Extract and normalize JSON from model output."""
        # Try to find JSON object in the text
        json_match = re.search(r'\{[\s\S]*\}', text)
        if json_match:
            return json_match.group(0)
        return text
    
    def _parse_json_response(self, text: str) -> Dict[str, Any]:
        """Parse JSON from model response, handling various formats."""
        try:
            normalized = self._normalize_json(text)
            return json.loads(normalized)
        except json.JSONDecodeError:
            # Try to fix common JSON issues
            normalized = self._normalize_json(text)
            # Remove trailing commas
            normalized = re.sub(r',\s*}', '}', normalized)
            normalized = re.sub(r',\s*]', ']', normalized)
            try:
                return json.loads(normalized)
            except json.JSONDecodeError:
                raise ValueError("Failed to parse JSON response from model")
    
    def generate(self, prompt: str) -> Dict[str, Any]:
        """
        Generate text using Hugging Face Inference API.
        
        Args:
            prompt: The prompt to send to the model
            
        Returns:
            Parsed JSON response from the model
            
        Raises:
            requests.RequestException: If the API request fails
            ValueError: If the response cannot be parsed as JSON
        """
        if not self.api_token:
            raise ValueError("HF_API_TOKEN is not set")
        
        if not settings.HF_MODEL_ID:
            raise ValueError("HF_MODEL_ID is not set")
        
        if not self.api_url:
            raise ValueError("HF_API_URL is not properly configured")
        
        headers = {
            "Authorization": f"Bearer {self.api_token}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "inputs": prompt,
            "parameters": {
                "return_full_text": False,
                "max_new_tokens": 2000,
                "temperature": 0.7
            }
        }
        
        try:
            response = requests.post(
                self.api_url,
                headers=headers,
                json=payload,
                timeout=self.timeout
            )
            response.raise_for_status()
            
            result = response.json()
            
            # Extract generated text from response
            # Hugging Face Inference API typically returns a list
            if isinstance(result, list) and len(result) > 0:
                if isinstance(result[0], dict):
                    generated_text = result[0].get("generated_text", "")
                else:
                    generated_text = str(result[0])
            elif isinstance(result, dict):
                generated_text = result.get("generated_text", result.get("text", str(result)))
            else:
                generated_text = str(result)
            
            # If generated_text includes the prompt, extract only the new part
            # (This happens when return_full_text behavior varies)
            if prompt in generated_text:
                # Find where the prompt ends and new content begins
                prompt_end = generated_text.find(prompt) + len(prompt)
                generated_text = generated_text[prompt_end:].strip()
            
            # Parse the generated text as JSON
            return self._parse_json_response(generated_text)
            
        except requests.Timeout:
            raise requests.RequestException("Request to Hugging Face API timed out")
        except requests.RequestException as e:
            raise requests.RequestException(f"Hugging Face API request failed: {str(e)}")
        except ValueError as e:
            raise ValueError(f"Failed to parse model response: {str(e)}")


hf_client = HuggingFaceClient()

