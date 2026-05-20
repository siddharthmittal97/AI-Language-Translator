# AI Language Translator

A simple command-line language translator powered by Groq's LLM API (llama-3.3-70b-versatile).

## Features

- Translate text between any two languages
- Powered by `llama-3.3-70b-versatile` — accurate for multilingual translation
- Runs in your terminal with simple prompts

## Requirements

- Python 3.8+
- A [Groq API key](https://console.groq.com/)

## Installation

```bash
pip install groq
```

## Setup

Set your Groq API key as an environment variable:

**Windows (PowerShell):**
```powershell
$env:GROQ_API_KEY = "your_api_key_here"
```

**Mac/Linux:**
```bash
export GROQ_API_KEY="your_api_key_here"
```

## Usage

```bash
python translator.py
```

Then follow the prompts:

```
Share text pls that you want to translate: AI is easy to learn
Enter the language you want to translate from: English
Enter the language you want to translate to: Hindi

Translated Text:

AI सीखना आसान है
```

## How It Works

1. You enter the text, source language, and target language
2. The script sends a structured prompt to Groq's API
3. The model returns only the translated text — no extra explanation
