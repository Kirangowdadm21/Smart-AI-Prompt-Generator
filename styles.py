"""
Custom CSS styles for Smart AI Prompt Generator.
------------------------------------------------
Matches the reference dashboard design with lightweight, accessible CSS
animations and transitions across every section (respecting reduced motion).
"""

CUSTOM_CSS = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    /* ------------------------------------------------------------------
       0. Keyframe Animations
       ------------------------------------------------------------------ */
    @keyframes fadeInSlideUp {
        from {
            opacity: 0;
            transform: translateY(12px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    @keyframes gradientShift {
        0%   { background-position: 0% 50%; }
        50%  { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    @keyframes floatGentle {
        0%, 100% { transform: translateY(0px); }
        50%      { transform: translateY(-4px); }
    }

    @keyframes numberPop {
        0% {
            opacity: 0.45;
            transform: translateY(4px) scale(0.96);
        }
        100% {
            opacity: 1;
            transform: translateY(0) scale(1);
        }
    }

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
        max-width: 1180px !important;
        width: 100% !important;
        margin-left: auto !important;
        margin-right: auto !important;
        padding-top: 1.25rem !important;
        padding-bottom: 2.5rem !important;
        padding-left: 1.25rem !important;
        padding-right: 1.25rem !important;
    }

    button:focus-visible,
    input:focus-visible,
    textarea:focus-visible,
    select:focus-visible,
    [tabindex]:focus-visible {
        outline: 2.5px solid #4f46e5 !important;
        outline-offset: 2px !important;
    }

    /* ------------------------------------------------------------------
       2. HEADER SECTION (Fade-In, Animated Gradient & Floating Robot Icon)
       ------------------------------------------------------------------ */
    .hero-banner {
        background: linear-gradient(110deg, #4f46e5 0%, #7c3aed 50%, #ec4899 100%);
        background-size: 200% 200%;
        border-radius: 16px;
        padding: 20px 26px;
        display: flex;
        align-items: center;
        gap: 18px;
        box-shadow: 0 10px 26px rgba(124, 58, 237, 0.22);
        margin-bottom: 16px !important;
        animation: fadeInSlideUp 0.45s cubic-bezier(0.22, 1, 0.36, 1) both,
                   gradientShift 10s ease infinite;
    }

    .hero-icon-box {
        width: 56px;
        height: 56px;
        border-radius: 14px;
        background: rgba(255, 255, 255, 0.18);
        border: 1px solid rgba(255, 255, 255, 0.28);
        display: flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
        animation: floatGentle 3.6s ease-in-out infinite;
    }

    .hero-title {
        margin: 0 0 4px !important;
        font-size: clamp(24px, 3vw, 32px) !important;
        font-weight: 800 !important;
        line-height: 1.15 !important;
        color: #ffffff !important;
        letter-spacing: -0.02em;
    }

    .hero-subtitle {
        margin: 0 !important;
        font-size: 14px !important;
        font-weight: 400 !important;
        color: #f5f3ff !important;
        line-height: 1.45 !important;
    }

    /* ------------------------------------------------------------------
       3. STATISTICS CARDS (Staggered Entrance, Hover Lift & Glow, Number Pop)
       ------------------------------------------------------------------ */
    .st-key-stats_row {
        margin-bottom: 16px !important;
    }

    .st-key-stats_row div[data-testid="stHorizontalBlock"] {
        gap: 14px !important;
    }

    .stat-card {
        border-radius: 14px;
        overflow: hidden;
        background: #ffffff;
        border: 1.5px solid #e5e7eb;
        box-shadow: 0 4px 14px rgba(30, 27, 75, 0.06);
        transition: transform 0.22s cubic-bezier(0.22, 1, 0.36, 1),
                    box-shadow 0.22s ease,
                    border-color 0.22s ease;
        animation: fadeInSlideUp 0.45s cubic-bezier(0.22, 1, 0.36, 1) both;
    }

    .st-key-stats_row div[data-testid="stColumn"]:nth-child(1) .stat-card { animation-delay: 0.04s; }
    .st-key-stats_row div[data-testid="stColumn"]:nth-child(2) .stat-card { animation-delay: 0.09s; }
    .st-key-stats_row div[data-testid="stColumn"]:nth-child(3) .stat-card { animation-delay: 0.14s; }
    .st-key-stats_row div[data-testid="stColumn"]:nth-child(4) .stat-card { animation-delay: 0.19s; }

    .stat-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 12px 26px rgba(99, 102, 241, 0.16);
        border-color: #a5b4fc;
    }

    .stat-top {
        padding: 14px 16px;
        display: flex;
        align-items: center;
        gap: 12px;
        color: #ffffff !important;
    }

    .stat-purple { background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%); }
    .stat-pink   { background: linear-gradient(135deg, #ec4899 0%, #f43f5e 100%); }
    .stat-green  { background: linear-gradient(135deg, #10b981 0%, #059669 100%); }
    .stat-orange { background: linear-gradient(135deg, #f97316 0%, #f59e0b 100%); }

    .stat-icon {
        width: 28px;
        height: 28px;
        color: #ffffff !important;
        flex-shrink: 0;
        transition: transform 0.22s ease;
    }

    .stat-card:hover .stat-icon {
        transform: scale(1.08);
    }

    .stat-value {
        font-size: 26px !important;
        font-weight: 800 !important;
        line-height: 1.1 !important;
        color: #ffffff !important;
        animation: numberPop 0.35s ease-out;
    }

    .stat-label {
        font-size: 13px !important;
        font-weight: 600 !important;
        color: rgba(255, 255, 255, 0.95) !important;
        margin-top: 2px;
    }

    .stat-desc {
        padding: 9px 14px;
        background: #ffffff;
        font-size: 12px !important;
        font-weight: 500 !important;
        color: #4b5563 !important;
        text-align: center;
    }

    /* ------------------------------------------------------------------
       4. MAIN SECTIONS (Fade-In & Slide-Up Entrance)
       ------------------------------------------------------------------ */
    .st-key-create_card,
    .st-key-output_card,
    .st-key-history_card {
        border-radius: 16px !important;
        padding: 20px 22px !important;
        box-shadow: 0 6px 20px rgba(30, 27, 75, 0.05) !important;
        margin-top: 0 !important;
        margin-bottom: 16px !important;
    }

    .st-key-create_card {
        background-color: #f5f3ff !important;
        border: 1.5px solid #c4b5fd !important;
        animation: fadeInSlideUp 0.5s cubic-bezier(0.22, 1, 0.36, 1) 0.12s both;
    }

    .st-key-output_card {
        background-color: #ecfdf5 !important;
        border: 1.5px solid #6ee7b7 !important;
        animation: fadeInSlideUp 0.5s cubic-bezier(0.22, 1, 0.36, 1) 0.18s both;
    }

    .st-key-history_card {
        background-color: #fff7ed !important;
        border: 1.5px solid #fdba74 !important;
        animation: fadeInSlideUp 0.55s cubic-bezier(0.22, 1, 0.36, 1) 0.24s both;
    }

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

    .badge-indigo { background-color: #4f46e5; }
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
        color: #312e81 !important;
        margin-top: 4px;
        margin-bottom: 4px;
    }

    .field-label-teal {
        font-size: 12px !important;
        font-weight: 700 !important;
        color: #065f46 !important;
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
        transition: border-color 0.2s ease, box-shadow 0.2s ease;
    }

    div[data-testid="stTextInput"] div[data-baseweb="input"]:hover {
        border-color: #818cf8 !important;
    }

    div[data-testid="stTextInput"] div[data-baseweb="input"]:focus-within {
        border-color: #4f46e5 !important;
        box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.16) !important;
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

    /* Quick-topic chips */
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
        transition: transform 0.16s ease, background-color 0.18s ease, border-color 0.18s ease, box-shadow 0.18s ease;
    }

    [class*="st-key-chip_"] button:hover {
        background-color: #ede9fe !important;
        border-color: #4f46e5 !important;
        transform: translateY(-2px);
        box-shadow: 0 4px 10px rgba(79, 70, 229, 0.12) !important;
    }

    [class*="st-key-chip_"] button:active {
        transform: translateY(0) scale(0.97);
    }

    /* Category selector: 3 horizontal cards with smooth hover & selection transitions */
    div[data-testid="stRadio"] div[role="radiogroup"] {
        display: grid !important;
        grid-template-columns: repeat(3, minmax(0, 1fr)) !important;
        gap: 12px !important;
        width: 100% !important;
        margin-top: 2px;
        margin-bottom: 6px;
    }

    div[data-testid="stRadio"] div[role="radiogroup"] > div {
        background-color: #ffffff !important;
        border: 1.5px solid #cbd5e1 !important;
        border-radius: 12px !important;
        padding: 14px 12px !important;
        margin: 0 !important;
        width: 100% !important;
        min-height: 74px !important;
        display: flex !important;
        flex-direction: column !important;
        align-items: center !important;
        justify-content: center !important;
        text-align: center !important;
        transition: transform 0.2s ease, box-shadow 0.2s ease, border-color 0.2s ease, background-color 0.2s ease;
    }

    div[data-testid="stRadio"] div[role="radiogroup"] > div:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 14px rgba(79, 70, 229, 0.12);
        border-color: #818cf8 !important;
    }

    div[data-testid="stRadio"] div[role="radiogroup"] > div label {
        background: transparent !important;
        border: none !important;
        padding: 0 !important;
        margin: 0 !important;
        width: 100% !important;
        justify-content: center !important;
        cursor: pointer;
    }

    div[data-testid="stRadio"] div[role="radiogroup"] > div label > div:first-child {
        display: none !important;
    }

    div[data-testid="stRadio"] div[role="radiogroup"] > div label p {
        font-weight: 700 !important;
        font-size: 14px !important;
        margin: 0 !important;
        display: flex !important;
        flex-direction: column !important;
        align-items: center !important;
        gap: 6px !important;
        color: #1e1b4b !important;
    }

    div[data-testid="stRadio"] div[role="radiogroup"] > div [data-testid="stCaptionContainer"] {
        display: none !important;
    }

    div[data-testid="stRadio"] div[role="radiogroup"] > div:nth-child(1) label p::before {
        content: "";
        display: block;
        width: 24px;
        height: 24px;
        background-repeat: no-repeat;
        background-size: contain;
        background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%234f46e5' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M22 10v6M2 10l10-5 10 5-10 5z'/%3E%3Cpath d='M6 12v5c3 3 9 3 12 0v-5'/%3E%3C/svg%3E");
    }

    div[data-testid="stRadio"] div[role="radiogroup"] > div:nth-child(2) label p::before {
        content: "";
        display: block;
        width: 24px;
        height: 24px;
        background-repeat: no-repeat;
        background-size: contain;
        background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%230d9488' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpolyline points='16 18 22 12 16 6'/%3E%3Cpolyline points='8 6 2 12 8 18'/%3E%3C/svg%3E");
    }

    div[data-testid="stRadio"] div[role="radiogroup"] > div:nth-child(3) label p::before {
        content: "";
        display: block;
        width: 24px;
        height: 24px;
        background-repeat: no-repeat;
        background-size: contain;
        background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%234f46e5' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Crect x='2' y='7' width='20' height='14' rx='2' ry='2'/%3E%3Cpath d='M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16'/%3E%3C/svg%3E");
    }

    div[data-testid="stRadio"] div[role="radiogroup"] > div:has(input:checked) {
        background-color: #ede9fe !important;
        border: 2px solid #4f46e5 !important;
        box-shadow: 0 4px 14px rgba(79, 70, 229, 0.16);
    }

    /* Selectboxes (Smooth hover & focus) */
    div[data-testid="stSelectbox"] label p {
        color: #312e81 !important;
        font-weight: 700 !important;
        font-size: 12px !important;
    }

    .st-key-output_card div[data-testid="stSelectbox"] label p {
        color: #065f46 !important;
    }

    div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
        background-color: #ffffff !important;
        border: 1.5px solid #cbd5e1 !important;
        border-radius: 10px !important;
        min-height: 44px !important;
        color: #1e1b4b !important;
        transition: border-color 0.2s ease, box-shadow 0.2s ease;
    }

    div[data-testid="stSelectbox"] div[data-baseweb="select"] > div:hover {
        border-color: #818cf8 !important;
    }

    div[data-testid="stSelectbox"] div[data-baseweb="select"] > div:focus-within {
        border-color: #4f46e5 !important;
        box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.14) !important;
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
        transition: background-color 0.12s ease;
    }

    li[role="option"]:hover,
    li[role="option"][aria-selected="true"] {
        background-color: #ede9fe !important;
        color: #4338ca !important;
        font-weight: 600 !important;
    }

    /* Full-width Purple-to-Pink Generate Prompt Button (Animated gradient + press) */
    .st-key-generate_btn button {
        width: 100% !important;
        min-height: 50px !important;
        background: linear-gradient(90deg, #4f46e5 0%, #7c3aed 50%, #ec4899 100%) !important;
        background-size: 200% 200% !important;
        color: #ffffff !important;
        border: none !important;
        border-radius: 12px !important;
        font-size: 15px !important;
        font-weight: 700 !important;
        box-shadow: 0 6px 18px rgba(124, 58, 237, 0.28) !important;
        margin-top: 6px !important;
        transition: transform 0.16s ease, box-shadow 0.2s ease, background-position 0.45s ease;
    }

    .st-key-generate_btn button:hover {
        background-position: 100% 50% !important;
        transform: translateY(-2px);
        box-shadow: 0 10px 24px rgba(236, 72, 153, 0.30) !important;
    }

    .st-key-generate_btn button:active {
        transform: translateY(1px) scale(0.99);
    }

    /* ------------------------------------------------------------------
       6. GENERATED PROMPT, VARIATION TABS, AI TOOLS ROW & BUTTONS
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
        animation: fadeInSlideUp 0.3s ease-out;
    }

    .pill-edu { background-color: #ede9fe; color: #4338ca; }
    .pill-cod { background-color: #ccfbf1; color: #0f766e; }
    .pill-bus { background-color: #ffedd5; color: #9a3412; }
    .pill-pink { background-color: #fce7f3; color: #9d174d; }
    .pill-peach { background-color: #ffedd5; color: #9a3412; }
    .pill-lavender { background-color: #ede9fe; color: #4338ca; }
    .pill-stage-orig { background-color: #f1f5f9; color: #334155; border: 1px solid #cbd5e1; }
    .pill-stage-imp  { background-color: #ede9fe; color: #4338ca; border: 1px solid #c4b5fd; }
    .pill-stage-ref  { background-color: #ccfbf1; color: #0f766e; border: 1px solid #5eead4; }

    /* Variation Tabs */
    [class*="st-key-var_btn_"] button {
        width: 100% !important;
        min-height: 44px !important;
        background-color: #ffffff !important;
        color: #1e1b4b !important;
        border: 1px solid #cbd5e1 !important;
        border-radius: 10px !important;
        font-size: 13px !important;
        font-weight: 600 !important;
        transition: background-color 0.18s ease, border-color 0.18s ease, transform 0.15s ease;
    }

    [class*="st-key-var_btn_"] button:hover {
        background-color: #f5f3ff !important;
        border-color: #4f46e5 !important;
        transform: translateY(-1px);
    }

    [class*="st-key-var_btn_active_"] button {
        width: 100% !important;
        min-height: 44px !important;
        background-color: #4f46e5 !important;
        color: #ffffff !important;
        border: none !important;
        border-radius: 10px !important;
        font-size: 13px !important;
        font-weight: 700 !important;
        box-shadow: 0 4px 14px rgba(79, 70, 229, 0.28) !important;
        transition: all 0.2s ease;
    }

    /* Prompt Display Area with smooth appearance */
    .st-key-prompt_output_box {
        background-color: #f5f3ff !important;
        border: 1px solid #ddd6fe !important;
        border-radius: 12px !important;
        padding: 18px 20px !important;
        min-height: 220px !important;
        max-height: 360px !important;
        overflow-y: auto !important;
        animation: fadeInSlideUp 0.35s ease-out;
    }

    .st-key-prompt_output_box,
    .st-key-prompt_output_box * {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
        font-size: 14px !important;
        line-height: 1.65 !important;
        color: #1e1b4b !important;
    }

    .st-key-prompt_output_box h1,
    .st-key-prompt_output_box h2,
    .st-key-prompt_output_box h3 {
        font-size: 15px !important;
        font-weight: 700 !important;
        color: #4338ca !important;
        margin: 10px 0 4px 0 !important;
    }

    /* Copy / Regenerate / Save Buttons */
    .st-key-regenerate_btn button,
    .st-key-save_btn button {
        width: 100% !important;
        min-height: 44px !important;
        border-radius: 10px !important;
        font-size: 14px !important;
        font-weight: 700 !important;
        transition: transform 0.15s ease, box-shadow 0.18s ease, background-color 0.18s ease;
    }

    .st-key-regenerate_btn button {
        background-color: #ffffff !important;
        color: #4338ca !important;
        border: 1.5px solid #c7d2fe !important;
    }

    .st-key-regenerate_btn button:hover {
        background-color: #eef2ff !important;
        border-color: #4f46e5 !important;
        transform: translateY(-1.5px);
        box-shadow: 0 4px 12px rgba(79, 70, 229, 0.14) !important;
    }

    .st-key-save_btn button {
        background-color: #d1fae5 !important;
        color: #065f46 !important;
        border: 1.5px solid #6ee7b7 !important;
    }

    .st-key-save_btn button:hover {
        background-color: #a7f3d0 !important;
        border-color: #10b981 !important;
        transform: translateY(-1.5px);
        box-shadow: 0 4px 12px rgba(16, 185, 129, 0.18) !important;
    }

    .st-key-regenerate_btn button:active,
    .st-key-save_btn button:active {
        transform: scale(0.98);
    }

    /* AI Tools 3-Card Row */
    .ai-tools-heading {
        font-size: 15px !important;
        font-weight: 800 !important;
        color: #1e1b4b !important;
        margin: 14px 0 8px 0;
    }

    .st-key-improve_btn button,
    .st-key-explain_btn button,
    .st-key-deepdive_info_btn button {
        width: 100% !important;
        min-height: 62px !important;
        background-color: #ffffff !important;
        color: #1e1b4b !important;
        border: 1.5px solid #e2e8f0 !important;
        border-radius: 12px !important;
        font-size: 13px !important;
        font-weight: 700 !important;
        box-shadow: 0 2px 8px rgba(30, 27, 75, 0.04) !important;
        transition: transform 0.18s ease, border-color 0.18s ease, box-shadow 0.18s ease, background-color 0.18s ease;
    }

    .st-key-improve_btn button:hover,
    .st-key-explain_btn button:hover,
    .st-key-deepdive_info_btn button:hover {
        border-color: #4f46e5 !important;
        background-color: #f8faff !important;
        transform: translateY(-2px);
        box-shadow: 0 8px 18px rgba(79, 70, 229, 0.12) !important;
    }

    .st-key-improve_btn button:active,
    .st-key-explain_btn button:active,
    .st-key-deepdive_info_btn button:active {
        transform: scale(0.98);
    }

    /* Deep-Dive Refinement Button with Gradient Hover */
    .st-key-deepdive_btn button {
        width: 100% !important;
        min-height: 46px !important;
        background: linear-gradient(90deg, #4f46e5 0%, #7c3aed 50%, #4f46e5 100%) !important;
        background-size: 200% 200% !important;
        color: #ffffff !important;
        border: none !important;
        border-radius: 10px !important;
        font-size: 14px !important;
        font-weight: 700 !important;
        box-shadow: 0 4px 12px rgba(79, 70, 229, 0.22) !important;
        transition: transform 0.16s ease, box-shadow 0.2s ease, background-position 0.45s ease;
    }

    .st-key-deepdive_btn button:hover {
        background-position: 100% 50% !important;
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(124, 58, 237, 0.28) !important;
    }

    .st-key-deepdive_btn button:active {
        transform: scale(0.99);
    }

    .st-key-restore_btn button {
        width: 100% !important;
        min-height: 36px !important;
        background-color: #ffffff !important;
        color: #4338ca !important;
        border: 1px solid #c7d2fe !important;
        border-radius: 8px !important;
        font-size: 12px !important;
        font-weight: 600 !important;
        transition: background-color 0.15s ease, transform 0.12s ease;
    }

    .st-key-restore_btn button:hover {
        background-color: #eef2ff !important;
        transform: translateY(-1px);
    }

    .ai-panel-box {
        background-color: #ffffff;
        border: 1px solid #a7f3d0;
        border-left: 4px solid #0d9488;
        border-radius: 12px;
        padding: 12px 16px;
        margin-top: 8px;
        color: #1e1b4b !important;
        font-size: 14px;
        line-height: 1.6;
        animation: fadeInSlideUp 0.35s ease-out;
    }

    .empty-state {
        background-color: #ffffff;
        border: 2px dashed #6ee7b7;
        border-radius: 14px;
        padding: 32px 24px;
        text-align: center;
        color: #1e1b4b;
        animation: fadeInSlideUp 0.4s ease-out;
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
       7. PROMPT HISTORY CARDS (Fade-In, Hover Lift & Button Transitions)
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
        border: 1px solid #fed7aa !important;
        border-radius: 12px !important;
        padding: 14px 16px !important;
        min-height: 140px !important;
        height: 100% !important;
        display: flex !important;
        flex-direction: column !important;
        justify-content: space-between !important;
        box-shadow: 0 3px 10px rgba(30, 27, 75, 0.04) !important;
        animation: fadeInSlideUp 0.4s cubic-bezier(0.22, 1, 0.36, 1) both;
        transition: transform 0.2s ease, box-shadow 0.2s ease, border-color 0.2s ease;
    }

    [class*="st-key-hist_edu_"]:hover,
    [class*="st-key-hist_cod_"]:hover,
    [class*="st-key-hist_bus_"]:hover {
        transform: translateY(-3px);
        box-shadow: 0 10px 22px rgba(234, 88, 12, 0.12) !important;
        border-color: #fb923c !important;
    }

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
        margin-bottom: 10px;
    }

    .fav-star {
        color: #b45309;
        font-weight: 700;
        font-size: 12px;
        margin-left: 6px;
    }

    div[data-testid="stExpander"] {
        border: 1px solid #e2e8f0 !important;
        border-radius: 8px !important;
        background-color: #ffffff !important;
        transition: border-color 0.18s ease;
    }

    div[data-testid="stExpander"] summary {
        background-color: #ffffff !important;
        border-radius: 8px !important;
        color: #4338ca !important;
        font-weight: 600 !important;
        font-size: 12px !important;
        min-height: 38px !important;
        justify-content: center !important;
        transition: background-color 0.18s ease;
    }

    div[data-testid="stExpander"] summary:hover {
        background-color: #f8fafc !important;
    }

    [class*="st-key-reuse_hist_"] button,
    [class*="st-key-del_hist_"] button,
    [class*="st-key-fav_hist_"] button {
        width: 100% !important;
        min-height: 38px !important;
        border-radius: 8px !important;
        font-size: 12px !important;
        font-weight: 700 !important;
        transition: transform 0.14s ease, background-color 0.18s ease, box-shadow 0.18s ease;
    }

    [class*="st-key-reuse_hist_"] button {
        background-color: #eef2ff !important;
        color: #4338ca !important;
        border: 1px solid #c7d2fe !important;
    }

    [class*="st-key-reuse_hist_"] button:hover {
        background-color: #e0e7ff !important;
        transform: translateY(-1px);
    }

    [class*="st-key-del_hist_"] button {
        background-color: #fef2f2 !important;
        color: #b91c1c !important;
        border: 1px solid #fecaca !important;
    }

    [class*="st-key-del_hist_"] button:hover {
        background-color: #fee2e2 !important;
        transform: translateY(-1px);
    }

    [class*="st-key-fav_hist_"] button {
        background-color: #fffbeb !important;
        color: #9a3412 !important;
        border: 1px solid #fcd34d !important;
    }

    [class*="st-key-fav_hist_"] button:hover {
        background-color: #fef3c7 !important;
        transform: translateY(-1px);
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
       8. Responsive Breakpoints (Tablets & Mobile)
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

    /* ------------------------------------------------------------------
       9. Accessibility: Respect Reduced-Motion Preference
       ------------------------------------------------------------------ */
    @media (prefers-reduced-motion: reduce) {
        *,
        *::before,
        *::after {
            animation-duration: 0.01ms !important;
            animation-iteration-count: 1 !important;
            transition-duration: 0.01ms !important;
            scroll-behavior: auto !important;
        }
    }
</style>
"""
