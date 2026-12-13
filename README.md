# Smart AI Prompt Generator

A colorful, accessible, full-width Generative AI dashboard built with **Python**, **Streamlit**, and the **Groq Python SDK**. It generates three distinct AI prompt variations, improves and explains prompts, supports **Interactive Deep-Dive** refinement, and persists prompt history and favorites locally in `prompt_history.json`.

## Features

- **Live Groq AI Prompt Generation**: Uses the official `groq` SDK with automatic model resolution across active Groq chat models (`resolve_groq_model`, preferring Llama chat models when enabled on the account and selecting the active Groq model otherwise) and `python-dotenv` for secure `.env` loading.
- **Three AI Prompt Variations**: Generates **Structured Guide**, **Practical & Actionable**, and **Quick-Reference Brief** versions tailored to Topic, Category (`Education`, `Coding`, `Business`), Tone, Target Audience, and Prompt Length.
- **AI Prompt Improvement & Explanation**: Enhance any generated prompt with custom improvement goals (**Improve Prompt**) or get a structured breakdown of why the prompt works (**Explain Prompt**).
- **Interactive Deep-Dive Refinement**: Iteratively refine prompts with preset or custom focus instructions (**Refine with Deep-Dive**).
- **Persistent Prompt History & Favorites**: Filter by topic/category or **Favorites only**, show the latest 6 by default with a **Show all** toggle, and **Copy**, **Favorite**, **Reuse in editor**, or **Delete** any saved prompt.
- **Light Theme SaaS Dashboard**: Soft pastel gradient backdrop, `Inter` typography, high-contrast white cards with colored top borders, and responsive layout.

## Project Structure

```text
Smart_AI_Prompt_Generator/
├── .streamlit/
│   └── config.toml       # Light theme configuration
├── .env                  # Local GROQ_API_KEY (ignored by Git)
├── .gitignore            # Protects .env, .venv, and cache files
├── app.py                # Main Streamlit dashboard
├── groq_service.py       # Groq API client, model resolution, AI features
├── styles.py             # Custom CSS design system
├── prompt_history.json   # Saved prompts and favorites
├── requirements.txt      # Python dependencies
└── README.md             # Project documentation and setup instructions
```

## How to Run

1. Ensure your `GROQ_API_KEY` is saved in `.env` inside `Smart_AI_Prompt_Generator`.
2. Start the Streamlit app:
   ```powershell
   .\.venv\Scripts\streamlit.exe run app.py
   ```
3. Open `http://localhost:8501` in your browser.
