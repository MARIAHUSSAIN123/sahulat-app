"""Top navigation bar for Sahulat FraudGuard.

Replaces Streamlit's default sidebar page menu with a glass navbar at the top of every page.
Pages are discovered automatically from the `pages/` folder, so nothing to edit when you add a page.

Usage (right after apply_theme()):
    from src.navbar import render_navbar
    render_navbar()                      # info pages: also hides the empty sidebar
    render_navbar(hide_sidebar=False)    # dashboard: keep the sidebar (threshold, logout)
Call hide_default_nav() on the login / welcome screen so the old menu never shows there.
"""
import pathlib
import re

import streamlit as st

ICONS = {"dashboard": "📊", "about": "ℹ️", "home": "🏠", "chatbot": "🤖"}

NAV_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@600;700&display=swap');
[data-testid="stSidebarNav"]{display:none!important;}
.st-key-topnav{padding:10px 18px;margin-bottom:18px;border-radius:22px;border:1px solid rgba(168,85,247,.28);
  background:linear-gradient(120deg,rgba(26,12,58,.82),rgba(12,7,26,.86));backdrop-filter:blur(16px);
  box-shadow:0 24px 50px -34px #7c3aed;animation:tn-drop .6s cubic-bezier(.2,.8,.2,1) both;}
.tn-brand{display:flex;align-items:center;gap:12px;font-family:'Space Grotesk',sans-serif;font-weight:700;font-size:1.12rem;color:#f4efff;letter-spacing:-.2px;}
.tn-logo{width:40px;height:40px;border-radius:13px;display:grid;place-items:center;font-size:20px;
  background:linear-gradient(135deg,#7c3aed,#e879f9);box-shadow:0 10px 24px -8px #a855f7;transition:transform .45s cubic-bezier(.34,1.56,.64,1);}
.tn-brand:hover .tn-logo{transform:rotate(-10deg) scale(1.12);}
.tn-brand small{display:block;margin-top:1px;font-size:.68rem;font-weight:600;letter-spacing:.18em;text-transform:uppercase;color:#a99fc8;}
.st-key-topnav [data-testid="stPageLink-NavLink"]{justify-content:center;gap:8px;padding:.6rem .9rem;border-radius:14px;border:1px solid transparent;
  transition:transform .3s cubic-bezier(.34,1.56,.64,1),background .3s,box-shadow .3s,border-color .3s;}
.st-key-topnav [data-testid="stPageLink-NavLink"] p{margin:0;font-weight:600;font-size:.95rem;color:#cbbbf0;transition:color .25s;}
.st-key-topnav [data-testid="stPageLink-NavLink"]:hover{transform:translateY(-3px);background:rgba(168,85,247,.16);border-color:rgba(168,85,247,.4);}
.st-key-topnav [data-testid="stPageLink-NavLink"]:hover p{color:#fff;}
.st-key-topnav [data-testid="stPageLink-NavLink"][aria-current="page"]{background:linear-gradient(110deg,#7c3aed,#e879f9);
  border-color:transparent;box-shadow:0 12px 26px -10px #a855f7;}
.st-key-topnav [data-testid="stPageLink-NavLink"][aria-current="page"] p{color:#fff;}
@keyframes tn-drop{from{opacity:0;transform:translateY(-16px)}to{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){.st-key-topnav,.st-key-topnav *{animation:none!important;transition:none!important;}}
</style>
"""

HIDE_SIDEBAR_CSS = """
<style>
[data-testid="stSidebar"],[data-testid="stSidebarCollapsedControl"],[data-testid="collapsedControl"]{display:none!important;}
</style>
"""


def _main_dir():
    """Folder of the main script (where pages/ lives) and its file name."""
    try:
        from streamlit.runtime.scriptrunner import get_script_run_ctx

        main = pathlib.Path(get_script_run_ctx().main_script_path)
        return main.parent, main.name
    except Exception:
        return pathlib.Path(__file__).resolve().parent.parent, "app.py"


def _sort_key(p):
    m = re.match(r"(\d+)", p.name)
    return (int(m.group(1)) if m else 10_000, p.name.lower())


def _pages():
    root, main_name = _main_dir()
    items = [(main_name, "Dashboard")]
    pages_dir = root / "pages"
    if pages_dir.is_dir():
        for p in sorted(pages_dir.glob("*.py"), key=_sort_key):
            if p.name.startswith("_"):
                continue
            label = re.sub(r"^\d+[_\- ]*", "", p.stem).replace("_", " ").strip().title()
            items.append((f"pages/{p.name}", label or p.stem))
    return items


def hide_default_nav():
    """Hide Streamlit's built-in sidebar page menu (use on login/welcome screens)."""
    st.markdown("<style>[data-testid='stSidebarNav']{display:none!important;}</style>", unsafe_allow_html=True)


def render_navbar(hide_sidebar=True):
    st.markdown(NAV_CSS + (HIDE_SIDEBAR_CSS if hide_sidebar else ""), unsafe_allow_html=True)
    pages = _pages()
    with st.container(key="topnav"):
        cols = st.columns([4.2] + [1.25] * len(pages), vertical_alignment="center")
        cols[0].markdown(
            '<div class="tn-brand"><div class="tn-logo">🛡️</div>'
            '<div>Sahulat FraudGuard<small>Payment Risk Monitor</small></div></div>',
            unsafe_allow_html=True,
        )
        for col, (path, label) in zip(cols[1:], pages):
            col.page_link(path, label=label, icon=ICONS.get(label.lower(), "📄"))