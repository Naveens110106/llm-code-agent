from fastapi.testclient import TestClient

import api


client = TestClient(api.app)

SAMPLE_RESPONSE = {
    "question": "Write a function to check whether a string is a palindrome.",
    "python_solution": "def is_palindrome(value):\n    return value == value[::-1]",
    "javascript_solution": "const isPalindrome = (value) => value === value.split('').reverse().join('');",
    "java_solution": "class Main { public static boolean isPalindrome(String value) { return value.equals(new StringBuilder(value).reverse().toString()); } }",
    "cpp_solution": "#include <algorithm>\n#include <string>\nbool isPalindrome(std::string value) { auto reversed = value; std::reverse(reversed.begin(), reversed.end()); return value == reversed; }",
    "explanation": "Compare the input with its reversed form. Time complexity: O(n); space complexity: O(n).",
}


def test_root_returns_api_information():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["docs"] == "/docs"
    assert response.json()["health"] == "/health"


def test_health_returns_ok():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_generate_returns_structured_solutions(monkeypatch):
    def fake_generate(problem: str):
        assert problem == "Write a function to check whether a string is a palindrome."
        return SAMPLE_RESPONSE

    monkeypatch.setattr(api, "generate_code_solutions", fake_generate)

    response = client.post(
        "/generate",
        json={"problem": "  Write a function to check whether a string is a palindrome.  "},
    )

    assert response.status_code == 200
    body = response.json()
    assert set(body) == set(SAMPLE_RESPONSE)
    assert body["python_solution"]
    assert body["javascript_solution"]
    assert body["java_solution"]
    assert body["cpp_solution"]
    assert body["explanation"]


def test_generate_rejects_too_short_problem():
    response = client.post("/generate", json={"problem": "Hi"})

    assert response.status_code == 422


def test_generate_rejects_whitespace_only_problem():
    response = client.post("/generate", json={"problem": "     "})

    assert response.status_code == 422


def test_generate_rejects_problem_over_maximum_length():
    response = client.post("/generate", json={"problem": "x" * 5001})

    assert response.status_code == 422


def test_generate_returns_503_when_api_key_is_missing(monkeypatch):
    def raise_configuration_error(problem: str):
        raise RuntimeError("GOOGLE_API_KEY is missing.")

    monkeypatch.setattr(api, "generate_code_solutions", raise_configuration_error)

    response = client.post("/generate", json={"problem": "Write a palindrome checker."})

    assert response.status_code == 503
    assert "GOOGLE_API_KEY" in response.json()["detail"]


def test_generate_returns_502_when_provider_fails(monkeypatch):
    def raise_provider_error(problem: str):
        raise Exception("simulated provider error")

    monkeypatch.setattr(api, "generate_code_solutions", raise_provider_error)

    response = client.post("/generate", json={"problem": "Write a palindrome checker."})

    assert response.status_code == 502
    assert "LLM provider" in response.json()["detail"]
