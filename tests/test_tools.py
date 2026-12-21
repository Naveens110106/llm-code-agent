import pytest
from pydantic import ValidationError

from tools import MultiLanguageSolution, build_coding_prompt


def test_solution_schema_accepts_all_required_fields():
    solution = MultiLanguageSolution(
        question="Write a palindrome checker.",
        python_solution="def check(value): return value == value[::-1]",
        javascript_solution="const check = (value) => value === value.split('').reverse().join('');",
        java_solution="class Main { }",
        cpp_solution="#include <string>\nint main() { return 0; }",
        explanation="Compare the input with its reversed form.",
    )

    assert solution.question == "Write a palindrome checker."
    assert solution.python_solution.startswith("def check")


def test_solution_schema_rejects_missing_required_field():
    with pytest.raises(ValidationError):
        MultiLanguageSolution(
            question="Write a palindrome checker.",
            python_solution="def check(value): return value == value[::-1]",
            javascript_solution="const check = (value) => value === value.split('').reverse().join('');",
            java_solution="class Main { }",
            cpp_solution="#include <string>\nint main() { return 0; }",
            # explanation intentionally omitted
        )


def test_solution_schema_rejects_unexpected_field():
    with pytest.raises(ValidationError):
        MultiLanguageSolution(
            question="Write a palindrome checker.",
            python_solution="def check(value): return value == value[::-1]",
            javascript_solution="const check = (value) => value === value.split('').reverse().join('');",
            java_solution="class Main { }",
            cpp_solution="#include <string>\nint main() { return 0; }",
            explanation="Compare the input with its reversed form.",
            unexpected_field="should not be accepted",
        )


def test_prompt_requests_all_four_languages_and_consistent_logic():
    prompt = build_coding_prompt("Write a palindrome checker.")

    assert "Python 3" in prompt
    assert "JavaScript" in prompt
    assert "Java" in prompt
    assert "C++17" in prompt
    assert "same algorithm" in prompt
    assert "Write a palindrome checker." in prompt
