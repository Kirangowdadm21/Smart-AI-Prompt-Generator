"""
Smart AI Prompt Generator
-------------------------
Polished, light, colourful, vertically stacked Streamlit dashboard that
generates three AI prompt variations, improves and explains prompts, supports
Interactive Deep-Dive refinement, and persists prompt history & favorites.
"""

from datetime import datetime
import html
import json
from pathlib import Path
import uuid
import streamlit as st

from groq_service import (
    GroqConfigError,
    GroqServiceError,
    explain_ai_prompt,
    generate_ai_prompt_variations,
    get_active_model_label,
    improve_ai_prompt,
    is_groq_configured,
    refine_prompt_deep_dive,
)
from styles import CUSTOM_CSS


# -----------------------------------------------------------------------------
# 1. Configuration & Options
# -----------------------------------------------------------------------------
CATEGORIES = ["Education", "Coding", "Business"]
TONES = ["Simple", "Professional", "Creative", "Friendly"]
AUDIENCES = ["Student", "Teacher", "Developer", "Beginner", "Business Owner"]
LENGTHS = ["Short", "Medium", "Detailed"]

EXAMPLE_TOPICS = [
    ("chip_ml", "Machine learning basics"),
    ("chip_api", "REST API in Python"),
    ("chip_saas", "SaaS launch strategy"),
]

DEEP_DIVE_PRESETS = [
    "Make it step-by-step interactive.",
    "Add real-world examples.",
    "Make it beginner-friendly.",
    "Include practical exercises.",
    "Add code examples.",
    "Make it more professional.",
    "Improve clarity and structure.",
]

HISTORY_FILE = Path(__file__).with_name("prompt_history.json")
STATS_FILE = Path(__file__).with_name("app_stats.json")
MAX_HISTORY_ITEMS = 50

CATEGORY_CAPTIONS = [
    "Lessons, analogies and quizzes",
    "Architecture, code and tests",
    "Strategy, roadmaps and KPIs",
]

CATEGORY_PREFIX = {
    "Education": "edu",
    "Coding": "cod",
    "Business": "bus",
}


# -----------------------------------------------------------------------------
# 2. Persistent History & Favorites Helpers (prompt_history.json)
# -----------------------------------------------------------------------------
def load_history() -> list[dict]:
    """Read saved prompts from prompt_history.json safely."""
    if not HISTORY_FILE.exists():
        return []
    try:
        data = json.loads(HISTORY_FILE.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except (OSError, json.JSONDecodeError):
        return []


def save_history(history_items: list[dict]) -> None:
    """Persist the prompt history list to prompt_history.json."""
    trimmed = history_items[:MAX_HISTORY_ITEMS]
    HISTORY_FILE.write_text(
        json.dumps(trimmed, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )


def add_history_entry(
    topic: str,
    category: str,
    tone: str,
    audience: str,
    length: str,
    variations: list[dict[str, str]],
    active_prompt: str,
) -> list[dict]:
    """Prepend a newly generated prompt record and save it to JSON."""
    entry = {
        "id": str(uuid.uuid4())[:8],
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "topic": topic.strip(),
        "category": category,
        "tone": tone,
        "audience": audience,
        "length": length,
        "favorite": False,
        "prompt": active_prompt,
        "variations": variations,
    }
    history = load_history()
    history.insert(0, entry)
    history = history[:MAX_HISTORY_ITEMS]
    save_history(history)
    return history


def delete_history_entry(entry_id: str) -> None:
    """Remove a single entry from prompt_history.json by its id."""
    updated = [item for item in load_history() if item.get("id") != entry_id]
    save_history(updated)
    st.session_state.history = updated


def toggle_favorite_entry(entry_id: str) -> None:
    """Toggle the favorite flag on a saved history entry."""
    history = load_history()
    for item in history:
        if item.get("id") == entry_id:
            item["favorite"] = not bool(item.get("favorite", False))
            break
    save_history(history)
    st.session_state.history = history


def extract_entry_prompt(entry: dict) -> str:
    """Return the primary prompt text from a history entry."""
    if entry.get("prompt"):
        return entry["prompt"]
    variations = entry.get("variations") or []
    if variations:
        return variations[0].get("prompt", "")
    return ""


def load_stats() -> dict[str, int]:
    """Load persisted generation/improvement/refinement counts safely."""
    history_count = len(load_history())
    defaults = {
        "prompts_generated": history_count,
        "prompts_improved": 0,
        "prompts_refined": 0,
    }
    if not STATS_FILE.exists():
        return defaults
    try:
        data = json.loads(STATS_FILE.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            return defaults
        return {
            "prompts_generated": max(history_count, int(data.get("prompts_generated", history_count))),
            "prompts_improved": max(0, int(data.get("prompts_improved", 0))),
            "prompts_refined": max(0, int(data.get("prompts_refined", 0))),
        }
    except (OSError, ValueError, TypeError, json.JSONDecodeError):
        return defaults


def increment_stat(stat_key: str) -> None:
    """Increment a persistent metric counter only after a successful AI operation."""
    stats = load_stats()
    stats[stat_key] = stats.get(stat_key, 0) + 1
    STATS_FILE.write_text(json.dumps(stats, indent=2), encoding="utf-8")
    st.session_state.app_stats = stats


def _clean_ui_error(message: str) -> str:
    """Strip internal provider/model names from user-facing error messages."""
    cleaned = message.replace("GROQ_API_KEY", "API key").replace("Groq ", "AI ")
    return cleaned


# -----------------------------------------------------------------------------
# 3. Clipboard Helper & Session Callbacks
# -----------------------------------------------------------------------------
def render_copy_button(prompt_text: str, button_label: str = "Copy", style_variant: str = "primary") -> None:
    """Render an accessible client-side Copy button that copies prompt_text to clipboard."""
    safe_js_text = (
        json.dumps(prompt_text)
        .replace("<", "\\u003c")
        .replace(">", "\\u003e")
        .replace("&", "\\u0026")
    )
    safe_label = html.escape(button_label)

    if style_variant == "history":
        bg = "#ede9fe"
        hover_bg = "#ddd6fe"
        text_color = "#4338ca"
        border = "1px solid #c4b5fd"
        height_px = "40px"
        iframe_h = 44
    else:
        bg = "#4338ca"
        hover_bg = "#3730a3"
        text_color = "#ffffff"
        border = "none"
        height_px = "44px"
        iframe_h = 48

    button_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            html, body {{
                margin: 0;
                padding: 0;
                background: transparent;
                font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
            }}
            .copy-btn {{
                width: 100%;
                min-height: {height_px};
                background: {bg};
                color: {text_color};
                border: {border};
                border-radius: 10px;
                font-size: 14px;
                font-weight: 700;
                cursor: pointer;
                padding: 8px 14px;
                transition: transform 0.12s ease, background 0.15s ease;
            }}
            .copy-btn:hover {{
                background: {hover_bg};
                transform: translateY(-1px);
            }}
            .copy-btn:focus-visible {{
                outline: 2.5px solid #4338ca;
                outline-offset: 2px;
            }}
            .copy-btn.copied {{
                background: #0d9488 !important;
                color: #ffffff !important;
                border: none !important;
            }}
        </style>
    </head>
    <body>
        <button id="copyBtn" class="copy-btn" onclick="copyText()">{safe_label}</button>
        <script>
            const content = {safe_js_text};
            function markCopied() {{
                const btn = document.getElementById("copyBtn");
                btn.textContent = "Copied!";
                btn.classList.add("copied");
                setTimeout(() => {{
                    btn.textContent = "{safe_label}";
                    btn.classList.remove("copied");
                }}, 1800);
            }}
            function fallbackCopy(txt) {{
                const ta = document.createElement("textarea");
                ta.value = txt;
                ta.style.position = "fixed";
                ta.style.left = "-9999px";
                document.body.appendChild(ta);
                ta.select();
                try {{ document.execCommand("copy"); markCopied(); }} catch (e) {{}}
                document.body.removeChild(ta);
            }}
            function copyText() {{
                if (navigator.clipboard && navigator.clipboard.writeText) {{
                    navigator.clipboard.writeText(content).then(markCopied).catch(() => fallbackCopy(content));
                }} else {{
                    fallbackCopy(content);
                }}
            }}
        </script>
    </body>
    </html>
    """
    if hasattr(st, "iframe"):
        st.iframe(button_html, height=iframe_h)
    else:
        import streamlit.components.v1 as components
        components.html(button_html, height=iframe_h)


def set_topic_example(example_text: str) -> None:
    """Populate the topic input box when an example chip is clicked."""
    st.session_state.topic_input = example_text


def select_variation(index: int) -> None:
    """Switch the active variation displayed in the output card without losing originals."""
    variations = st.session_state.generated_variations
    if 0 <= index < len(variations):
        st.session_state.variation_index = index
        st.session_state.generated_prompt = variations[index]["prompt"]
        st.session_state.output_meta["style"] = variations[index]["title"]
        st.session_state.output_meta["stage"] = "Original"
        st.session_state.prompt_explanation = ""
        st.session_state.deep_dive_summary = ""
        st.session_state.save_notice = ""


def restore_original_prompt() -> None:
    """Restore the unedited original prompt for the active variation."""
    idx = st.session_state.variation_index
    variations = st.session_state.generated_variations
    if 0 <= idx < len(variations):
        st.session_state.generated_prompt = variations[idx]["prompt"]
        st.session_state.output_meta["stage"] = "Original"
        st.session_state.deep_dive_summary = ""
        st.session_state.save_notice = "Restored original prompt variation."


def reuse_history_entry(entry: dict) -> None:
    """Load a saved history entry back into the form and output panel."""
    st.session_state.topic_input = entry.get("topic", "")
    st.session_state.category_input = entry.get("category", "Education")
    st.session_state.tone_input = entry.get("tone", "Simple")
    st.session_state.audience_input = entry.get("audience", "Beginner")
    st.session_state.length_input = entry.get("length", "Medium")

    variations = entry.get("variations") or []
    primary_prompt = extract_entry_prompt(entry)
    if not variations and primary_prompt:
        variations = [{"title": "Saved Prompt", "prompt": primary_prompt}]

    st.session_state.generated_variations = variations
    st.session_state.variation_index = 0
    st.session_state.generated_prompt = primary_prompt
    st.session_state.prompt_explanation = ""
    st.session_state.deep_dive_summary = ""
    st.session_state.save_notice = ""
    st.session_state.output_meta = {
        "topic": st.session_state.topic_input,
        "category": st.session_state.category_input,
        "tone": st.session_state.tone_input,
        "audience": st.session_state.audience_input,
        "length": st.session_state.length_input,
        "style": variations[0]["title"] if variations else "Saved Prompt",
        "stage": "Original",
        "model": "Saved History",
    }


def initialize_session_state() -> None:
    """Initialize Streamlit session state values cleanly."""
    defaults = {
        "topic_input": "",
        "category_input": "Education",
        "tone_input": "Simple",
        "audience_input": "Beginner",
        "length_input": "Medium",
        "generated_variations": [],
        "variation_index": 0,
        "generated_prompt": "",
        "output_meta": {},
        "prompt_explanation": "",
        "deep_dive_summary": "",
        "improvement_goal": "",
        "deep_dive_preset": DEEP_DIVE_PRESETS[0],
        "deep_dive_custom": "",
        "history": load_history(),
        "app_stats": load_stats(),
        "history_search": "",
        "favorites_only": False,
        "show_all_history": False,
        "save_notice": "",
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


# -----------------------------------------------------------------------------
# 4. Modular UI Render Functions (Vertically Stacked)
# -----------------------------------------------------------------------------
def render_header() -> None:
    """HEADER SECTION: Purple-to-pink gradient with AI robot icon on the left."""
    robot_svg = (
        '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
        '<rect x="3" y="8" width="18" height="11" rx="3"/>'
        '<path d="M12 8V4M9 4h6"/>'
        '<circle cx="9" cy="13.5" r="1.3" fill="#ffffff"/>'
        '<circle cx="15" cy="13.5" r="1.3" fill="#ffffff"/>'
        '<path d="M9 16.5h6"/>'
        '</svg>'
    )
    st.markdown(
        f"""
        <div class="hero-banner">
            <div class="hero-icon-box">{robot_svg}</div>
            <div>
                <h1 class="hero-title">Smart AI Prompt Generator</h1>
                <p class="hero-subtitle">
                    Create, improve, explain and refine prompts, tailored by category, tone, audience and length.
                </p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_stats() -> None:
    """STATISTICS CARDS: Four horizontal cards with colored top + white description."""
    history_data = load_history()
    st.session_state.history = history_data
    stats_data = load_stats()
    st.session_state.app_stats = stats_data

    icon_sparkles = '<svg class="stat-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9L12 3z"/><path d="M19 3v4M21 5h-4"/></svg>'
    icon_bookmark = '<svg class="stat-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 3h12a1 1 0 0 1 1 1v17l-7-4-7 4V4a1 1 0 0 1 1-1z"/></svg>'
    icon_wand = '<svg class="stat-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M15 4V2M15 16v-2M8 9h2M20 9h2M17.8 11.8L19 13M17.8 6.2L19 5M3 21l9-9M12.2 6.2L11 5"/></svg>'
    icon_refresh = '<svg class="stat-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="23 4 23 10 17 10"/><polyline points="1 20 1 14 7 14"/><path d="M3.51 9a9 9 0 0 1 14.85-3.36L23 10M1 14l4.64 4.36A9 9 0 0 0 20.49 15"/></svg>'

    with st.container(key="stats_row"):
        c1, c2, c3, c4 = st.columns(4, gap="medium")
        stats = [
            (c1, "stat-purple", icon_sparkles, str(stats_data["prompts_generated"]), "Prompts Generated", "Total prompts created"),
            (c2, "stat-pink", icon_bookmark, str(len(history_data)), "Saved Prompts", "Prompts saved in history"),
            (c3, "stat-green", icon_wand, str(stats_data["prompts_improved"]), "Prompts Improved", "AI-enhanced prompts"),
            (c4, "stat-orange", icon_refresh, str(stats_data["prompts_refined"]), "Prompts Refined", "Deep-dive refinements"),
        ]
        for col, css_class, icon_svg, value, label, desc in stats:
            with col:
                st.markdown(
                    f"""
                    <div class="stat-card">
                        <div class="stat-top {css_class}">
                            {icon_svg}
                            <div>
                                <div class="stat-value">{html.escape(value)}</div>
                                <div class="stat-label">{html.escape(label)}</div>
                            </div>
                        </div>
                        <div class="stat-desc">{html.escape(desc)}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )


def render_form() -> None:
    """ROW 3: Lavender 'Create your prompt' card with indigo top strip."""
    with st.container(border=True, key="create_card"):
        st.markdown(
            """
            <div class="sec-header">
                <div class="sec-title-wrap">
                    <span class="step-badge badge-indigo">1</span>
                    <h2 class="sec-title title-indigo">Create your prompt</h2>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Topic input + 3 quick-topic chips
        st.markdown('<div class="field-label">Topic</div>', unsafe_allow_html=True)
        topic = st.text_input(
            label="Topic",
            key="topic_input",
            placeholder="Enter any topic (e.g., Machine learning basics, REST API in Python)",
            label_visibility="collapsed",
        )

        with st.container(horizontal=True, gap="small"):
            for chip_key, example_text in EXAMPLE_TOPICS:
                st.button(
                    example_text,
                    key=chip_key,
                    width="content",
                    on_click=set_topic_example,
                    args=(example_text,),
                )

        # Category: 3 tall selectable cards in one row
        st.markdown('<div class="field-label">Category</div>', unsafe_allow_html=True)
        category = st.radio(
            label="Category",
            options=CATEGORIES,
            captions=CATEGORY_CAPTIONS,
            key="category_input",
            horizontal=True,
            label_visibility="collapsed",
            width="stretch",
        )

        # Tone, Audience, Length selects in 3 equal columns
        col_tone, col_aud, col_len = st.columns(3, gap="medium")
        with col_tone:
            tone = st.selectbox("Tone", options=TONES, key="tone_input")
        with col_aud:
            audience = st.selectbox("Audience", options=AUDIENCES, key="audience_input")
        with col_len:
            length = st.selectbox("Length", options=LENGTHS, key="length_input")

        if not is_groq_configured():
            st.warning("API key is not configured in `.env`. Add your key to generate AI prompts.")

        generate_clicked = st.button("Generate prompt", key="generate_btn", width="stretch")

        if generate_clicked:
            if not topic.strip():
                st.warning("Please enter a topic before generating a prompt.")
            else:
                try:
                    with st.spinner("Generating 3 AI prompt variations..."):
                        variations = generate_ai_prompt_variations(
                            topic=topic,
                            category=category,
                            tone=tone,
                            audience=audience,
                            length=length,
                        )
                    active_prompt = variations[0]["prompt"]
                    model_label = get_active_model_label()

                    st.session_state.generated_variations = variations
                    st.session_state.variation_index = 0
                    st.session_state.generated_prompt = active_prompt
                    st.session_state.prompt_explanation = ""
                    st.session_state.deep_dive_summary = ""
                    st.session_state.save_notice = ""
                    st.session_state.output_meta = {
                        "topic": topic.strip(),
                        "category": category,
                        "tone": tone,
                        "audience": audience,
                        "length": length,
                        "style": variations[0]["title"],
                        "stage": "Original",
                        "model": model_label,
                    }
                    increment_stat("prompts_generated")
                    st.session_state.history = add_history_entry(
                        topic=topic,
                        category=category,
                        tone=tone,
                        audience=audience,
                        length=length,
                        variations=variations,
                        active_prompt=active_prompt,
                    )
                    st.rerun()
                except (GroqConfigError, GroqServiceError, ValueError) as exc:
                    st.error(_clean_ui_error(str(exc)))


def render_output() -> None:
    """ROW 4: Mint 'Generated prompt' card with teal top strip."""
    with st.container(border=True, key="output_card"):
        meta = st.session_state.output_meta
        cat = meta.get("category", "Education")
        cat_pill_class = f"pill-{CATEGORY_PREFIX.get(cat, 'edu')}"
        tone = meta.get("tone", "Simple")
        audience = meta.get("audience", "Beginner")
        length = meta.get("length", "Medium")
        stage = meta.get("stage", "Original")
        stage_pill_class = (
            "pill-stage-imp" if stage == "Improved"
            else ("pill-stage-ref" if stage == "Refined" else "pill-stage-orig")
        )

        pills_html = ""
        if st.session_state.generated_prompt:
            pills_html = (
                f'<div class="pill-row">'
                f'<span class="tag-pill {cat_pill_class}">{html.escape(cat)}</span>'
                f'<span class="tag-pill pill-pink">{html.escape(tone)}</span>'
                f'<span class="tag-pill pill-peach">{html.escape(audience)}</span>'
                f'<span class="tag-pill pill-lavender">{html.escape(length)}</span>'
                f'<span class="tag-pill {stage_pill_class}">{html.escape(stage)}</span>'
                f'</div>'
            )

        st.markdown(
            f"""
            <div class="sec-header">
                <div class="sec-title-wrap">
                    <span class="step-badge badge-teal">2</span>
                    <h2 class="sec-title title-teal">Generated prompt</h2>
                </div>
                {pills_html}
            </div>
            """,
            unsafe_allow_html=True,
        )

        if not st.session_state.generated_prompt:
            st.markdown(
                """
                <div class="empty-state">
                    <svg class="empty-state-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M15 4V2M15 16v-2M8 9h2M20 9h2M17.8 11.8L19 13M17.8 6.2L19 5M3 21l9-9M12.2 6.2L11 5"/>
                    </svg>
                    <div class="empty-state-title">Ready to craft your AI prompt</div>
                    <p class="empty-state-text">
                        Enter a topic or click a quick-topic chip above, choose your category and style options, then click <strong>Generate prompt</strong>.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            return

        # Variant tabs as a mint segmented control
        variations = st.session_state.generated_variations
        if len(variations) > 1:
            with st.container(key="variant_tabs_shell"):
                var_cols = st.columns(len(variations), gap="small")
                for idx, (col, var) in enumerate(zip(var_cols, variations)):
                    is_active = idx == st.session_state.variation_index
                    btn_key = f"var_btn_active_{idx}" if is_active else f"var_btn_{idx}"
                    with col:
                        st.button(
                            f"{idx + 1}. {var['title']}",
                            key=btn_key,
                            width="stretch",
                            on_click=select_variation,
                            args=(idx,),
                        )

        # Prompt text in white 12px-radius box rendering Markdown properly (no literal **)
        with st.container(key="prompt_output_box"):
            st.markdown(st.session_state.generated_prompt)

        if stage in ("Improved", "Refined") and st.session_state.generated_variations:
            st.button(
                "Restore original variation",
                key="restore_btn",
                on_click=restore_original_prompt,
            )

        # 3 equal action buttons: Copy (indigo), Regenerate (lavender), Save (white + teal)
        b1, b2, b3 = st.columns(3, gap="small")
        with b1:
            render_copy_button(st.session_state.generated_prompt, button_label="Copy")
        with b2:
            if st.button("Regenerate", key="regenerate_btn", width="stretch"):
                latest_topic = st.session_state.topic_input.strip() or meta.get("topic", "")
                latest_cat = st.session_state.category_input
                latest_tone = st.session_state.tone_input
                latest_audience = st.session_state.audience_input
                latest_length = st.session_state.length_input
                if not latest_topic:
                    st.warning("Please enter a topic before regenerating a prompt.")
                else:
                    try:
                        with st.spinner("Regenerating 3 AI variations..."):
                            new_variations = generate_ai_prompt_variations(
                                topic=latest_topic,
                                category=latest_cat,
                                tone=latest_tone,
                                audience=latest_audience,
                                length=latest_length,
                            )
                        increment_stat("prompts_generated")
                        st.session_state.generated_variations = new_variations
                        st.session_state.variation_index = 0
                        st.session_state.generated_prompt = new_variations[0]["prompt"]
                        st.session_state.output_meta = {
                            "topic": latest_topic,
                            "category": latest_cat,
                            "tone": latest_tone,
                            "audience": latest_audience,
                            "length": latest_length,
                            "style": new_variations[0]["title"],
                            "stage": "Original",
                            "model": get_active_model_label(),
                        }
                        st.session_state.prompt_explanation = ""
                        st.session_state.deep_dive_summary = ""
                        st.session_state.save_notice = ""
                        st.rerun()
                    except (GroqConfigError, GroqServiceError, ValueError) as exc:
                        st.error(_clean_ui_error(str(exc)))
        with b3:
            if st.button("Save", key="save_btn", width="stretch"):
                st.session_state.history = add_history_entry(
                    topic=meta.get("topic", st.session_state.topic_input),
                    category=cat,
                    tone=tone,
                    audience=audience,
                    length=length,
                    variations=st.session_state.generated_variations,
                    active_prompt=st.session_state.generated_prompt,
                )
                st.session_state.save_notice = "Saved current prompt to history."
                st.rerun()

        if st.session_state.save_notice:
            st.success(st.session_state.save_notice)

        # AI Tools: 3 horizontal tool cards in one row
        st.markdown('<div class="ai-tools-heading">AI Tools</div>', unsafe_allow_html=True)
        improvement_goal = st.text_input(
            label="Improvement goal",
            key="improvement_goal",
            placeholder="Optional improvement instruction (e.g., Make it more detailed or concise)",
            label_visibility="collapsed",
        )

        ai_c1, ai_c2, ai_c3 = st.columns(3, gap="small")
        with ai_c1:
            if st.button("Improve Prompt\nMake it more detailed.", key="improve_btn", width="stretch"):
                try:
                    with st.spinner("Improving prompt with AI..."):
                        improved = improve_ai_prompt(
                            current_prompt=st.session_state.generated_prompt,
                            improvement_goal=improvement_goal,
                            category=cat,
                            tone=tone,
                            audience=audience,
                            length=length,
                        )
                    increment_stat("prompts_improved")
                    st.session_state.generated_prompt = improved
                    st.session_state.output_meta["stage"] = "Improved"
                    st.session_state.save_notice = "Prompt improved with AI."
                    st.rerun()
                except (GroqConfigError, GroqServiceError, ValueError) as exc:
                    st.error(_clean_ui_error(str(exc)))

        with ai_c2:
            if st.button("Explain Prompt\nKnow why it works.", key="explain_btn", width="stretch"):
                try:
                    with st.spinner("Explaining prompt with AI..."):
                        explanation = explain_ai_prompt(
                            current_prompt=st.session_state.generated_prompt,
                            category=cat,
                            audience=audience,
                        )
                    st.session_state.prompt_explanation = explanation
                    st.rerun()
                except (GroqConfigError, GroqServiceError, ValueError) as exc:
                    st.error(_clean_ui_error(str(exc)))

        with ai_c3:
            if st.button("Deep-Dive Refinement\nAdd more details.", key="deepdive_info_btn", width="stretch"):
                try:
                    with st.spinner("Refining prompt in Interactive Deep-Dive..."):
                        refined_prompt, summary = refine_prompt_deep_dive(
                            current_prompt=st.session_state.generated_prompt,
                            refinement_focus=st.session_state.deep_dive_preset,
                            topic=meta.get("topic", st.session_state.topic_input),
                            category=cat,
                            tone=tone,
                            audience=audience,
                            length=length,
                            optional_angle=st.session_state.deep_dive_custom,
                        )
                    increment_stat("prompts_refined")
                    st.session_state.generated_prompt = refined_prompt
                    st.session_state.output_meta["stage"] = "Refined"
                    st.session_state.deep_dive_summary = summary
                    st.session_state.save_notice = "Refined via Interactive Deep-Dive."
                    st.rerun()
                except (GroqConfigError, GroqServiceError, ValueError) as exc:
                    st.error(_clean_ui_error(str(exc)))

        if st.session_state.prompt_explanation:
            st.markdown('<div class="ai-panel-box"><strong>Prompt Explanation</strong></div>', unsafe_allow_html=True)
            st.markdown(st.session_state.prompt_explanation)

        # Deep-dive refinement
        st.markdown('<div class="field-label-teal">Deep-dive refinement</div>', unsafe_allow_html=True)
        dd_col1, dd_col2 = st.columns(2, gap="small")
        with dd_col1:
            preset_focus = st.selectbox(
                "Refinement focus",
                options=DEEP_DIVE_PRESETS,
                key="deep_dive_preset",
                label_visibility="collapsed",
            )
        with dd_col2:
            custom_focus = st.text_input(
                "Optional angle",
                key="deep_dive_custom",
                placeholder="Add an optional instruction or specific requirement",
                label_visibility="collapsed",
            )

        if st.button("Refine with Deep-Dive", key="deepdive_btn", width="stretch"):
            try:
                with st.spinner("Refining prompt in Interactive Deep-Dive..."):
                    refined_prompt, summary = refine_prompt_deep_dive(
                        current_prompt=st.session_state.generated_prompt,
                        refinement_focus=preset_focus,
                        topic=meta.get("topic", st.session_state.topic_input),
                        category=cat,
                        tone=tone,
                        audience=audience,
                        length=length,
                        optional_angle=custom_focus,
                    )
                increment_stat("prompts_refined")
                st.session_state.generated_prompt = refined_prompt
                st.session_state.output_meta["stage"] = "Refined"
                st.session_state.deep_dive_summary = summary
                st.session_state.save_notice = "Refined via Interactive Deep-Dive."
                st.rerun()
            except (GroqConfigError, GroqServiceError, ValueError) as exc:
                st.error(_clean_ui_error(str(exc)))

        if st.session_state.deep_dive_summary:
            st.markdown('<div class="ai-panel-box"><strong>Deep-Dive Changes Applied</strong></div>', unsafe_allow_html=True)
            st.markdown(st.session_state.deep_dive_summary)


def render_history() -> None:
    """ROW 5: Peach 'Prompt history' card with orange top strip and 3-column card grid."""
    with st.container(border=True, key="history_card"):
        head_col, search_col, fav_col = st.columns([1.4, 1.3, 0.75], vertical_alignment="center")
        with head_col:
            st.markdown(
                """
                <div class="sec-header" style="margin-bottom:0;">
                    <div class="sec-title-wrap">
                        <span class="step-badge badge-orange">3</span>
                        <h2 class="sec-title title-orange">Prompt history</h2>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with search_col:
            search_query = st.text_input(
                label="Search history",
                key="history_search",
                placeholder="Filter by topic or category",
                label_visibility="collapsed",
            )
        with fav_col:
            fav_only = st.toggle("Favorites only", key="favorites_only")

        history_items = st.session_state.history
        if not history_items:
            st.markdown(
                """
                <div class="empty-state">
                    <div class="empty-state-title">No saved prompts yet</div>
                    <p class="empty-state-text">
                        Generated prompts are automatically saved so they stay available after restarting.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            return

        show_all = st.toggle("Show all", key="show_all_history") if len(history_items) > 6 else False

        query = search_query.strip().lower()
        filtered_items = [
            item for item in history_items
            if (not fav_only or bool(item.get("favorite", False)))
            and (
                not query
                or query in item.get("topic", "").lower()
                or query in item.get("category", "").lower()
            )
        ]

        if not filtered_items:
            st.info("No saved prompts match your current filter.")
            return

        visible_items = filtered_items if show_all else filtered_items[:6]

        # Tall white cards in a 3-column wrapping grid
        for row_start in range(0, len(visible_items), 3):
            row_items = visible_items[row_start:row_start + 3]
            with st.container(key=f"history_grid_row_{row_start}"):
                grid_cols = st.columns(3, gap="medium")
                for offset, col in enumerate(grid_cols):
                    if offset >= len(row_items):
                        continue
                    item = row_items[offset]
                    cat = item.get("category", "Education")
                    prefix = CATEGORY_PREFIX.get(cat, "edu")
                    pill_class = f"pill-{prefix}"
                    entry_id = item.get("id", f"{row_start}_{offset}")
                    prompt_text = extract_entry_prompt(item)
                    is_fav = bool(item.get("favorite", False))
                    star_html = '<span class="fav-star">&#9733; Favorite</span>' if is_fav else ""

                    with col:
                        with st.container(border=True, key=f"hist_{prefix}_{entry_id}_{row_start}_{offset}"):
                            st.markdown(
                                f"""
                                <div>
                                    <span class="tag-pill {pill_class}">{html.escape(cat)}</span>{star_html}
                                    <div class="hist-topic">{html.escape(item.get('topic', 'Untitled'))}</div>
                                    <div class="hist-meta">
                                        {html.escape(item.get('timestamp', ''))} &bull;
                                        {html.escape(item.get('tone', ''))} &bull;
                                        {html.escape(item.get('audience', ''))}
                                    </div>
                                </div>
                                """,
                                unsafe_allow_html=True,
                            )

                            with st.expander("View prompt"):
                                st.markdown(prompt_text)
                                render_copy_button(prompt_text, button_label="Copy", style_variant="history")
                                st.button(
                                    "Unfavorite" if is_fav else "Favorite",
                                    key=f"fav_hist_{entry_id}_{row_start}_{offset}",
                                    width="stretch",
                                    on_click=toggle_favorite_entry,
                                    args=(item.get("id", ""),),
                                )

                            btn_c1, btn_c2 = st.columns(2, gap="small")
                            with btn_c1:
                                st.button(
                                    "Reuse",
                                    key=f"reuse_hist_{entry_id}_{row_start}_{offset}",
                                    width="stretch",
                                    on_click=reuse_history_entry,
                                    args=(item,),
                                )
                            with btn_c2:
                                st.button(
                                    "Delete",
                                    key=f"del_hist_{entry_id}_{row_start}_{offset}",
                                    width="stretch",
                                    on_click=delete_history_entry,
                                    args=(item.get("id", ""),),
                                )


# -----------------------------------------------------------------------------
# 5. Application Entry Point (Vertically Stacked)
# -----------------------------------------------------------------------------
def main() -> None:
    """Configure Streamlit and assemble the vertically stacked dashboard."""
    st.set_page_config(layout="wide", page_title="Smart AI Prompt Generator")
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

    initialize_session_state()

    render_header()
    render_stats()
    render_form()
    render_output()
    render_history()


if __name__ == "__main__":
    main()
