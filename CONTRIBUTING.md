# Contributing to Jarvis

Thanks for stopping by. Jarvis is a small Python voice assistant: it listens, matches a command, and answers by voice. Contributions of every size are welcome.

## Run it locally

You need Python 3, a microphone, speakers, and an internet connection.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # optional: add your WolframAlpha key
python main.py
```

## How the code is laid out

- `main.py` — the listen loop
- `speech.py` — speech recognition and text-to-speech
- `commands.py` — command routing and the answer chain (local answers, then WolframAlpha, Wikipedia, DuckDuckGo)

## Send a fix

1. Pick an open issue, or open one first if you found a bug.
2. Fork the repo and make a branch.
3. Keep the change small and focused on one issue.
4. Open a pull request and say what you changed and how you tested it. Tests that run without a microphone or network are especially welcome.

Please never commit a real API key. Keys belong in `.env`, which is gitignored.

If this project helped you, please give it a star. It helps more people find it.
