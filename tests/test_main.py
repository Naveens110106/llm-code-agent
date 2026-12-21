import pytest

from main import generate_code_solutions


def test_short_problem_is_rejected_before_api_key_check():
    with pytest.raises(ValueError, match="at least 5 characters"):
        generate_code_solutions("  ")


def test_missing_google_api_key_has_a_clear_error(monkeypatch):
    monkeypatch.delenv("GOOGLE_API_KEY", raising=False)

    with pytest.raises(RuntimeError, match="GOOGLE_API_KEY is missing"):
        generate_code_solutions("Write a palindrome checker.")
