# Setup Instructions

## 1. Install Ollama

On Windows, install Ollama from the official installer or with `winget`:

```powershell
winget install --id Ollama.Ollama -e --accept-package-agreements --accept-source-agreements
```

Verify the installation:

```powershell
& "C:\Users\<your-user>\AppData\Local\Programs\Ollama\ollama.exe" --version
```

## 2. Pull the Required Model

```powershell
& "C:\Users\<your-user>\AppData\Local\Programs\Ollama\ollama.exe" pull llama3.2:3b
```

The Ollama local API should then be available at `http://localhost:11434`.

## 3. Create and Activate the Python Environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the required libraries:

```powershell
pip install requests datasets
```

## 4. Run the Chatbot Evaluation

```powershell
& ".\.venv\Scripts\python.exe" .\chatbot.py
```

This generates `eval/results.md` with:

- A query adaptation table.
- A markdown results table covering all 20 queries.
- Two responses per query: one zero-shot and one one-shot.
- Three scoring columns ready for manual evaluation.

## 5. Review the Deliverables

- `eval/results.md`: Full output log and manual scores.
- `report.md`: Summary analysis comparing zero-shot and one-shot prompting.
- `prompts/zero_shot_template.txt`: Zero-shot prompt template.
- `prompts/one_shot_template.txt`: One-shot prompt template.

## Troubleshooting

- If requests fail with a connection error, confirm the Ollama desktop app is running.
- If `chatbot.py` reports a bad status code, test the API manually at `http://localhost:11434/api/tags`.
- If the model is slow, that is expected on CPU-only hardware.