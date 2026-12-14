import os
import webbrowser
from datetime import datetime
from speech import speak

import wikipedia
import wolframalpha
from ddgs import DDGS

# WolframAlpha App ID, from an environment variable, never hardcoded.
# Get a free key at https://developer.wolframalpha.com, then run:
#   export WOLFRAM_APP_ID="your-key-here"
WOLFRAM_APP_ID = os.environ.get("WOLFRAM_APP_ID", "")
client = wolframalpha.Client(WOLFRAM_APP_ID) if WOLFRAM_APP_ID else None


def process_command(command):
    """Route a voice command; return False to stop, True to continue."""
    if "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")
        
    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")
        
    elif "open github" in command:
        speak("Opening GitHub")
        webbrowser.open("https://www.github.com")

    elif "who are you" in command or "your name" in command:
        speak("I am Jarvis, your voice assistant.")

    elif "exit" in command or "quit" in command:
        speak("Goodbye Haadi!")
        return False

    else:
        response = ask_local_ai(command)
        print(f"AI Response: {response}")
        speak(response)

    return True


def ask_local_ai(prompt):
    """Answer using WolframAlpha -> Wikipedia -> DuckDuckGo"""
    prompt = prompt.lower()

    # Local simple questions
    if "time" in prompt:
        return f"The time is {datetime.now().strftime('%I:%M %p')}."
    elif "day" in prompt:
        return f"Today is {datetime.now().strftime('%A')}."
    elif "date" in prompt:
        return f"Today's date is {datetime.now().strftime('%B %d, %Y')}."

    # Try WolframAlpha
    if client:
        try:
            res = client.query(prompt)
            answer = next(res.results).text
            return answer
        except Exception:
            pass

    # Try Wikipedia
    try:
        search_results = wikipedia.search(prompt)
        if search_results:
            summary = wikipedia.summary(search_results[0], sentences=2)
            return summary
    except Exception:
        pass

    # Try DuckDuckGo
    try:
        results = DDGS().text(prompt, max_results=1, backend="duckduckgo")
        if results:
            result = results[0]
            if 'body' in result and result['body']:
                return result['body']
            elif 'snippet' in result:
                return result['snippet']
    except Exception:
        pass

    return "Sorry, I couldn't find an answer."
