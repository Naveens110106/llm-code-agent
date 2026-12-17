# Multi-Language AI Coding Agent

A LangChain + Google Gemini application that accepts a programming problem and returns structured solutions in Python, JavaScript, Java, and C++.

## Features

- Structured LLM output validated with Pydantic.
- FastAPI REST API.
- Interactive Swagger API documentation.
- Health-check endpoint for deployment monitoring.

## Project structure

```text
.
├── api.py
├── main.py
├── tools.py
├── requirements.txt
├── render.yaml
├── .env.example
└── .env
```

## Local setup

1. Clone the repository:

   ```bash
   git clone https://github.com/Naveens110106/llm-code-agent.git
   cd llm-code-agent
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   ```

   Windows:

   ```bash
   venv\Scripts\activate
   ```

   macOS/Linux:

   ```bash
   source venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Copy `.env.example` to `.env` and replace the placeholder with your own Gemini API key:

   Windows PowerShell:

   ```powershell
   Copy-Item .env.example .env
   ```

   macOS/Linux:

   ```bash
   cp .env.example .env
   ```

   Open `.env` and set your key. Never commit `.env` or expose your API key.


5. Start the API:

   ```bash
   uvicorn api:app --reload
   ```

6. Open the interactive API docs at http://127.0.0.1:8000/docs.

## API endpoints

### GET /

Returns API status and documentation paths.

### GET /health

Returns the API health status. This endpoint is suitable for deployment health checks.

### POST /generate

Request body:

```json
{
  "problem": "Write a function to check whether a string is a palindrome."
}
```

The response contains:

- `question`
- `python_solution`
- `javascript_solution`
- `java_solution`
- `cpp_solution`
- `explanation`

## Test with curl

```bash
curl -X POST "http://127.0.0.1:8000/generate" \
  -H "Content-Type: application/json" \
  -d '{"problem":"Write a function to check whether a string is a palindrome."}'
```

## Deploy on Render

This repository includes a `render.yaml` Blueprint.

1. Push the repository to GitHub.
2. Sign in to Render and choose **New > Blueprint**.
3. Connect GitHub and select `Naveens110106/llm-code-agent`.
4. Review the service configuration from `render.yaml`.
5. Add `GOOGLE_API_KEY` as a secret environment variable in the Render service settings. Do not put the key in GitHub or in `render.yaml`.
6. Deploy the service. Render will assign a public URL.

After deployment, replace `YOUR-SERVICE` with the actual Render service hostname and test:

- `https://YOUR-SERVICE.onrender.com/`
- `https://YOUR-SERVICE.onrender.com/health`
- `https://YOUR-SERVICE.onrender.com/docs`

The live URL does not exist until the Render deployment succeeds.

## Configuration

- `GOOGLE_API_KEY`: Required Google Gemini API key.
- `GEMINI_MODEL`: Optional model override. Defaults to `gemini-3.5-flash-lite`.

## Notes

- A valid Gemini API key is required for `POST /generate`.
- LLM calls may incur provider usage or charges according to your Google AI account and model.
