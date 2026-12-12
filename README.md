# Jarvis-AI-Agent

A Python voice assistant. It listens on your microphone, answers by voice, and speaks the answer back.

## What it actually does

- Says hello, then listens in a loop (`main.py`)
- Speech to text with Google Speech Recognition, text to speech with pyttsx3 (`speech.py`)
- Commands that work today:
  - `open google` — opens google.com
  - `open youtube` — opens youtube.com
  - `open github` — opens github.com
  - `who are you` / `your name` — introduces itself
  - `exit` / `quit` — says goodbye and stops
  - `time`, `day`, `date` — answered locally
  - Anything else — WolframAlpha, then Wikipedia, then DuckDuckGo (`commands.py`)
- It does **not** do music, reminders, screenshots, shutdown, weather, or jokes. Those were listed in the old README, they are not in the code.

## Run it

```bash
pip install -r requirements.txt
python main.py
```

You need a microphone, speakers, and internet. On Linux you may also need PortAudio for PyAudio (`sudo apt install portaudio19-dev`).

## API key

`commands.py` reads the WolframAlpha key from an environment variable, it is not stored in the code:

```bash
export WOLFRAM_APP_ID="your-key-here"
```

Get a free key at https://developer.wolframalpha.com. Without a key, WolframAlpha is skipped and Wikipedia / DuckDuckGo still answer.

## Files

- `main.py` — greeting, listen loop
- `speech.py` — `recognize_speech()`, `speak()`
- `commands.py` — `process_command()`, `ask_local_ai()`
- `requirements.txt` — the packages the code actually imports

## 🤝 Contributing

Issues and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for setup steps and how to send a fix. Good starter work: tests for the local answers, clearer error messages, new simple commands.

If this project helped you, please give it a star. It helps more people find it.
