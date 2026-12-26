# LangChain document loaders with Gemini

These examples load text, CSV, PDF, directory, and webpage documents. The text
and webpage examples use Google's Gemini chat model through LangChain.

## Setup

1. Create an API key in [Google AI Studio](https://aistudio.google.com/app/apikey).
2. Create and activate a Python virtual environment.
3. Install dependencies with `pip install -r requirements.txt`.
4. Copy `.env.example` to `.env` and put your key in `GOOGLE_API_KEY`.
5. Run an example, such as `python text_loader.py` or `python webbase_loader.py`.

The default model is `gemini-2.5-flash`. Set `GEMINI_MODEL` in `.env` to a
Gemini model available to your Google AI Studio API key. Free-tier availability,
quotas, and model access depend on Google's current policies and region.

## GitHub and API key safety

Commit `.env.example`, not `.env`. The `.gitignore` excludes `.env` so the API
key stays local. If a real key was ever committed or shared, revoke it and
create a replacement.

The CSV and PDF loader examples only load documents and do not call a language
model, so they do not require a Gemini API key.
