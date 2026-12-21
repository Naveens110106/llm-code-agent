import logging

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, field_validator

from main import generate_code_solutions
from tools import MultiLanguageSolution

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Multi-Language AI Coding Agent API",
    description=(
        "Generate structured coding solutions in Python, JavaScript, Java, "
        "and C++ using Google Gemini."
    ),
    version="1.1.0",
)


class GenerateRequest(BaseModel):
    """Validated request body for the code-generation endpoint."""

    problem: str = Field(
        ...,
        min_length=5,
        max_length=5000,
        description="Describe the coding problem to solve (5–5000 characters).",
        examples=["Write a function to check whether a string is a palindrome."],
    )

    @field_validator("problem")
    @classmethod
    def normalize_problem(cls, value: str) -> str:
        normalized = value.strip()
        if len(normalized) < 5:
            raise ValueError("The coding problem must contain at least 5 non-space characters.")
        return normalized


@app.get("/", tags=["Health"])
def root():
    """Return basic API information."""
    return {
        "message": "Multi-Language AI Coding Agent API is running.",
        "docs": "/docs",
        "health": "/health",
    }


@app.get("/health", tags=["Health"])
def health():
    """Liveness check for the API service."""
    return {"status": "ok"}


@app.post(
    "/generate",
    response_model=MultiLanguageSolution,
    tags=["Code Generation"],
    summary="Generate multi-language coding solutions",
)
def generate(request: GenerateRequest):
    """Generate structured code solutions for a supplied programming problem."""
    try:
        return generate_code_solutions(request.problem)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except RuntimeError as exc:
        logger.warning("Code generation configuration error: %s", exc)
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except Exception as exc:
        logger.exception("Code generation failed")
        raise HTTPException(
            status_code=502,
            detail=(
                "The LLM provider could not complete the request. "
                "Check the server logs and Gemini API configuration."
            ),
        ) from exc
