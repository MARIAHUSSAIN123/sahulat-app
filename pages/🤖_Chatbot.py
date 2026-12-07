import pathlib
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import streamlit as st
from src.faq import answer
from src.theme import apply_theme
from src.chat_widget import render_chat_widget

st.set_page_config(page_title="Chatbot | Sahulat FraudGuard", page_icon="🛡️", layout="wide")
apply_theme()
from src.navbar import render_navbar 
render_navbar()

GREETING = ("assistant", "Hi! I am the FraudGuard Assistant. Ask me anything about the Sahulat FraudGuard project.")

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Unbounded:wght@600;700&family=Space+Grotesk:wght@500;600;700&family=Outfit:wght@400;500;600&display=swap');
@property --cb-ang{syntax:'<angle>';inherits:false;initial-value:0deg;}
:root{--cb-p1:#7c3aed;--cb-p2:#a855f7;--cb-p3:#e879f9;--cb-line:rgba(168,85,247,.26);--cb-muted:#b4a8d6;
  --cb-ease:cubic-bezier(.2,.8,.2,1);--cb-spring:cubic-bezier(.34,1.56,.64,1);}
.stApp{background:radial-gradient(1000px 600px at 82% -10%,rgba(124,58,237,.36),transparent 60%),
  radial-gradient(800px 600px at -8% 30%,rgba(232,121,249,.14),transparent 55%),#05030b;}
[data-testid="stAppViewContainer"],[data-testid="stMain"]{background:transparent!important;}
[data-testid="stHeader"]{background:transparent;}
.block-container{position:relative;z-index:1;max-width:960px;padding-top:1.2rem;padding-bottom:7rem;font-family:'Outfit',sans-serif;}
::selection{background:#a855f7;color:#fff;}

/* ---------- living background ---------- */
.cb-bg{position:fixed;inset:0;z-index:-1;pointer-events:none;overflow:hidden;}
.cb-au{position:absolute;border-radius:50%;filter:blur(90px);opacity:.5;}
.cb-au.a{width:480px;height:480px;left:-120px;top:12%;background:#6d28d9;animation:cb-drift 18s ease-in-out infinite;}
.cb-au.b{width:420px;height:420px;right:-100px;top:42%;background:#c026d3;opacity:.26;animation:cb-drift 22s ease-in-out infinite reverse;}
.cb-floor{position:absolute;left:-50%;right:-50%;bottom:-8vh;height:44vh;opacity:.3;transform:perspective(420px) rotateX(62deg);transform-origin:50% 100%;
  background-image:linear-gradient(rgba(168,85,247,.55) 1px,transparent 1px),linear-gradient(90deg,rgba(168,85,247,.55) 1px,transparent 1px);
  background-size:64px 64px;animation:cb-floor 3.2s linear infinite;
  -webkit-mask-image:linear-gradient(to top,#000,transparent 85%);mask-image:linear-gradient(to top,#000,transparent 85%);}

/* ---------- hero ---------- */
.cb-hero{position:relative;overflow:hidden;display:grid;grid-template-columns:auto 1fr;gap:24px;align-items:center;padding:30px 34px;border-radius:28px;
  border:1.5px solid transparent;color:#f4efff;font-family:'Outfit',sans-serif;
  background:linear-gradient(135deg,#1b0e3b,#0c071a 70%) padding-box,
    conic-gradient(from var(--cb-ang),var(--cb-p1),var(--cb-p3),transparent 40%,var(--cb-p2)) border-box;
  box-shadow:0 40px 80px -50px var(--cb-p1);animation:cb-rise .8s var(--cb-ease) both,cb-rot 8s linear infinite;}
.cb-hero::before{content:"";position:absolute;width:340px;height:340px;right:-90px;top:-150px;border-radius:50%;
  background:radial-gradient(circle,rgba(168,85,247,.38),transparent 65%);pointer-events:none;}
.cb-orb{position:relative;width:96px;height:96px;display:grid;place-items:center;perspective:500px;}
.cb-orb .r{position:absolute;inset:0;border-radius:50%;border:2.5px solid transparent;
  background:conic-gradient(from 0deg,transparent 0,var(--cb-p3) 35%,transparent 65%) border-box;
  -webkit-mask:linear-gradient(#fff 0 0) padding-box,linear-gradient(#fff 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#fff 0 0) padding-box,linear-gradient(#fff 0 0);mask-composite:exclude;
  animation:cb-o1 7s linear infinite;}
.cb-orb .r.b{inset:10px;background:conic-gradient(from 120deg,transparent 0,#60a5fa 35%,transparent 65%) border-box;animation:cb-o2 5.5s linear infinite;}
.cb-orb .c{position:relative;width:52px;height:52px;border-radius:17px;display:grid;place-items:center;font-size:26px;
  background:linear-gradient(135deg,var(--cb-p1),var(--cb-p3));box-shadow:0 0 36px -4px var(--cb-p2);animation:cb-bob 4.5s ease-in-out infinite;}
.cb-tag{display:inline-flex;align-items:center;gap:8px;padding:6px 14px;border-radius:999px;font-size:.72rem;font-weight:600;letter-spacing:.16em;text-transform:uppercase;
  color:#d9f99d;background:rgba(52,211,153,.10);border:1px solid rgba(52,211,153,.35);}
.cb-tag i{width:8px;height:8px;border-radius:50%;background:#34d399;animation:cb-ping 1.6s ease-out infinite;}
.cb-hero h2{margin:12px 0 6px;font-family:'Unbounded',sans-serif;font-weight:700;font-size:clamp(1.3rem,2.8vw,1.9rem);line-height:1.15;letter-spacing:-.6px;
  background:linear-gradient(95deg,#fff 10%,#d8b4fe 45%,#f0abfc 70%,#fff);background-size:230% 100%;-webkit-background-clip:text;
  -webkit-text-fill-color:transparent;animation:cb-shine 7s linear infinite;}
.cb-hero p{margin:0;color:var(--cb-muted);line-height:1.65;max-width:62ch;}
@media(max-width:720px){.cb-hero{grid-template-columns:1fr;padding:24px;}.cb-orb{display:none;}}

/* ---------- status row ---------- */
.cb-status{display:flex;align-items:center;gap:10px;flex-wrap:wrap;color:var(--cb-muted);font-size:.88rem;padding-top:8px;}
.cb-status b{color:#f4efff;font-weight:600;}
.cb-dot{width:9px;height:9px;border-radius:50%;background:#34d399;box-shadow:0 0 12px #34d399;animation:cb-ping 1.8s ease-out infinite;}
.cb-lbl{margin:18px 0 8px;font-family:'Space Grotesk',sans-serif;font-size:.74rem;font-weight:600;letter-spacing:.18em;text-transform:uppercase;color:var(--cb-muted);}

/* ---------- suggestion chips (secondary buttons inside the keyed container) ---------- */
.st-key-chips .stButton>button{border-radius:14px;padding:.55rem .9rem;font-size:.88rem;font-weight:500;color:#ead9ff;text-align:left;
  background:rgba(18,11,36,.72);border:1px solid var(--cb-line);backdrop-filter:blur(8px);
  transition:transform .3s var(--cb-spring),background .3s,border-color .3s,box-shadow .3s;}
.st-key-chips .stButton>button:hover{transform:translateY(-3px) scale(1.02);color:#fff;border-color:var(--cb-p3);
  background:linear-gradient(120deg,rgba(124,58,237,.45),rgba(232,121,249,.25));box-shadow:0 14px 26px -14px var(--cb-p2);}
.st-key-chips .stButton>button:active{transform:scale(.97);}
.st-key-clear .stButton>button{border-radius:12px;font-weight:600;font-size:.85rem;color:#ead9ff;background:rgba(255,255,255,.04);border:1px solid var(--cb-line);
  transition:transform .25s var(--cb-spring),border-color .25s,background .25s;}
.st-key-clear .stButton>button:hover{transform:translateY(-2px);border-color:#f43f5e;background:rgba(244,63,94,.12);color:#fff;}

/* ---------- chat bubbles ---------- */
[data-testid="stChatMessage"]{position:relative;margin:0 14% 14px 0;padding:16px 20px;border-radius:22px;background:rgba(18,11,36,.74);
  border:1px solid var(--cb-line);backdrop-filter:blur(12px);color:#f4efff;font-family:'Outfit',sans-serif;line-height:1.65;
  animation:cb-pop .45s var(--cb-spring) both;transition:transform .3s var(--cb-ease),border-color .3s,box-shadow .3s;}
[data-testid="stChatMessage"]::before{content:"";position:absolute;left:0;top:16px;bottom:16px;width:3px;border-radius:99px;background:linear-gradient(var(--cb-p1),var(--cb-p3));}
[data-testid="stChatMessage"]:hover{transform:translateY(-2px);border-color:var(--cb-p2);box-shadow:0 18px 34px -24px var(--cb-p2);}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]){flex-direction:row-reverse;margin:0 0 14px 14%;
  background:linear-gradient(135deg,rgba(124,58,237,.6),rgba(232,121,249,.30));border-color:rgba(232,121,249,.5);}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"])::before{left:auto;right:0;}
[data-testid="stChatMessage"] p{margin:0;}
[data-testid^="stChatMessageAvatar"]{width:42px;height:42px;border-radius:14px;background:linear-gradient(135deg,var(--cb-p1),var(--cb-p3));
  box-shadow:0 10px 22px -10px var(--cb-p2);}
.cb-typing{display:inline-flex;gap:6px;padding:6px 2px;}
.cb-typing span{width:9px;height:9px;border-radius:50%;background:var(--cb-p3);animation:cb-bounce 1.1s ease-in-out infinite;}
.cb-typing span:nth-child(2){animation-delay:.15s}.cb-typing span:nth-child(3){animation-delay:.3s}

/* ---------- input bar ---------- */
[data-testid="stBottom"]{background:linear-gradient(to top,#05030b 45%,transparent);}
[data-testid="stBottom"]>div{background:transparent;}
[data-testid="stChatInput"]{border-radius:20px;border:1.5px solid var(--cb-line);background:rgba(18,11,36,.9);transition:border-color .3s,box-shadow .3s;}
[data-testid="stChatInput"]:focus-within{border-color:var(--cb-p3);box-shadow:0 0 0 4px rgba(168,85,247,.18),0 0 46px -10px var(--cb-p2);}
[data-testid="stChatInput"] textarea{color:#f4efff;font-family:'Outfit',sans-serif;}
[data-testid="stChatInputSubmitButton"]{background:linear-gradient(135deg,var(--cb-p1),var(--cb-p3));color:#fff;border-radius:13px;transition:transform .25s var(--cb-spring),box-shadow .25s;}
[data-testid="stChatInputSubmitButton"]:hover{transform:scale(1.1) rotate(-6deg);box-shadow:0 10px 22px -8px var(--cb-p2);}
[data-testid="stExpander"]{border:1px solid var(--cb-line);border-radius:16px;background:rgba(18,11,36,.6);}

@keyframes cb-rise{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}
@keyframes cb-pop{from{opacity:0;transform:translateY(14px) scale(.96)}to{opacity:1;transform:none}}
@keyframes cb-drift{0%,100%{transform:translate(0,0) scale(1)}50%{transform:translate(60px,-40px) scale(1.15)}}
@keyframes cb-floor{to{background-position:0 64px}}
@keyframes cb-rot{to{--cb-ang:360deg}}
@keyframes cb-shine{to{background-position:230% 0}}
@keyframes cb-ping{0%{box-shadow:0 0 0 0 rgba(52,211,153,.7)}100%{box-shadow:0 0 0 12px rgba(52,211,153,0)}}
@keyframes cb-o1{from{transform:rotateX(68deg) rotateZ(0)}to{transform:rotateX(68deg) rotateZ(360deg)}}
@keyframes cb-o2{from{transform:rotateY(68deg) rotateZ(0)}to{transform:rotateY(68deg) rotateZ(-360deg)}}
@keyframes cb-bob{0%,100%{transform:translateY(0) rotate(0)}50%{transform:translateY(-6px) rotate(4deg)}}
@keyframes cb-bounce{0%,80%,100%{transform:translateY(0);opacity:.5}40%{transform:translateY(-8px);opacity:1}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important;}}
</style>
"""

BG = '<div class="cb-bg"><div class="cb-au a"></div><div class="cb-au b"></div><div class="cb-floor"></div></div>'

HERO = (
    '<div class="cb-hero"><div class="cb-orb"><div class="r"></div><div class="r b"></div><div class="c">🛡️</div></div>'
    '<div><span class="cb-tag"><i></i>AI Assistant</span>'
    '<h2>Ask the FraudGuard Assistant</h2>'
    '<p>Ask about the model, threshold, recall, precision, PR-AUC, data, limitations or next steps. '
    'You can type below, or use the 🤖 button at the bottom right to talk by voice.</p></div></div>'
)

TYPING = '<div class="cb-typing"><span></span><span></span><span></span></div>'

TOPICS = [
    ("🧠", "Tell me about the model"), ("🎚️", "What is the threshold?"),
    ("🎯", "Explain recall"), ("🔬", "Explain precision"),
    ("📈", "What is PR-AUC?"), ("🗂️", "What data is used?"),
    ("⚠️", "What are the limitations?"), ("🚀", "What are the next steps?"),
]


def suggestion_chips():
    """Clickable starter questions. Returns the clicked question, or None."""
    clicked = None
    with st.container(key="chips"):
        cols = st.columns(4)
        for i, (icon, q) in enumerate(TOPICS):
            if cols[i % 4].button(f"{icon} {q}", key=f"chip{i}", use_container_width=True):
                clicked = q
    return clicked


def word_stream(text):
    words = str(text).split(" ")
    delay = min(0.03, 2.4 / max(len(words), 1))  # keep long answers from feeling slow
    for w in words:
        yield w + " "
        time.sleep(delay)


st.markdown(CSS + BG, unsafe_allow_html=True)
st.markdown(HERO, unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = [GREETING]

# ---- status row + clear button
info, clear = st.columns([4, 1])
with info:
    n_user = sum(1 for r, _ in st.session_state.messages if r == "user")
    st.markdown(f'<div class="cb-status"><span class="cb-dot"></span><b>Online</b> · {n_user} question{"s" if n_user != 1 else ""} asked</div>',
                unsafe_allow_html=True)
with clear:
    with st.container(key="clear"):
        if st.button("🗑 Clear chat", use_container_width=True):
            st.session_state.messages = [GREETING]
            st.rerun()

# ---- suggested questions (open at the start, tucked into an expander afterwards)
if len(st.session_state.messages) <= 1:
    st.markdown('<div class="cb-lbl">Try asking</div>', unsafe_allow_html=True)
    clicked = suggestion_chips()
else:
    with st.expander("💡 Suggested questions"):
        clicked = suggestion_chips()

st.write("")
for role, text in st.session_state.messages:
    with st.chat_message(role, avatar="🛡️" if role == "assistant" else "🙂"):
        st.write(text)

question = st.chat_input("Type your question here...") or clicked
if question:
    with st.chat_message("user", avatar="🙂"):
        st.write(question)
    with st.chat_message("assistant", avatar="🛡️"):
        holder = st.empty()
        holder.markdown(TYPING, unsafe_allow_html=True)
        reply = answer(question)
        time.sleep(0.6)  # short "thinking" pause so the typing dots are visible
        holder.empty()
        st.write_stream(word_stream(reply))
    st.session_state.messages.append(("user", question))
    st.session_state.messages.append(("assistant", reply))
    st.rerun()

render_chat_widget()