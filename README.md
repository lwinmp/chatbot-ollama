# MANGOS Bot

A local chatbot running `gemma4:12b` through [Ollama](https://ollama.com), with a terminal client and a FastAPI web UI.

## Files

| File | Purpose |
|---|---|
| `test.py` | Sends one test message and prints the reply |
| `chatbit.py` | Interactive chat in the terminal |
| `server.py` | FastAPI backend with streaming replies |
| `index.html` | Web chat UI served by `server.py` |

## Requirements

- Python 3.9 or newer
- Ollama, installed and running
- Enough RAM or VRAM for a 12B model with a 32K context

## Setup

1. Download the model:

   ```bash
   ollama pull gemma4:12b
   ```

   If the Ollama app or service is not already running, start it in a separate terminal with `ollama serve`.

2. Create a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate        # macOS / Linux
   .venv\Scripts\Activate.ps1       # Windows PowerShell
   ```

3. Install the dependencies:

   ```bash
   pip install ollama fastapi uvicorn
   ```

## Run

### Quick test

```bash
python test.py
```

### Terminal chat

```bash
python chatbit.py
```

Type `exit` or `quit` to stop.

### Web UI

Set a password, then start the server from the project folder.

macOS / Linux:

```bash
export APP_PASSWORD="choose-a-strong-password"
uvicorn server:app --host 127.0.0.1 --port 8000
```

Windows PowerShell:

```powershell
$env:APP_PASSWORD="choose-a-strong-password"
uvicorn server:app --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000 and enter the same password. Tick **Deep Thinking** to enable reasoning mode.

The page loads `marked` from a CDN, so the browser needs internet access to render replies.

## Troubleshooting

- **Connection refused from Ollama:** make sure Ollama is running.
- **Model not found:** run `ollama pull gemma4:12b`.
- **Slow replies or out of memory:** lower `num_ctx` (for example to `8192`) in the Python files.