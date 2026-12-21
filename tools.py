from pydantic import BaseModel, ConfigDict, Field


class MultiLanguageSolution(BaseModel):
    """Expected JSON structure returned by the Gemini coding assistant."""

    model_config = ConfigDict(extra="forbid")

    question: str = Field(
        description="The original coding problem provided by the user."
    )
    python_solution: str = Field(
        description="A complete, runnable Python 3 solution, including a usage example."
    )
    javascript_solution: str = Field(
        description="A complete, runnable modern JavaScript solution, including a usage example."
    )
    java_solution: str = Field(
        description="A complete Java solution with a class and runnable main method."
    )
    cpp_solution: str = Field(
        description="A complete C++17 solution with required headers and a runnable main function."
    )
    explanation: str = Field(
        description=(
            "Explain the algorithm, important assumptions, edge cases, and time/space complexity."
        )
    )


def build_coding_prompt(question: str) -> str:
    """Build a consistent prompt for all supported programming languages."""
    return f"""
You are an experienced software engineer and programming tutor.

Solve the coding problem below:
{question}

Requirements:
1. Provide complete solutions in Python 3, JavaScript (modern ES6+), Java, and C++17.
2. Use the same algorithm and the same input assumptions in all four languages.
3. Include all required imports, declarations, and a runnable usage example.
4. Handle reasonable edge cases, including empty input where applicable.
5. Use standard libraries only unless the problem explicitly requires otherwise.
6. Keep each solution readable and add brief comments where they improve clarity.
7. In the explanation, describe the algorithm, assumptions, edge cases, and time/space complexity.
8. Do not claim that code was executed or tested unless it was actually executed.
9. Return the six fields defined by the response schema. Do not omit a language.
""".strip()
