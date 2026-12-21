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


def main() -> int:
    """Run the interactive command-line version of the coding agent."""
    problem = input("Enter your coding problem: ").strip()
    if len(problem) < 5:
        print("Please enter a coding problem with at least 5 characters.")
        return 1

    try:
        solutions = generate_code_solutions(problem)
    except (ValueError, RuntimeError) as exc:
        print(f"Configuration or input error: {exc}")
        return 1
    except Exception:
        print(
            "Gemini request failed. Check your API key, model name, "
            "internet connection, and API quota."
        )
        return 1

    print(json.dumps(solutions, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
