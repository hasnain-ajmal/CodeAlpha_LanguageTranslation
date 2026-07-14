# CodeAlpha_LanguageTranslation

**Task 1 — Language Translation Tool** | CodeAlpha Artificial Intelligence Internship

A desktop application that translates text between languages through a simple graphical interface.

## Features

- Enter text and select source & target languages from dropdowns
- Translates using the free Google Translate backend (via `deep-translator`) — **no API key needed**
- Auto-detect source language
- Swap languages with one click
- Copy translation to clipboard
- Text-to-speech to hear the translation
- 16 built-in languages (English, Urdu, Hindi, Arabic, Spanish, French, etc.)

## Tech Stack

- Python 3
- Tkinter (GUI)
- deep-translator (translation API wrapper)
- pyttsx3 (text-to-speech)

## How to Run

1. Install Python 3.8+
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the app:
   ```bash
   python translator.py
   ```

> An internet connection is required for translation.

## How It Works

1. The user types text and selects languages.
2. On **Translate**, the text is sent to the Google Translate backend through `deep-translator`.
3. The translated response is displayed and can be copied or read aloud.

## Author

Hasnain Ajmal — CodeAlpha AI Intern
