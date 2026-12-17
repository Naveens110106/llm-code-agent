import json
import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from tools import MultiLanguageSolution, build_coding_prompt

load_dotenv()


def generate_code_solutions(problem: str) -> dict:
    """Generate structured multi-language code solutions using Gemini."""
    if not problem or not problem.strip():
        raise ValueError("The coding problem must not be empty.")

    if not os.getenv("GOOGLE_API_KEY"):
        raise RuntimeError("GOOGLE_API_KEY is not configured.")

    llm = ChatGoogleGenerativeAI(
        model=os.getenv("GEMINI_MODEL", "gemini-2.5-flash"),
        temperature=0,
    )
    structured_llm = llm.with_structured_output(MultiLanguageSolution)
    result = structured_llm.invoke(build_coding_prompt(problem.strip()))

    if hasattr(result, "model_dump"):
        return result.model_dump()
    return json.loads(result)


if __name__ == "__main__":
    sample_problem = "Write a function to check whether a string is a palindrome."
    print(json.dumps(generate_code_solutions(sample_problem), indent=2))
