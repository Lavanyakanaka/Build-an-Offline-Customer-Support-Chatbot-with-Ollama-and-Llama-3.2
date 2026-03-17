# Offline Customer Support Chatbot with Ollama and Llama 3.2

This project evaluates whether a small local language model can handle basic e-commerce support questions without sending any data to external APIs. It uses Ollama to run `llama3.2:3b` locally, compares zero-shot and one-shot prompting, and logs the responses in a markdown evaluation sheet.

## Project Structure

```text
.
├── chatbot.py
├── eval/
│   └── results.md
├── prompts/
│   ├── one_shot_template.txt
│   └── zero_shot_template.txt
├── report.md
└── setup.md
```

## What the Script Does

1. Loads the two prompt templates from the `prompts/` directory.
2. Iterates through 20 e-commerce queries adapted from Ubuntu-style support issues.
3. Sends one zero-shot prompt and one one-shot prompt per query to `http://localhost:11434/api/generate`.
4. Stores the responses in `eval/results.md` with manual scoring columns for relevance, coherence, and helpfulness.

## Run the Evaluation

```powershell
& ".\.venv\Scripts\python.exe" .\chatbot.py
```

To run only a subset while testing:

```powershell
& ".\.venv\Scripts\python.exe" .\chatbot.py --limit 3
```

## Requirements

- Ollama installed and running locally.
- The `llama3.2:3b` model pulled into Ollama.
- Python packages `requests` and `datasets` installed in the local virtual environment.

## Notes

- The Hugging Face dataset identifier referenced in the task was unavailable from this environment during implementation, so the query list is stored directly in `chatbot.py` together with the original Ubuntu-style support issues that inspired each e-commerce adaptation.
- `eval/results.md` is intended to be the final scored evaluation artifact after the script is run.