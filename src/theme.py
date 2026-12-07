import streamlit as st

THEME_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@600;700&family=Outfit:wght@400;500;600&display=swap');

:root{--p1:#7c3aed;--p2:#a855f7;--p3:#e879f9;--line:rgba(168,85,247,.26);--muted:#a99fc8;--text:#f4efff;}

html,body,.stApp,[class*="css"]{font-family:'Outfit',sans-serif;color:var(--text);}
h1,h2,h3{font-family:'Space Grotesk',sans-serif!important;}
.stApp{background:radial-gradient(900px 520px at 85% -8%,rgba(124,58,237,.30),transparent 60%),
  radial-gradient(700px 500px at -8% 30%,rgba(232,121,249,.12),transparent 55%),#05030b;}
[data-testid="stHeader"]{background:transparent;}
#MainMenu,footer{visibility:hidden;}
.block-container{max-width:1100px;padding-top:2rem;}

/* sidebar */
[data-testid="stSidebar"]{background:linear-gradient(180deg,#0d0719,#07040e)!important;border-right:1px solid var(--line);}
[data-testid="stSidebarNav"]{padding-top:18px;}
[data-testid="stSidebarNav"] a{border-radius:14px;margin:4px 10px;padding:10px 14px;transition:background .25s,transform .25s;}
[data-testid="stSidebarNav"] a:hover{background:rgba(168,85,247,.14);transform:translateX(3px);}
[data-testid="stSidebarNav"] a[aria-current="page"]{background:linear-gradient(110deg,var(--p1),var(--p3));}
[data-testid="stSidebarNav"] a span{font-family:'Space Grotesk',sans-serif;font-weight:600;letter-spacing:.02em;}

/* headings and text */
h1{font-size:2.4rem!important;background:linear-gradient(95deg,#fff,#d8b4fe 50%,#f0abfc);-webkit-background-clip:text;-webkit-text-fill-color:transparent;}

/* chat messages */
[data-testid="stChatMessage"]{background:rgba(18,11,36,.78);border:1px solid var(--line);border-radius:18px;padding:14px 18px;margin-bottom:10px;backdrop-filter:blur(10px);}
[data-testid="stChatMessage"] p{color:#eadcff;line-height:1.6;font-size:1rem;}
[data-testid="stChatInput"]{border-radius:18px!important;border:1px solid var(--line)!important;background:#0f0920!important;}
[data-testid="stChatInput"] textarea{color:var(--text)!important;}

/* buttons */
.stButton>button{border:0;border-radius:14px;color:#fff;font-weight:700;background:linear-gradient(110deg,var(--p1),var(--p3));}
.stButton>button:hover{transform:translateY(-2px);box-shadow:0 14px 26px -12px var(--p2);color:#fff;}

/* hero block used by pages */
.fg-hero{padding:34px 38px;border-radius:26px;border:1px solid var(--line);margin-bottom:22px;
  background:linear-gradient(135deg,rgba(40,16,86,.75),rgba(12,7,26,.85));}
.fg-hero .tag{display:inline-block;padding:5px 13px;border-radius:999px;font-size:.72rem;letter-spacing:.14em;text-transform:uppercase;
  color:#d9f99d;background:rgba(52,211,153,.10);border:1px solid rgba(52,211,153,.35);}
.fg-hero h2{margin:14px 0 6px;font-size:1.9rem;}
.fg-hero p{margin:0;color:var(--muted);line-height:1.65;}
</style>
"""


def apply_theme():
    """Shared dark purple theme. Call once, right after st.set_page_config()."""
    st.markdown(THEME_CSS, unsafe_allow_html=True)