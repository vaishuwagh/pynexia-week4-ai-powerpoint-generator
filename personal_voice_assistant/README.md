# Personal Voice Assistant

A Python voice assistant that listens to commands and responds using text-to-speech. It can tell the time/date, open weather searches and websites, search the web, and read short Wikipedia summaries.

## Features
- Microphone speech recognition using SpeechRecognition and Google Web Speech.
- Keyboard fallback when microphone or speech recognition is unavailable.
- Spoken responses using pyttsx3.
- Time, date, weather search, Wikipedia summary, web search, Google and YouTube commands.

## Setup
```bash
python -m pip install -r requirements.txt
python assistant.py
``

On Windows, microphone support may also require PyAudio. If installation is difficult, the program still works in typed-command mode.

## Example commands
- "What time is it?"
- "What is the date?"
- "Weather"
- "Who is Ada Lovelace?"
- "Search Python tutorials"
- "Open YouTube"
- "Stop"

## Notes
Weather and web search open a browser search page; they do not claim to provide a verified forecast. Wikipedia requires an internet connection.
