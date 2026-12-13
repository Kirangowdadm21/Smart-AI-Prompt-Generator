"""
Groq API Service for Smart AI Prompt Generator
----------------------------------------------
Manages secure GROQ_API_KEY loading from .env, dynamic model selection from
currently supported Groq models, and AI-powered prompt generation, variations,
improvement, explanation, and interactive deep-dive refinement.
"""

import json
import os
from pathlib import Path
import re

from dotenv import dotenv_values, load_dotenv
from groq import (
    APIConnectionError,
    APIStatusError,
    APITimeoutError,
    AuthenticationError,
    BadRequestError,
    Groq,
    GroqError,
    NotFoundError,
    RateLimitError,
)


ENV_FILE = Path(__file__).with_name(".env")

# Preferred chat-generation models in priority order.
# If Llama chat models are active on the account they are chosen first;
# otherwise an active Groq text-generation model is selected automatically.
PREFERRED_MODELS = [
    "llama-3.3-70b-versatile",
    "llama-3.1-8b-instant",
    "meta-llama/llama-4-scout-17b-16e-instruct",
    "qwen/qwen3.8-27b",
    "openai/gpt-oss-120b",
    "allam-2-7b",
]

NON_CHAT_KEYWORDS = ("whisper", "orpheus", "prompt-guard", "safeguard", "tts", "stt")

PLACEHOLDER_KEYS = {
    "",
    "your_groq_api_key_here",
    "your-api-key-here",
    "paste_your_key_here",
}

VARIATION_STYLES = [
    (
        "Structured Guide",
        "Organize clearly with # Role, # Objective, # Instructions, and # Guidelines.",
    ),
    (
        "Practical & Actionable",
        "Focus on hands-on execution steps, real-world scenarios, and an action checklist.",
    ),
    (
        "Quick-Reference Brief",
        "Create a crisp, high-signal prompt with an executive summary and key bullet constraints.",
    ),
]

_CACHED_MODEL_NAME: str | None = None


class GroqConfigError(Exception):
    """Raised when GROQ_API_KEY is missing or still set to a placeholder."""


class GroqServiceError(Exception):
    """Raised when a Groq API call fails or returns an empty response."""


def get_groq_api_key() -> str:
    """
    Securely load GROQ_API_KEY from .env (or environment) without ever
    exposing or logging the key value.
    """
    env_values = dotenv_values(ENV_FILE) if ENV_FILE.exists() else {}
    env_file_key = (env_values.get("GROQ_API_KEY") or "").strip()

    if env_file_key and env_file_key not in PLACEHOLDER_KEYS:
        load_dotenv(dotenv_path=ENV_FILE, override=True)
        api_key = env_file_key
    else:
        load_dotenv(dotenv_path=ENV_FILE, override=False)
        api_key = (os.getenv("GROQ_API_KEY") or "").strip()

    if not api_key or api_key in PLACEHOLDER_KEYS:
        raise GroqConfigError(
            "GROQ_API_KEY is not configured. Open .env in your project folder "
            "and set GROQ_API_KEY to your actual Groq API key."
        )

    return api_key


def is_groq_configured() -> bool:
    """Return True if a non-placeholder GROQ_API_KEY is available."""
    try:
        get_groq_api_key()
        return True
    except GroqConfigError:
        return False


def _create_client() -> Groq:
    """Create an authenticated Groq client with a safe request timeout."""
    return Groq(api_key=get_groq_api_key(), timeout=30.0)


def resolve_groq_model(client: Groq | None = None, force_refresh: bool = False) -> str:
    """
    Determine a currently supported text-generation model on the user's Groq account.
    Respects an optional GROQ_MODEL environment variable if valid and accessible.
    """
    global _CACHED_MODEL_NAME

    load_dotenv(dotenv_path=ENV_FILE, override=False)
    explicit_model = (os.getenv("GROQ_MODEL") or "").strip()
    if explicit_model:
        return explicit_model

    if _CACHED_MODEL_NAME and not force_refresh:
        return _CACHED_MODEL_NAME

    active_client = client or _create_client()
    try:
        available_ids = {
            m.id
            for m in active_client.models.list().data
            if getattr(m, "id", None)
            and not any(bad in m.id.lower() for bad in NON_CHAT_KEYWORDS)
        }
    except Exception:
        available_ids = set()

    for candidate in PREFERRED_MODELS:
        if candidate in available_ids:
            _CACHED_MODEL_NAME = candidate
            return candidate

    # Fallback: pick any available Llama chat model first, else first available chat model
    llama_candidates = sorted(mid for mid in available_ids if "llama" in mid.lower())
    if llama_candidates:
        _CACHED_MODEL_NAME = llama_candidates[0]
        return _CACHED_MODEL_NAME

    if available_ids:
        _CACHED_MODEL_NAME = sorted(available_ids)[0]
        return _CACHED_MODEL_NAME

    return "qwen/qwen3.8-27b"


def get_active_model_label() -> str:
    """Return the active Groq model ID safely for UI status display."""
    if not is_groq_configured():
        return "Not connected"
    try:
        return resolve_groq_model()
    except Exception:
        return "Groq AI"


def _call_groq_chat(
    messages: list[dict[str, str]],
    temperature: float = 0.7,
    max_tokens: int = 1200,
    json_mode: bool = False,
) -> str:
    """Execute a Groq chat completion with unified, user-friendly error handling."""
    client = _create_client()
    model_name = resolve_groq_model(client)

    kwargs: dict = {
        "model": model_name,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
    }
    if json_mode:
        kwargs["response_format"] = {"type": "json_object"}

    try:
        completion = client.chat.completions.create(**kwargs)
    except NotFoundError as exc:
        # Refresh model list once in case cached/default model changed
        fallback_model = resolve_groq_model(client, force_refresh=True)
        if fallback_model != model_name:
            kwargs["model"] = fallback_model
            try:
                completion = client.chat.completions.create(**kwargs)
            except GroqError as retry_exc:
                raise GroqServiceError(f"Groq model error: {retry_exc}") from retry_exc
        else:
            raise GroqServiceError(f"Selected Groq model is unavailable: {exc}") from exc
    except AuthenticationError as exc:
        raise GroqServiceError(
            "Authentication failed: please verify GROQ_API_KEY in your .env file."
        ) from exc
    except RateLimitError as exc:
        raise GroqServiceError(
            "Groq API rate limit reached. Please wait a few seconds and try again."
        ) from exc
    except APITimeoutError as exc:
        raise GroqServiceError(
            "Groq API request timed out. Please try again."
        ) from exc
    except APIConnectionError as exc:
        raise GroqServiceError(
            "Could not connect to Groq API. Please check your internet connection."
        ) from exc
    except BadRequestError as exc:
        raise GroqServiceError(f"Groq API rejected the request: {exc}") from exc
    except APIStatusError as exc:
        raise GroqServiceError(f"Groq API returned HTTP {exc.status_code}.") from exc
    except GroqError as exc:
        raise GroqServiceError(f"Groq SDK error: {exc}") from exc

    choices = getattr(completion, "choices", None) or []
    content = getattr(choices[0].message, "content", None) if choices else None
    if not content or not content.strip():
        raise GroqServiceError("Groq API returned an empty response. Please try again.")

    return content.strip()


def test_api_connection() -> tuple[bool, str]:
    """Verify the Groq API key and active model with a minimal live request."""
    try:
        client = _create_client()
        model_name = resolve_groq_model(client, force_refresh=True)
        reply = _call_groq_chat(
            messages=[{"role": "user", "content": "Reply with exactly: OK"}],
            temperature=0.0,
            max_tokens=20,
        )
        return True, f"Connected to Groq ({model_name}): {reply}"
    except (GroqConfigError, GroqServiceError) as exc:
        return False, str(exc)


def _length_rules(length: str) -> tuple[str, int]:
    """Return strict length guidance text and token budget for a length option."""
    mapping = {
        "Short": (
            "BRIEF & DIRECT: strictly 50-90 words per prompt. Use 3-5 crisp lines or bullets; no lengthy paragraphs.",
            950,
        ),
        "Medium": (
            "BALANCED: 130-220 words per prompt. Include a clear role, objective, 3-4 structured instructions, and output format.",
            1700,
        ),
        "Detailed": (
            "COMPREHENSIVE & IN-DEPTH: 300-460 words per prompt. Include explicit # Role, # Objective, # Context, "
            "# Step-by-Step Instructions, # Concrete Examples, # Constraints & Edge Cases, and # Expected Output Format.",
            3200,
        ),
    }
    return mapping.get(length, mapping["Medium"])


def generate_ai_prompt(
    topic: str,
    category: str,
    tone: str,
    audience: str,
    length: str,
    variation_style: str = "Structured Guide",
) -> str:
    """Generate a single tailored AI prompt using Groq."""
    cleaned_topic = topic.strip()
    if not cleaned_topic:
        raise ValueError("Topic cannot be empty.")

    length_desc, _ = _length_rules(length)
    style_desc = dict(VARIATION_STYLES).get(
        variation_style,
        "Organize clearly with # Role, # Objective, # Instructions, and # Guidelines.",
    )

    system_msg = (
        "You are an expert prompt engineer. Write a clean, ready-to-paste Markdown AI prompt "
        "that a user can send to an AI assistant. Output ONLY the prompt itself with no intro or outro."
    )
    user_msg = (
        f"Create one ready-to-use AI prompt with these exact settings:\n"
        f"- Topic: {cleaned_topic}\n"
        f"- Category: {category}\n"
        f"- Tone: {tone}\n"
        f"- Target Audience: {audience}\n"
        f"- Length: {length} ({length_desc})\n"
        f"- Style: {variation_style} — {style_desc}\n"
    )
    return _call_groq_chat(
        messages=[
            {"role": "system", "content": system_msg},
            {"role": "user", "content": user_msg},
        ],
        temperature=0.7,
        max_tokens=1200,
    )


def _parse_variations_json(raw_text: str) -> list[dict[str, str]]:
    """Extract 3 variation dictionaries cleanly from JSON model output."""
    cleaned = raw_text.strip()
    if cleaned.startswith("```"):
        cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", cleaned, flags=re.S).strip()

    data = json.loads(cleaned)
    raw_list = data.get("variations") if isinstance(data, dict) else data
    if not isinstance(raw_list, list) or len(raw_list) < 3:
        raise ValueError("Expected at least 3 prompt variations in JSON.")

    results: list[dict[str, str]] = []
    for idx, (default_title, _) in enumerate(VARIATION_STYLES):
        item = raw_list[idx] if idx < len(raw_list) else {}
        prompt_text = str(item.get("prompt", "")).strip()
        if not prompt_text:
            raise ValueError("Empty prompt text in variation item.")
        title = str(item.get("title") or default_title).strip() or default_title
        results.append({"title": title, "prompt": prompt_text})
    return results


def generate_ai_prompt_variations(
    topic: str,
    category: str,
    tone: str,
    audience: str,
    length: str,
) -> list[dict[str, str]]:
    """
    Generate three genuinely distinct AI prompt variations using Groq for the
    given topic, category, tone, target audience, and prompt length.
    """
    cleaned_topic = topic.strip()
    if not cleaned_topic:
        raise ValueError("Topic cannot be empty.")

    length_desc, max_tokens = _length_rules(length)
    system_msg = (
        "You are an expert prompt engineer. Return ONLY valid JSON with a single top-level key "
        "'variations' containing a list of 3 objects, each with keys 'title' and 'prompt'. "
        "Each 'prompt' must be a complete, ready-to-paste Markdown prompt (using # headings or bullet points) "
        "tailored to the user's Topic, Category, Tone, Target Audience, and Length."
    )
    user_msg = (
        f"Generate 3 distinct AI prompt variations for these settings:\n"
        f"- Topic: {cleaned_topic}\n"
        f"- Category: {category}\n"
        f"- Tone: {tone}\n"
        f"- Target Audience: {audience}\n"
        f"- Length: {length} ({length_desc})\n\n"
        f"Use these 3 variation styles:\n"
        f"1. Title: 'Structured Guide' — {VARIATION_STYLES[0][1]}\n"
        f"2. Title: 'Practical & Actionable' — {VARIATION_STYLES[1][1]}\n"
        f"3. Title: 'Quick-Reference Brief' — {VARIATION_STYLES[2][1]}\n"
    )

    try:
        raw = _call_groq_chat(
            messages=[
                {"role": "system", "content": system_msg},
                {"role": "user", "content": user_msg},
            ],
            temperature=0.75,
            max_tokens=max_tokens,
            json_mode=True,
        )
        return _parse_variations_json(raw)
    except (json.JSONDecodeError, ValueError):
        # Safe fallback: generate each of the 3 distinct styles individually
        return [
            {
                "title": title,
                "prompt": generate_ai_prompt(
                    cleaned_topic, category, tone, audience, length, variation_style=title
                ),
            }
            for title, _ in VARIATION_STYLES
        ]


def improve_ai_prompt(
    current_prompt: str,
    improvement_goal: str,
    category: str,
    tone: str,
    audience: str,
    length: str,
) -> str:
    """Upgrade an existing prompt for clarity, specificity, and constraint quality."""
    if not current_prompt.strip():
        raise ValueError("No prompt available to improve.")

    goal_text = improvement_goal.strip() or (
        "Improve clarity, specificity, structure, and practical usefulness using prompt-engineering best practices."
    )
    length_desc, max_tokens = _length_rules(length)

    system_msg = (
        "You are a senior prompt engineer. Improve the provided AI prompt while preserving its original meaning "
        "and purpose. Make it clearer, more structured, more actionable, and aligned with the requested settings. "
        "Output ONLY the improved Markdown prompt with no preamble."
    )
    user_msg = (
        f"Improvement instruction: {goal_text}\n"
        f"Target settings: Category={category}, Tone={tone}, Audience={audience}, Length={length} ({length_desc})\n\n"
        f"Original prompt to improve:\n{current_prompt}"
    )
    return _call_groq_chat(
        messages=[
            {"role": "system", "content": system_msg},
            {"role": "user", "content": user_msg},
        ],
        temperature=0.6,
        max_tokens=max(1200, max_tokens // 2),
    )


def explain_ai_prompt(
    current_prompt: str,
    category: str,
    audience: str,
) -> str:
    """Explain the selected prompt in simple language across 6 clear sections."""
    if not current_prompt.strip():
        raise ValueError("No prompt available to explain.")

    system_msg = (
        "You are a helpful prompt-engineering coach. Explain the given prompt in simple, beginner-friendly "
        "Markdown using these exact 6 short bullet points:\n"
        "- **Role**: What role is assigned to the AI?\n"
        "- **Task**: What should the AI perform?\n"
        "- **Audience**: Who is the intended audience?\n"
        "- **Instructions**: What should the AI include?\n"
        "- **Output**: What type of response is expected?\n"
        "- **Effectiveness**: Why is this prompt useful?"
    )
    user_msg = (
        f"Context: Category={category}, Target Audience={audience}\n\n"
        f"Prompt to explain:\n{current_prompt}"
    )
    return _call_groq_chat(
        messages=[
            {"role": "system", "content": system_msg},
            {"role": "user", "content": user_msg},
        ],
        temperature=0.45,
        max_tokens=700,
    )


def refine_prompt_deep_dive(
    current_prompt: str,
    refinement_focus: str,
    topic: str,
    category: str,
    tone: str,
    audience: str,
    length: str,
    optional_angle: str = "",
) -> tuple[str, str]:
    """
    Perform an Interactive Deep-Dive refinement on the active prompt using both
    refinement_focus and optional_angle (when provided).
    Returns (refined_prompt, summary_of_changes).
    """
    if not current_prompt.strip():
        raise ValueError("No prompt available to refine.")

    focus = refinement_focus.strip() or "Improve clarity and structure."
    angle = optional_angle.strip()
    combined_instruction = f"{focus} Additional instruction: {angle}" if angle else focus
    length_desc, max_tokens = _length_rules(length)

    system_msg = (
        "You are an expert prompt engineering mentor running an Interactive Deep-Dive refinement. "
        "Refine the existing prompt while strictly preserving its original topic and purpose. "
        "Return ONLY valid JSON with two string keys: 'refined_prompt' (the updated ready-to-paste Markdown prompt) "
        "and 'refinement_summary' (2-3 crisp bullet points explaining what was enhanced)."
    )
    user_msg = (
        f"Topic: {topic}\n"
        f"Settings: Category={category}, Tone={tone}, Target Audience={audience}, Length={length} ({length_desc})\n"
        f"Refinement Focus: {focus}\n"
        f"Optional Angle: {angle or 'None provided'}\n\n"
        f"Current prompt to refine (preserve its core purpose):\n{current_prompt}"
    )

    try:
        raw = _call_groq_chat(
            messages=[
                {"role": "system", "content": system_msg},
                {"role": "user", "content": user_msg},
            ],
            temperature=0.6,
            max_tokens=max(1400, max_tokens // 2),
            json_mode=True,
        )
        cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw.strip(), flags=re.S).strip()
        data = json.loads(cleaned)
        refined_prompt = str(data.get("refined_prompt", "")).strip()
        summary = str(data.get("refinement_summary", "")).strip()
        if refined_prompt:
            return refined_prompt, summary or f"Refined prompt with focus: {combined_instruction}"
    except (json.JSONDecodeError, ValueError):
        pass

    refined = improve_ai_prompt(current_prompt, combined_instruction, category, tone, audience, length)
    return refined, f"Refined prompt with focus: {combined_instruction}"
