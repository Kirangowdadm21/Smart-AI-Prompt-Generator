"""
Custom CSS styles for Smart AI Prompt Generator.
------------------------------------------------
Polished, light, colourful, vertically stacked layout with 16px section
spacing, consistent line icons, high-contrast pastel cards, and responsive grid.
"""

CUSTOM_CSS = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    /* ------------------------------------------------------------------
       1. Global Light Theme, Font & Centered Container
       ------------------------------------------------------------------ */
    :root,
    html,
    body,
    .stApp,
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"] {
        color-scheme: light !important;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
        font-size: 14px !important;
        background-color: #f4f4fb !important;
        color: #1e1b4b !important;
        overflow-x: hidden;
    }

    /* Hide Streamlit default menu, header, deploy button & footer */
    header[data-testid="stHeader"],
    [data-testid="stToolbar"],
    [data-testid="stDecoration"],
    #MainMenu,
    footer {
        display: none !important;
        visibility: hidden !important;
        height: 0 !important;
    }

    .block-container,
    div[data-testid="stMainBlockContainer"] {
        max-width: 1280px !important;
        width: 100% !important;
        margin-left: auto !important;
        margin-right: auto !important;
        padding-top: 1.25rem !important;
        padding-bottom: 2.5rem !important;
        padding-left: 1.5rem !important;
        padding-right: 1.5rem !important;
    }

    button:focus-visible,
    input:focus-visible,
    textarea:focus-visible,
    select:focus-visible,
    [tabindex]:focus-visible {
        outline: 2.5px solid #4338ca !important;
        outline-offset: 2px !important;
    }

    /* ------------------------------------------------------------------
       2. ROW 1 - Big Colourful Heading Card (16px bottom gap)
       ------------------------------------------------------------------ */
    .hero-banner {
        position: relative;
        background: #ffffff;
        border: 1px solid #e5e7eb;
        border-radius: 16px;
        padding: 26px 28px;
        text-align: center;
        box-shadow: 0 6px 20px rgba(30, 27, 75, 0.05);
        overflow: hidden;
        margin-bottom: 16px !important;
    }

    .hero-top-strip {
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 6px;
        background: linear-gradient(
            90deg,
            #6366f1 0%, #6366f1 25%,
            #ec4899 25%, #ec4899 50%,
            #14b8a6 50%, #14b8a6 75%,
            #f97316 75%, #f97316 100%
        );
    }

    .hero-title {
        margin: 4px 0 8px !important;
        font-size: clamp(38px, 4.6vw, 48px) !important;
        font-weight: 800 !important;
        line-height: 1.12 !important;
        letter-spacing: -0.025em;
    }

    .w-smart { color: #4f46e5; }
    .w-ai { color: #db2777; }
    .w-prompt { color: #0d9488; }
    .w-gen { color: #ea580c; }

    .hero-subtitle {
        margin: 0 !important;
        font-size: 15.5px !important;
        font-weight: 400 !important;
        color: #4b5563 !important;
        line-height: 1.5 !important;
    }

    /* ------------------------------------------------------------------
       3. ROW 2 - Four Tall Stat Cards (16px section gap, 12px card gap)
       ------------------------------------------------------------------ */
    .st-key-stats_row {
        margin-bottom: 16px !important;
    }

    .st-key-stats_row div[data-testid="stHorizontalBlock"] {
        gap: 12px !important;
    }

    .stat-card {
        min-height: 100px;
        padding: 16px;
        border-radius: 14px;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        box-shadow: 0 4px 14px rgba(30, 27, 75, 0.04);
        transition: transform 0.15s ease, box-shadow 0.15s ease;
    }

    .stat-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(30, 27, 75, 0.08);
    }

    .stat-lavender { background-color: #ede9fe; border: 1px solid #ddd6fe; }
    .stat-pink     { background-color: #fce7f3; border: 1px solid #fbcfe8; }
    .stat-mint     { background-color: #d1fae5; border: 1px solid #a7f3d0; }
    .stat-peach    { background-color: #ffedd5; border: 1px solid #fed7aa; }

    .stat-icon {
        width: 22px;
        height: 22px;
        margin-bottom: 8px;
        flex-shrink: 0;
    }

    .stat-label {
        font-size: 12px !important;
        font-weight: 600 !important;
        margin-bottom: 2px;
    }

    .stat-value {
        font-size: 28px !important;
        font-weight: 800 !important;
        line-height: 1.15 !important;
        white-space: nowrap;
    }

    .stat-lavender .stat-icon, .stat-lavender .stat-label { color: #4338ca !important; }
    .stat-lavender .stat-value { color: #1e1b4b !important; }

    .stat-pink .stat-icon, .stat-pink .stat-label { color: #9d174d !important; }
    .stat-pink .stat-value { color: #831843 !important; }

    .stat-mint .stat-icon, .stat-mint .stat-label { color: #0f766e !important; }
    .stat-mint .stat-value { color: #064e3b !important; }

    .stat-peach .stat-icon, .stat-peach .stat-label { color: #9a3412 !important; }
    .stat-peach .stat-value { color: #7c2d12 !important; }

    /* ------------------------------------------------------------------
       4. ROW 3, 4, 5 - Pastel Section Cards (16px vertical gap)
       ------------------------------------------------------------------ */
    .st-key-create_card,
    .st-key-output_card,
    .st-key-history_card {
        border-radius: 16px !important;
        padding: 20px 22px !important;
        box-shadow: 0 8px 24px rgba(30, 27, 75, 0.06) !important;
        margin-top: 0 !important;
        margin-bottom: 16px !important;
    }

    .st-key-create_card {
        background-color: #ede9fe !important;
        border: 1px solid #ddd6fe !important;
        border-top: 6px solid #4338ca !important;
    }

    .st-key-output_card {
        background-color: #d1fae5 !important;
        border: 1px solid #a7f3d0 !important;
        border-top: 6px solid #14b8a6 !important;
    }

    .st-key-history_card {
        background-color: #ffedd5 !important;
        border: 1px solid #fed7aa !important;
        border-top: 6px solid #f97316 !important;
    }

    /* Section Header with Numbered Circular Badge */
    .sec-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 10px;
        margin-bottom: 10px;
    }

    .sec-title-wrap {
        display: flex;
        align-items: center;
        gap: 10px;
    }

    .step-badge {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 28px;
        height: 28px;
        border-radius: 999px;
        font-size: 14px;
        font-weight: 800;
        color: #ffffff;
        flex-shrink: 0;
    }

    .badge-indigo { background-color: #4338ca; }
    .badge-teal   { background-color: #0d9488; }
    .badge-orange { background-color: #ea580c; }

    .sec-title {
        margin: 0 !important;
        font-size: 20px !important;
        font-weight: 800 !important;
        line-height: 1.25 !important;
    }

    .title-indigo { color: #312e81 !important; }
    .title-teal   { color: #065f46 !important; }
    .title-orange { color: #9a3412 !important; }

    .field-label {
        font-size: 12px !important;
        font-weight: 700 !important;
        color: #4338ca !important;
        margin-top: 4px;
        margin-bottom: 4px;
    }

    .field-label-teal {
        font-size: 12px !important;
        font-weight: 700 !important;
        color: #0f766e !important;
        margin-top: 8px;
        margin-bottom: 4px;
    }

    /* ------------------------------------------------------------------
       5. Inputs, Quick-Topic Chips, Category Cards & Selectboxes
       ------------------------------------------------------------------ */
    div[data-testid="stTextInput"] > div,
    div[data-testid="stTextInput"] div[data-baseweb="input"],
    div[data-testid="stTextInput"] div[data-baseweb="base-input"] {
        background-color: #ffffff !important;
        color: #1e1b4b !important;
        border-radius: 10px !important;
    }

    div[data-testid="stTextInput"] div[data-baseweb="input"] {
        border: 1.5px solid #cbd5e1 !important;
        min-height: 44px !important;
    }

    div[data-testid="stTextInput"] div[data-baseweb="input"]:focus-within {
        border-color: #4338ca !important;
        box-shadow: 0 0 0 3px rgba(67, 56, 202, 0.14) !important;
    }

    div[data-testid="stTextInput"] input {
        background-color: #ffffff !important;
        color: #1e1b4b !important;
        -webkit-text-fill-color: #1e1b4b !important;
        font-size: 14px !important;
        padding: 10px 14px !important;
        min-height: 44px !important;
    }

    div[data-testid="stTextInput"] input::placeholder {
        color: #6b7280 !important;
        -webkit-text-fill-color: #6b7280 !important;
        opacity: 1 !important;
    }

    /* Quick-topic chips: white pills, indigo text */
    [class*="st-key-chip_"] {
        width: auto !important;
        flex: 0 0 auto !important;
    }

    [class*="st-key-chip_"] button {
        width: auto !important;
        min-height: 36px !important;
        white-space: nowrap !important;
        background-color: #ffffff !important;
        color: #4338ca !important;
        border: 1px solid #c7d2fe !important;
        border-radius: 999px !important;
        font-size: 12px !important;
        font-weight: 600 !important;
        padding: 6px 14px !important;
        box-shadow: 0 1px 3px rgba(30, 27, 75, 0.04) !important;
        transition: transform 0.12s ease, background-color 0.15s ease, border-color 0.15s ease;
    }

    [class*="st-key-chip_"] button:hover {
        background-color: #f5f3ff !important;
        border-color: #4338ca !important;
        transform: translateY(-1px);
    }

    /* Category selector: 3 tall selectable cards with consistent line icons */
    div[data-testid="stRadio"] div[role="radiogroup"] {
        display: grid !important;
        grid-template-columns: repeat(3, minmax(0, 1fr)) !important;
        gap: 12px !important;
        width: 100% !important;
        margin-top: 2px;
        margin-bottom: 6px;
    }

    div[data-testid="stRadio"] div[role="radiogroup"] > div {
        border-radius: 12px !important;
        padding: 12px 14px !important;
        margin: 0 !important;
        width: 100% !important;
        min-height: 70px !important;
        display: flex !important;
        flex-direction: column !important;
        justify-content: center !important;
        transition: transform 0.12s ease, box-shadow 0.15s ease, border-color 0.15s ease;
    }

    div[data-testid="stRadio"] div[role="radiogroup"] > div:hover {
        transform: translateY(-1px);
        box-shadow: 0 4px 12px rgba(30, 27, 75, 0.08);
    }

    div[data-testid="stRadio"] div[role="radiogroup"] > div label {
        background: transparent !important;
        border: none !important;
        padding: 0 !important;
        margin: 0 0 4px 0 !important;
        width: 100% !important;
        cursor: pointer;
    }

    div[data-testid="stRadio"] div[role="radiogroup"] > div label p {
        font-weight: 700 !important;
        font-size: 14px !important;
        margin: 0 !important;
        display: inline-flex !important;
        align-items: center !important;
        gap: 6px !important;
    }

    div[data-testid="stRadio"] div[role="radiogroup"] > div [data-testid="stCaptionContainer"],
    div[data-testid="stRadio"] div[role="radiogroup"] > div [data-testid="stCaptionContainer"] p,
    div[data-testid="stRadio"] div[role="radiogroup"] > div small {
        font-weight: 500 !important;
        font-size: 12px !important;
        line-height: 1.35 !important;
        margin: 0 !important;
        padding-left: 0 !important;
    }

    /* Card 1: Education (Lavender + school line icon + #4338ca contrast) */
    div[data-testid="stRadio"] div[role="radiogroup"] > div:nth-child(1) {
        background-color: #f5f3ff !important;
        border: 1.5px solid #c4b5fd !important;
    }
    div[data-testid="stRadio"] div[role="radiogroup"] > div:nth-child(1) label p,
    div[data-testid="stRadio"] div[role="radiogroup"] > div:nth-child(1) [data-testid="stCaptionContainer"] p {
        color: #4338ca !important;
    }
    div[data-testid="stRadio"] div[role="radiogroup"] > div:nth-child(1) label p::before {
        content: "";
        display: inline-block;
        width: 16px;
        height: 16px;
        flex-shrink: 0;
        background-repeat: no-repeat;
        background-size: contain;
        background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%234338ca' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M22 10v6M2 10l10-5 10 5-10 5z'/%3E%3Cpath d='M6 12v5c3 3 9 3 12 0v-5'/%3E%3C/svg%3E");
    }
    div[data-testid="stRadio"] div[role="radiogroup"] > div:nth-child(1):has(input:checked) {
        background-color: #ffffff !important;
        border: 2px solid #4338ca !important;
        box-shadow: 0 6px 14px rgba(67, 56, 202, 0.14);
    }

    /* Card 2: Coding (Mint + code line icon + #0f766e contrast) */
    div[data-testid="stRadio"] div[role="radiogroup"] > div:nth-child(2) {
        background-color: #d1fae5 !important;
        border: 1.5px solid #6ee7b7 !important;
    }
    div[data-testid="stRadio"] div[role="radiogroup"] > div:nth-child(2) label p,
    div[data-testid="stRadio"] div[role="radiogroup"] > div:nth-child(2) [data-testid="stCaptionContainer"] p {
        color: #0f766e !important;
    }
    div[data-testid="stRadio"] div[role="radiogroup"] > div:nth-child(2) label p::before {
        content: "";
        display: inline-block;
        width: 16px;
        height: 16px;
        flex-shrink: 0;
        background-repeat: no-repeat;
        background-size: contain;
        background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%230f766e' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpolyline points='16 18 22 12 16 6'/%3E%3Cpolyline points='8 6 2 12 8 18'/%3E%3C/svg%3E");
    }
    div[data-testid="stRadio"] div[role="radiogroup"] > div:nth-child(2):has(input:checked) {
        background-color: #ffffff !important;
        border: 2px solid #0d9488 !important;
        box-shadow: 0 6px 14px rgba(13, 148, 136, 0.14);
    }

    /* Card 3: Business (Peach + briefcase line icon + #9a3412 contrast) */
    div[data-testid="stRadio"] div[role="radiogroup"] > div:nth-child(3) {
        background-color: #ffedd5 !important;
        border: 1.5px solid #fdba74 !important;
    }
    div[data-testid="stRadio"] div[role="radiogroup"] > div:nth-child(3) label p,
    div[data-testid="stRadio"] div[role="radiogroup"] > div:nth-child(3) [data-testid="stCaptionContainer"] p {
        color: #9a3412 !important;
    }
    div[data-testid="stRadio"] div[role="radiogroup"] > div:nth-child(3) label p::before {
        content: "";
        display: inline-block;
        width: 16px;
        height: 16px;
        flex-shrink: 0;
        background-repeat: no-repeat;
        background-size: contain;
        background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%239a3412' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Crect x='2' y='7' width='20' height='14' rx='2' ry='2'/%3E%3Cpath d='M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16'/%3E%3C/svg%3E");
    }
    div[data-testid="stRadio"] div[role="radiogroup"] > div:nth-child(3):has(input:checked) {
        background-color: #ffffff !important;
        border: 2px solid #ea580c !important;
        box-shadow: 0 6px 14px rgba(234, 88, 12, 0.14);
    }

    /* Selectboxes (white, 10px radius, 44px height, 12px labels) */
    div[data-testid="stSelectbox"] label p {
        color: #4338ca !important;
        font-weight: 700 !important;
        font-size: 12px !important;
    }

    .st-key-output_card div[data-testid="stSelectbox"] label p {
        color: #0f766e !important;
    }

    div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
        background-color: #ffffff !important;
        border: 1.5px solid #cbd5e1 !important;
        border-radius: 10px !important;
        min-height: 44px !important;
        color: #1e1b4b !important;
    }

    div[data-testid="stSelectbox"] div[data-baseweb="select"] span,
    div[data-testid="stSelectbox"] div[data-baseweb="select"] div,
    div[data-testid="stSelectbox"] div[data-baseweb="select"] input {
        color: #1e1b4b !important;
        -webkit-text-fill-color: #1e1b4b !important;
        font-size: 14px !important;
    }

    div[data-testid="stSelectbox"] svg {
        fill: #4b5563 !important;
    }

    div[data-baseweb="popover"],
    div[data-baseweb="popover"] > div,
    ul[data-baseweb="menu"],
    div[role="listbox"] {
        background-color: #ffffff !important;
        color: #1e1b4b !important;
        border: 1px solid #cbd5e1 !important;
        border-radius: 10px !important;
    }

    li[role="option"] {
        background-color: #ffffff !important;
        color: #1e1b4b !important;
        font-size: 14px !important;
    }

    li[role="option"]:hover,
    li[role="option"][aria-selected="true"] {
        background-color: #ede9fe !important;
        color: #4338ca !important;
        font-weight: 600 !important;
    }

    /* Full-width Generate prompt button (Indigo #4338ca, 52px tall, hover lift) */
    .st-key-generate_btn button {
        width: 100% !important;
        min-height: 52px !important;
        background-color: #4338ca !important;
        color: #ffffff !important;
        border: none !important;
        border-radius: 12px !important;
        font-size: 15px !important;
        font-weight: 700 !important;
        box-shadow: 0 6px 16px rgba(67, 56, 202, 0.24) !important;
        margin-top: 6px !important;
        transition: transform 0.15s ease, box-shadow 0.15s ease, background-color 0.15s ease;
    }

    .st-key-generate_btn button:hover {
        background-color: #3730a3 !important;
        transform: translateY(-2px);
        box-shadow: 0 10px 22px rgba(67, 56, 202, 0.30) !important;
    }

    /* ------------------------------------------------------------------
       6. ROW 4 - Generated Prompt, Segmented Tabs, Markdown Box & Actions
       ------------------------------------------------------------------ */
    .pill-row {
        display: flex;
        flex-wrap: wrap;
        gap: 6px;
        align-items: center;
    }

    .tag-pill {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 999px;
        font-size: 12px !important;
        font-weight: 700 !important;
        line-height: 1.3;
    }

    .pill-edu { background-color: #ede9fe; color: #4338ca; }
    .pill-cod { background-color: #ccfbf1; color: #0f766e; }
    .pill-bus { background-color: #ffedd5; color: #9a3412; }
    .pill-indigo { background-color: #e0e7ff; color: #4338ca; }
    .pill-pink { background-color: #fce7f3; color: #9d174d; }
    .pill-peach { background-color: #ffedd5; color: #9a3412; }
    .pill-lavender { background-color: #ede9fe; color: #4338ca; }
    .pill-stage-orig { background-color: #f1f5f9; color: #334155; border: 1px solid #cbd5e1; }
    .pill-stage-imp  { background-color: #ede9fe; color: #4338ca; border: 1px solid #c4b5fd; }
    .pill-stage-ref  { background-color: #ccfbf1; color: #0f766e; border: 1px solid #5eead4; }

    .st-key-restore_btn button {
        width: 100% !important;
        min-height: 36px !important;
        background-color: #ffffff !important;
        color: #4338ca !important;
        border: 1px solid #c7d2fe !important;
        border-radius: 8px !important;
        font-size: 12px !important;
        font-weight: 600 !important;
    }

    .st-key-restore_btn button:hover {
        background-color: #eef2ff !important;
    }

    /* Mint Segmented Control for Variant Tabs */
    .st-key-variant_tabs_shell {
        background-color: #a7f3d0 !important;
        border-radius: 12px !important;
        padding: 4px !important;
        margin-top: 4px;
        margin-bottom: 6px;
    }

    [class*="st-key-var_btn_"] button {
        width: 100% !important;
        min-height: 44px !important;
        background-color: transparent !important;
        color: #0f766e !important;
        border: none !important;
        border-radius: 10px !important;
        font-size: 13px !important;
        font-weight: 600 !important;
        box-shadow: none !important;
        transition: background-color 0.15s ease;
    }

    [class*="st-key-var_btn_"] button:hover {
        background-color: rgba(255, 255, 255, 0.55) !important;
        color: #064e3b !important;
    }

    [class*="st-key-var_btn_active_"] button {
        width: 100% !important;
        min-height: 44px !important;
        background-color: #ffffff !important;
        color: #4338ca !important;
        border: none !important;
        border-radius: 10px !important;
        font-size: 13px !important;
        font-weight: 700 !important;
        box-shadow: 0 2px 8px rgba(6, 78, 59, 0.10) !important;
    }

    /* White 12px-radius Prompt Output Box */
    .st-key-prompt_output_box {
        background-color: #ffffff !important;
        border: 1px solid #a7f3d0 !important;
        border-radius: 12px !important;
        padding: 16px 18px !important;
        min-height: 240px !important;
        max-height: 360px !important;
        overflow-y: auto !important;
        box-shadow: inset 0 1px 3px rgba(15, 23, 42, 0.04);
    }

    .st-key-prompt_output_box,
    .st-key-prompt_output_box * {
        font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", monospace !important;
        font-size: 12.5px !important;
        line-height: 1.7 !important;
        color: #1e1b4b !important;
    }

    .st-key-prompt_output_box h1,
    .st-key-prompt_output_box h2,
    .st-key-prompt_output_box h3 {
        font-size: 13px !important;
        font-weight: 700 !important;
        color: #4338ca !important;
        margin: 10px 0 4px 0 !important;
    }

    .st-key-prompt_output_box h1:first-child,
    .st-key-prompt_output_box h2:first-child,
    .st-key-prompt_output_box h3:first-child {
        margin-top: 0 !important;
    }

    /* 3-Button Row & Action Buttons (44px tall, 10px radius) */
    .st-key-regenerate_btn button,
    .st-key-improve_btn button {
        width: 100% !important;
        min-height: 44px !important;
        background-color: #ede9fe !important;
        color: #4338ca !important;
        border: 1px solid #c4b5fd !important;
        border-radius: 10px !important;
        font-size: 14px !important;
        font-weight: 700 !important;
        transition: transform 0.12s ease, background-color 0.15s ease;
    }

    .st-key-regenerate_btn button:hover,
    .st-key-improve_btn button:hover {
        background-color: #ddd6fe !important;
        transform: translateY(-1px);
    }

    .st-key-save_btn button,
    .st-key-explain_btn button {
        width: 100% !important;
        min-height: 44px !important;
        background-color: #ffffff !important;
        color: #0f766e !important;
        border: 1.5px solid #14b8a6 !important;
        border-radius: 10px !important;
        font-size: 14px !important;
        font-weight: 700 !important;
        transition: transform 0.12s ease, background-color 0.15s ease;
    }

    .st-key-save_btn button:hover,
    .st-key-explain_btn button:hover {
        background-color: #f0fdfa !important;
        transform: translateY(-1px);
    }

    /* Full-width Refine with Deep-Dive button (Indigo) */
    .st-key-deepdive_btn button {
        width: 100% !important;
        min-height: 46px !important;
        background-color: #4338ca !important;
        color: #ffffff !important;
        border: none !important;
        border-radius: 10px !important;
        font-size: 14px !important;
        font-weight: 700 !important;
        box-shadow: 0 4px 12px rgba(67, 56, 202, 0.20) !important;
        transition: transform 0.12s ease, background-color 0.15s ease;
    }

    .st-key-deepdive_btn button:hover {
        background-color: #3730a3 !important;
        transform: translateY(-1px);
    }

    .ai-panel-box {
        background-color: #ffffff;
        border: 1px solid #a7f3d0;
        border-left: 4px solid #14b8a6;
        border-radius: 12px;
        padding: 12px 16px;
        margin-top: 8px;
        color: #1e1b4b !important;
        font-size: 14px;
        line-height: 1.6;
    }

    /* Empty State inside Generated prompt (white, 2px dashed #5eead4, 14px radius) */
    .empty-state {
        background-color: #ffffff;
        border: 2px dashed #5eead4;
        border-radius: 14px;
        padding: 32px 24px;
        text-align: center;
        color: #1e1b4b;
    }

    .empty-state-icon {
        width: 40px;
        height: 40px;
        color: #0d9488;
        margin: 0 auto 12px;
        display: block;
    }

    .empty-state-title {
        font-size: 16px !important;
        font-weight: 700 !important;
        color: #065f46 !important;
        margin-bottom: 6px;
    }

    .empty-state-text {
        font-size: 14px !important;
        color: #0f766e !important;
        margin: 0;
    }

    /* ------------------------------------------------------------------
       7. ROW 5 - Prompt History Equal-Height Cards & 1px Light View Button
       ------------------------------------------------------------------ */
    [class*="st-key-history_grid_row_"] div[data-testid="stHorizontalBlock"] {
        align-items: stretch !important;
    }

    [class*="st-key-history_grid_row_"] div[data-testid="stColumn"] {
        display: flex !important;
        flex-direction: column !important;
    }

    [class*="st-key-hist_edu_"],
    [class*="st-key-hist_cod_"],
    [class*="st-key-hist_bus_"] {
        background-color: #ffffff !important;
        border: 1px solid #e5e7eb !important;
        border-radius: 12px !important;
        padding: 16px !important;
        min-height: 140px !important;
        height: 100% !important;
        display: flex !important;
        flex-direction: column !important;
        justify-content: space-between !important;
        box-shadow: 0 3px 10px rgba(30, 27, 75, 0.04) !important;
        transition: transform 0.15s ease, box-shadow 0.15s ease;
    }

    [class*="st-key-hist_edu_"]:hover,
    [class*="st-key-hist_cod_"]:hover,
    [class*="st-key-hist_bus_"]:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 18px rgba(30, 27, 75, 0.08) !important;
    }

    [class*="st-key-hist_edu_"] { border-left: 5px solid #4338ca !important; }
    [class*="st-key-hist_cod_"] { border-left: 5px solid #0d9488 !important; }
    [class*="st-key-hist_bus_"] { border-left: 5px solid #ea580c !important; }

    .hist-topic {
        font-size: 15px !important;
        font-weight: 700 !important;
        color: #1e1b4b !important;
        margin: 8px 0 4px;
        word-break: break-word;
    }

    .hist-meta {
        font-size: 12px !important;
        font-weight: 500 !important;
        color: #4b5563 !important;
        margin-bottom: 12px;
    }

    .fav-star {
        color: #9a3412;
        font-weight: 700;
        font-size: 12px;
        margin-left: 6px;
    }

    /* 1px light outline on "View prompt" expander with soft hover fill */
    div[data-testid="stExpander"] {
        margin-top: auto !important;
        border: 1px solid #e2e8f0 !important;
        border-radius: 10px !important;
        background-color: #ffffff !important;
    }

    div[data-testid="stExpander"] summary {
        background-color: #ffffff !important;
        border-radius: 10px !important;
        color: #4338ca !important;
        font-weight: 600 !important;
        font-size: 13px !important;
        min-height: 40px !important;
        justify-content: center !important;
        transition: background-color 0.15s ease;
    }

    div[data-testid="stExpander"] summary:hover {
        background-color: #f8fafc !important;
    }

    [class*="st-key-hist_cod_"] div[data-testid="stExpander"] summary,
    [class*="st-key-hist_cod_"] div[data-testid="stExpander"] summary p {
        color: #0f766e !important;
    }

    [class*="st-key-hist_bus_"] div[data-testid="stExpander"] summary,
    [class*="st-key-hist_bus_"] div[data-testid="stExpander"] summary p {
        color: #9a3412 !important;
    }

    div[data-testid="stExpander"] summary p {
        color: #4338ca !important;
        font-size: 13px !important;
        font-weight: 600 !important;
    }

    [class*="st-key-reuse_hist_"] button {
        width: 100% !important;
        min-height: 44px !important;
        background-color: #ede9fe !important;
        color: #4338ca !important;
        border: 1px solid #c4b5fd !important;
        border-radius: 10px !important;
        font-size: 13px !important;
        font-weight: 700 !important;
    }

    [class*="st-key-fav_hist_"] button {
        width: 100% !important;
        min-height: 44px !important;
        background-color: #fffbeb !important;
        color: #9a3412 !important;
        border: 1px solid #fcd34d !important;
        border-radius: 10px !important;
        font-size: 13px !important;
        font-weight: 700 !important;
    }

    [class*="st-key-del_hist_"] button {
        width: 100% !important;
        min-height: 44px !important;
        background-color: #fdf2f8 !important;
        color: #9d174d !important;
        border: 1px solid #fbcfe8 !important;
        border-radius: 10px !important;
        font-size: 13px !important;
        font-weight: 700 !important;
    }

    div[data-testid="stCheckbox"] label p {
        color: #9a3412 !important;
        font-weight: 600 !important;
        font-size: 13px !important;
    }

    div[data-testid="stAlert"] p {
        color: #1e1b4b !important;
        font-size: 14px !important;
    }

    /* ------------------------------------------------------------------
       8. Responsive Breakpoints (< 800px: stats 2x2, category & history 1-col)
       ------------------------------------------------------------------ */
    @media (max-width: 800px) {
        .block-container,
        div[data-testid="stMainBlockContainer"] {
            padding-left: 0.85rem !important;
            padding-right: 0.85rem !important;
        }

        .st-key-stats_row div[data-testid="stHorizontalBlock"] {
            display: grid !important;
            grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
            gap: 12px !important;
        }

        .st-key-stats_row div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"],
        [class*="st-key-history_grid_row_"] div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] {
            width: 100% !important;
            min-width: 100% !important;
            flex: 1 1 100% !important;
        }

        div[data-testid="stRadio"] div[role="radiogroup"] {
            grid-template-columns: 1fr !important;
        }

        [class*="st-key-history_grid_row_"] div[data-testid="stHorizontalBlock"] {
            display: grid !important;
            grid-template-columns: 1fr !important;
            gap: 12px !important;
        }
    }
</style>
"""
