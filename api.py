import logging

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from main import generate_code_solutions
from tools import MultiLanguageSolution

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Multi-Language AI Coding Agent API",
    description="Generate structured coding solutions with Google Gemini.",
    version="1.0.0",
)


class GenerateRequest(BaseModel):
    problem: str = Field(
        ...,
        min_length=5,
        max_length=5000,
        description="Describe the coding problem to solve.",
        examples=["Write a function to check whether a string is a palindrome."],
    )


@app.get("/")
def root():
    return {
        "message": "Multi-Language AI Coding Agent API is running.",
        "docs": "/docs",
        "health": "/health",
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/generate", response_model=MultiLanguageSolution)
def generate(request: GenerateRequest):
    try:
        return generate_code_solutions(request.problem)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except Exception:
        logger.exception("Code generation failed")
        raise HTTPException(
            status_code=502,
            detail="The LLM provider failed to generate a solution. Check server logs.",
        )
