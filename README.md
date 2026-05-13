# End-To-End Conversational ChatBot with LangChain

A simple student-friendly chatbot project built with Streamlit, LangChain, and Groq.

The app lets a user enter a Groq API key, choose a free Groq model, and chat with an AI assistant in the browser.

## Features

- Simple Streamlit web interface
- Groq model selection from the sidebar
- LangChain prompt and output parser
- Streaming AI response
- Chat history using Streamlit session state
- Example questions shown before the first message
- Clear chat button

## Project Structure

```text
.
|-- app.py
|-- main.py
|-- .streamlit/
|   |-- config.toml
|   |-- secrets.toml.example
|-- notebook/
|   |-- chatbot.py
|-- requirements.txt
|-- pyproject.toml
|-- runtime.txt
|-- README.md
```

## Requirements

- Python 3.10 or higher
- Groq API key

Get a free Groq API key from:

```text
https://console.groq.com
```

## Setup

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\activate
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

## Environment Variable

Create a `.env` file if you want to store your API key locally:

```env
GROQ_API_KEY="your_groq_api_key_here"
```

The Streamlit app also asks for the API key in the sidebar, so you can paste it directly in the app while testing.

For Streamlit Community Cloud, add this in **App settings > Secrets**:

```toml
GROQ_API_KEY = "your_groq_api_key_here"
```

## Run The App

Use this command from the project folder:

```powershell
.\.venv\Scripts\streamlit.exe run app.py
```

If your virtual environment is already activated, you can run:

```powershell
streamlit run app.py
```

Then open the local URL shown in the terminal, usually:

```text
http://localhost:8501
```

## Groq Models Used

The app includes these chat/text models:

```text
llama-3.1-8b-instant
llama-3.3-70b-versatile
meta-llama/llama-4-scout-17b-16e-instruct
qwen/qwen3-32b
openai/gpt-oss-20b
openai/gpt-oss-120b
allam-2-7b
groq/compound-mini
groq/compound
```

## Important Notes

- Do not upload your real `.env` file to GitHub.
- Do not upload `.streamlit/secrets.toml` to GitHub.
- Keep your Groq API key secret.
- If your API key is exposed, delete it from Groq Console and create a new one.

## Streamlit Deployment

When creating the app on Streamlit Community Cloud:

```text
Repository: your GitHub repository
Branch: main
Main file path: app.py
Python version: 3.10
```

This repository includes the required deployment files:

```text
app.py
requirements.txt
runtime.txt
.streamlit/config.toml
.streamlit/secrets.toml.example
```

## Main App File

The main chatbot app is here:

```text
app.py
```

