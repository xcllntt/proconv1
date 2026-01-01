# Procon Backend API

A FastAPI-based backend for decision analysis using Hugging Face Inference API.

## Features

- Generate clarifying questions for decision dilemmas
- Analyze yes/no decisions with pros and cons
- Analyze two-option decisions with side-by-side comparison
- Stateless architecture with no authentication required
- Neutral analysis without recommendations or scoring

## Tech Stack

- Python 3.10+
- FastAPI
- Hugging Face Inference API
- uvicorn
- python-dotenv
- requests
- pydantic

## Setup Instructions

### 1. Prerequisites

- Python 3.10 or higher
- pip (Python package manager)
- Hugging Face API token and model ID

### 2. Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 3. Environment Variables

Create a `.env` file in the `backend` directory:

```bash
cp .env.example .env
```

Edit `.env` and set your Hugging Face credentials:

```
HF_API_TOKEN=your_huggingface_api_token_here
HF_MODEL_ID=your_model_id_here
```

**Getting Hugging Face Credentials:**

1. Sign up at [Hugging Face](https://huggingface.co/)
2. Go to Settings → Access Tokens to create an API token
3. Choose a model ID from the [Hugging Face Model Hub](https://huggingface.co/models)
   - Recommended: Models that support text generation (e.g., `mistralai/Mistral-7B-Instruct-v0.2`, `meta-llama/Llama-2-7b-chat-hf`)

### 4. Run Locally

Start the development server:

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

### 5. Access API Documentation

Once the server is running, access the interactive Swagger documentation at:

```
http://localhost:8000/docs
```

Or the alternative ReDoc documentation at:

```
http://localhost:8000/redoc
```

## API Endpoints

### Health Check

```
GET /api/v1/health
```

Returns: `{"status": "ok"}`

### Generate Clarifying Questions

```
POST /api/v1/decision/clarify
```

Request body:
```json
{
  "decision_type": "YES_NO" | "TWO_OPTION",
  "dilemma": "Should I change careers?",
  "option_a": "Stay in current job" (required only if TWO_OPTION),
  "option_b": "Switch to new field" (required only if TWO_OPTION)
}
```

Response:
```json
{
  "questions": [
    {"id": "q1", "text": "What are your main priorities in a career?"},
    {"id": "q2", "text": "What timeline are you considering?"}
  ]
}
```

### Analyze Yes/No Decision

```
POST /api/v1/decision/analyze/yes-no
```

Request body:
```json
{
  "dilemma": "Should I change careers?",
  "clarifying_answers": [
    {"question_id": "q1", "answer": "Work-life balance and growth"},
    {"question_id": "q2", "answer": "Within the next year"}
  ]
}
```

Response:
```json
{
  "pros": ["Pro 1", "Pro 2"],
  "cons": ["Con 1", "Con 2"],
  "disclaimer": "This is not professional advice. The final decision is yours."
}
```

### Analyze Two-Option Decision

```
POST /api/v1/decision/analyze/two-option
```

Request body:
```json
{
  "dilemma": "Which job should I take?",
  "option_a": "Job A: Startup with equity",
  "option_b": "Job B: Corporate with stability",
  "clarifying_answers": [
    {"question_id": "q1", "answer": "Financial security is important"},
    {"question_id": "q2", "answer": "I prefer flexibility"}
  ]
}
```

Response:
```json
{
  "option_a": {
    "pros": ["Pro 1", "Pro 2"],
    "cons": ["Con 1", "Con 2"]
  },
  "option_b": {
    "pros": ["Pro 1", "Pro 2"],
    "cons": ["Con 1", "Con 2"]
  },
  "final_comparison": [
    {
      "dimension": "Financial Risk",
      "option_a": "Higher risk, potential for high reward",
      "option_b": "Lower risk, stable income"
    }
  ],
  "disclaimer": "This is not professional advice. The final decision is yours."
}
```

## Testing Endpoints via Swagger

1. Start the server: `uvicorn app.main:app --reload`
2. Open `http://localhost:8000/docs` in your browser
3. Click on any endpoint to expand it
4. Click "Try it out"
5. Fill in the request body (JSON format)
6. Click "Execute"
7. View the response below

## Project Structure

```
backend/
├── app/
│   ├── main.py                 # FastAPI application entry point
│   ├── api/
│   │   ├── health.py          # Health check endpoint
│   │   └── decision.py        # Decision-related endpoints
│   ├── core/
│   │   ├── config.py          # Configuration and settings
│   │   ├── prompts.py         # LLM prompt templates
│   │   └── hf_client.py       # Hugging Face API client
│   ├── schemas/
│   │   ├── decision.py        # Request schemas
│   │   └── response.py        # Response schemas
│   ├── services/
│   │   ├── clarification_service.py  # Question generation service
│   │   └── analysis_service.py       # Decision analysis service
│   └── utils/
│       └── validators.py      # Request validation utilities
├── .env.example               # Example environment variables
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## Important Notes

- **Mandatory Flow**: Every decision must go through clarifying questions before analysis
- **No Recommendations**: The API provides neutral analysis without recommending choices
- **No Scoring**: Options are not scored or ranked
- **No History**: All requests are stateless with no storage
- **Clarification Required**: Analysis endpoints reject requests without clarifying answers

## Error Handling

- `400 Bad Request`: Invalid request (missing required fields, empty clarifying answers)
- `422 Validation Error`: Request validation failed
- `503 Service Unavailable`: AI service unavailable or model error
- `500 Internal Server Error`: Unexpected server error

Error responses do not expose:
- Prompt details
- Stack traces
- Model internals

## License

This project is provided as-is for the Procon application.

