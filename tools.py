from pydantic import BaseModel, Field


class MultiLanguageSolution(BaseModel):
    question: str = Field(description="The original coding question asked by the user")
    python_solution: str = Field(description="Complete solution written in Python")
    javascript_solution: str = Field(description="Complete solution written in JavaScript")
    java_solution: str = Field(description="Complete solution written in Java")
    cpp_solution: str = Field(description="Complete solution written in C++")
    explanation: str = Field(description="Brief explanation of the algorithm")


def build_coding_prompt(question: str) -> str:
    return (
        "Provide clean, working code solutions for the following problem in "
        "Python, JavaScript, Java, and C++. Include a brief explanation of the "
        "algorithm. Return every field required by the response schema.\n\n"
        f"Problem: {question}"
    )
