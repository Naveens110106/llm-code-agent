import json
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from tools import MultiLanguageSolution, build_coding_prompt

# Load the .env file beside this source file. Environment variables already
# configured by the operating system or hosting provider take precedence.
load_dotenv(dotenv_path=Path(__file__).resolve().with_name(".env"))


def generate_code_solutions(problem: str) -> dict[str, str]:
    """Generate structured solutions in four programming languages."""
    normalized_problem = problem.strip()
    if len(normalized_problem) < 5:
        raise ValueError("Please provide a coding problem with at least 5 characters.")

    if not os.getenv("GOOGLE_API_KEY", "").strip():
        raise RuntimeError(
            "GOOGLE_API_KEY is missing. Add it to your .env file or hosting environment."
        )

    model_name = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite").strip()

    llm = ChatGoogleGenerativeAI(
        model=model_name,
        thinking_level="MEDIUM",
    )
    structured_llm = llm.with_structured_output(MultiLanguageSolution)
    result = structured_llm.invoke(build_coding_prompt(normalized_problem))

    # with_structured_output returns the Pydantic model for this schema.
    return result.model_dump()


if __name__ == "__main__":
    sample_problem = "Write a function to check whether a string is a palindrome."
    solutions = generate_code_solutions(sample_problem)
    print(json.dumps(solutions, indent=2, ensure_ascii=False))
