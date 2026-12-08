import html
import math
import time
import uuid

import altair as alt
import pandas as pd
import streamlit as st

from src.auth_ui import check_login
from src.chat_widget import render_chat_widget
from src.database import init_db, save_prediction, fetch_history
from src.explain import explain_one
from src.logger import get_logger, LOG_PATH
from src.predict import (
    ALLOWED_METHODS, MODEL_VERSION, load_model,
    predict_batch, predict_one, validate_input,
)

log = get_logger("app")


@st.cache_resource
def get_model():
    return load_model()


st.set_page_config(page_title="Sahulat FraudGuard", page_icon="🛡️", layout="wide")


# ====================================================================== CSS
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Unbounded:wght@600;700&family=Space+Grotesk:wght@500;600;700&family=Outfit:wght@400;500;600&display=swap');
:root{
  --bg:#05030b; --panel:rgba(18,11,36,.72); --panel2:#0d0818; --line:rgba(168,85,247,.24);
  --text:#f4efff; --muted:#a99fc8; --p1:#7c3aed; --p2:#a855f7; --p3:#e879f9; --pink:#f43f5e; --ok:#34d399;
  --ease:cubic-bezier(.2,.8,.2,1); --spring:cubic-bezier(.34,1.56,.64,1);
}
@property --ang{syntax:'<angle>';inherits:false;initial-value:0deg;}
@property --n{syntax:'<integer>';inherits:false;initial-value:0;}
html,body,.stApp,[class*="css"]{font-family:'Outfit',sans-serif;color:var(--text);font-variant-numeric:tabular-nums;}
h1,h2,h3,h4{font-family:'Space Grotesk',sans-serif!important;}
.stApp{background:radial-gradient(1000px 600px at 80% -10%,rgba(124,58,237,.34),transparent 60%),
  radial-gradient(900px 600px at -10% 20%,rgba(232,121,249,.16),transparent 55%),var(--bg);}
[data-testid="stAppViewContainer"],[data-testid="stMain"]{background:transparent!important;}
header[data-testid="stHeader"]{background:transparent;}
#MainMenu,footer{visibility:hidden;}
.block-container{position:relative;z-index:1;max-width:1240px;padding-top:1rem;}
:focus-visible{outline:2px solid var(--p3)!important;outline-offset:2px;}

/* ---------- living background ---------- */
.bg{position:fixed;inset:0;z-index:-1;pointer-events:none;overflow:hidden;}
.au{position:absolute;border-radius:50%;filter:blur(90px);opacity:.55;}
.au1{width:520px;height:520px;left:-120px;top:10%;background:#6d28d9;animation:float 18s ease-in-out infinite;}
.au2{width:460px;height:460px;right:-100px;top:35%;background:#c026d3;opacity:.30;animation:float 22s ease-in-out infinite reverse;}
.floor{position:absolute;left:-50%;right:-50%;bottom:-8vh;height:48vh;opacity:.38;transform:perspective(420px) rotateX(62deg);transform-origin:50% 100%;
  background-image:linear-gradient(rgba(168,85,247,.55) 1px,transparent 1px),linear-gradient(90deg,rgba(168,85,247,.55) 1px,transparent 1px);
  background-size:64px 64px;animation:floor 3.2s linear infinite;
  -webkit-mask-image:linear-gradient(to top,#000,transparent 85%);mask-image:linear-gradient(to top,#000,transparent 85%);}
.bg i{position:absolute;bottom:-10px;border-radius:50%;background:#e9d5ff;box-shadow:0 0 12px 2px rgba(232,121,249,.8);animation:up linear infinite;}

/* ---------- shared text + orbit ---------- */
.grad{background:linear-gradient(95deg,#fff 10%,#d8b4fe 45%,#f0abfc 70%,#fff);background-size:230% 100%;
  -webkit-background-clip:text;-webkit-text-fill-color:transparent;animation:shine 7s linear infinite;}
.sub{font-family:'Space Grotesk',sans-serif;font-size:1.15rem;font-weight:600;color:#e9d5ff;margin:0 0 8px;}

/* ---------- hero ---------- */
.hero{position:relative;overflow:hidden;display:grid;grid-template-columns:1.25fr .75fr;gap:20px;align-items:center;
  padding:46px 48px;border-radius:30px;margin-bottom:16px;min-height:340px;
  background:linear-gradient(135deg,rgba(40,16,86,.78),rgba(12,7,26,.80) 55%,rgba(66,20,104,.70));
  border:1px solid var(--line);backdrop-filter:blur(14px);animation:rise .9s var(--ease) both;
  transition:transform .5s var(--ease),box-shadow .5s;}
.hero:hover{transform:perspective(1200px) rotateX(1.2deg) translateY(-3px);box-shadow:0 40px 80px -40px var(--p1);}
.live{display:inline-flex;align-items:center;gap:9px;padding:6px 14px;border-radius:999px;font-size:.74rem;font-weight:600;
  letter-spacing:.16em;text-transform:uppercase;color:#d9f99d;background:rgba(52,211,153,.10);border:1px solid rgba(52,211,153,.35);}
.live i{width:8px;height:8px;border-radius:50%;background:var(--ok);animation:ping 1.6s ease-out infinite;}
.hero h1{margin:18px 0 10px;font-family:'Unbounded',sans-serif!important;font-weight:700;font-size:clamp(1.9rem,4.2vw,3.2rem);line-height:1.08;letter-spacing:-1px;
  background:linear-gradient(95deg,#fff 10%,#d8b4fe 45%,#f0abfc 70%,#fff);background-size:230% 100%;-webkit-background-clip:text;
  -webkit-text-fill-color:transparent;animation:shine 7s linear infinite;}
.hero .sub{margin:0 0 8px;}
.hero p{margin:0;color:var(--muted);max-width:58ch;line-height:1.6;}
.orbit{position:relative;width:270px;height:270px;margin:auto;perspective:900px;transform-style:preserve-3d;}
.ring{position:absolute;inset:0;border-radius:50%;border:3px solid transparent;background:conic-gradient(from 0deg,transparent 0,var(--p3) 35%,transparent 65%) border-box;
  -webkit-mask:linear-gradient(#fff 0 0) padding-box,linear-gradient(#fff 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#fff 0 0) padding-box,linear-gradient(#fff 0 0);mask-composite:exclude;}
.r1{animation:o1 9s linear infinite;}
.r2{inset:22px;background:conic-gradient(from 90deg,transparent 0,#60a5fa 35%,transparent 65%) border-box;animation:o2 7s linear infinite;}
.r3{inset:46px;background:conic-gradient(from 180deg,transparent 0,var(--p2) 40%,transparent 70%) border-box;animation:o3 11s linear infinite;}
.core{position:absolute;inset:88px;border-radius:34px;display:grid;place-items:center;font-size:54px;
  background:linear-gradient(135deg,var(--p1),var(--p3));box-shadow:0 0 0 8px rgba(168,85,247,.14),0 0 70px -6px var(--p2);animation:bob 5s ease-in-out infinite;}
.orbit.sm{width:200px;height:200px;margin:0 0 18px 0;}
.orbit.sm .core{inset:64px;font-size:40px;}
.orbit.sm .r2{inset:16px;}
.orbit.sm .r3{inset:34px;}
@media(max-width:860px){.hero{grid-template-columns:1fr;padding:30px 24px;}.orbit{display:none;}}

/* ---------- welcome screen ---------- */
.welcome{text-align:center;max-width:820px;margin:4vh auto 18px;padding:46px 48px;border-radius:30px;
  border:1px solid var(--line);background:linear-gradient(135deg,rgba(40,16,86,.78),rgba(12,7,26,.80));animation:rise .9s var(--ease) both;}
.welcome p{color:var(--muted);margin:0 auto 16px;}
.welcome .type{font-size:2.6rem;margin:16px 0 8px;font-family:'Unbounded',sans-serif!important;}
.boot{display:flex;gap:18px;justify-content:center;flex-wrap:wrap;margin-top:18px;font-size:.8rem;color:#a7f3d0;letter-spacing:.06em;}
.boot div::before{content:"● ";color:#34d399;}
.feats{display:grid;grid-template-columns:repeat(2,1fr);gap:14px;max-width:820px;margin:0 auto 22px;}
.feat{padding:20px;border-radius:20px;background:var(--panel);border:1px solid var(--line);backdrop-filter:blur(12px);transition:transform .35s var(--ease),border-color .3s;}
.feat:hover{transform:translateY(-4px);border-color:var(--p2);}
.feat b{display:block;font-family:'Space Grotesk',sans-serif;font-size:1.1rem;margin-top:10px;}
.feat span{display:block;color:var(--muted);font-size:.9rem;margin-top:4px;}
.fi{font-size:1.8rem;}
@media(max-width:800px){.feats{grid-template-columns:1fr;}.welcome{padding:28px;}}

/* ---------- marquee + stat strip ---------- */
.marq{overflow:hidden;margin:6px 0 18px;padding:12px 0;border-block:1px solid var(--line);
  -webkit-mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent);mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent);}
.marq div{display:flex;gap:44px;width:max-content;animation:marq 30s linear infinite;}
.marq span{font-family:'Space Grotesk',sans-serif;font-size:.8rem;font-weight:600;letter-spacing:.22em;text-transform:uppercase;color:var(--muted);white-space:nowrap;}
.marq span::before{content:"◆";color:var(--p3);margin-right:44px;}
.strip,.kpis{display:grid;gap:12px;margin:0 0 20px;}
.strip{grid-template-columns:repeat(4,1fr);}
.kpis{grid-template-columns:repeat(3,1fr);}
@media(max-width:860px){.strip{grid-template-columns:repeat(2,1fr);}.kpis{grid-template-columns:1fr;}}
.kpi{position:relative;overflow:hidden;background:var(--panel);backdrop-filter:blur(12px);border:1px solid var(--line);border-radius:20px;padding:18px 22px;
  animation:rise .6s var(--ease) both;transition:transform .35s var(--ease),border-color .3s,box-shadow .35s;}
.kpi:nth-child(2){animation-delay:.07s}.kpi:nth-child(3){animation-delay:.14s}.kpi:nth-child(4){animation-delay:.21s}
.kpi::after{content:"";position:absolute;inset:0;pointer-events:none;background:linear-gradient(120deg,transparent 30%,rgba(232,121,249,.18),transparent 70%);
  transform:translateX(-120%);transition:transform .8s var(--ease);}
.kpi:hover{transform:perspective(800px) rotateX(4deg) translateY(-6px);border-color:var(--p2);box-shadow:0 24px 40px -22px var(--p2);}
.kpi:hover::after{transform:translateX(120%);}
.kpi small{color:var(--muted);font-size:.74rem;letter-spacing:.12em;text-transform:uppercase;font-weight:600;}
.kpi b{display:block;font-family:'Space Grotesk',sans-serif;font-size:1.9rem;font-weight:700;margin-top:6px;}
.cnt{--n:var(--to);counter-reset:n var(--n);animation:count 1.4s var(--ease) both;}
.cnt::after{content:counter(n);}
.cnt.pct::after{content:counter(n) "%";}

/* ---------- headings + panels ---------- */
.sec{margin:4px 0 14px;}
.sec h3{margin:0;font-size:1.2rem;font-weight:700;}
.sec p{margin:3px 0 0;color:var(--muted);font-size:.9rem;}
.panel{background:var(--panel);backdrop-filter:blur(12px);border:1px solid var(--line);border-radius:24px;padding:22px 24px;}
.idle,.scan{display:grid;place-items:center;text-align:center;min-height:400px;}
.radar{position:relative;width:200px;height:200px;border-radius:50%;border:1px solid var(--line);margin:0 auto 20px;
  background:repeating-radial-gradient(circle,transparent 0 31px,rgba(168,85,247,.28) 32px 33px);box-shadow:0 0 60px -14px var(--p2);}
.radar::before{content:"";position:absolute;inset:0;border-radius:50%;background:conic-gradient(from 0deg,rgba(232,121,249,.6),transparent 28%);animation:spin 3s linear infinite;}
.radar::after{content:"";position:absolute;left:50%;top:50%;width:10px;height:10px;margin:-5px;border-radius:50%;background:var(--p3);box-shadow:0 0 16px var(--p3);}
.idle h4,.scan h4{margin:0;font-size:1.2rem;}
.idle p{margin:6px auto 0;color:var(--muted);max-width:34ch;}
.chk{list-style:none;margin:16px auto 0;padding:0;text-align:left;display:inline-block;}
.chk li{display:flex;align-items:center;gap:10px;padding:5px 0;color:var(--muted);opacity:0;animation:fade .4s var(--ease) forwards;}
.chk li::before{content:"✓";width:20px;height:20px;border-radius:50%;display:grid;place-items:center;font-size:.7rem;color:#05030b;background:var(--p3);}
.chk li:nth-child(1){animation-delay:.1s}.chk li:nth-child(2){animation-delay:.4s}.chk li:nth-child(3){animation-delay:.7s}.chk li:nth-child(4){animation-delay:1s}

/* ---------- verdict + gauge ---------- */
.verdict{--c:var(--ok);position:relative;overflow:hidden;border-radius:26px;padding:26px 28px;border:1.5px solid transparent;
  background:linear-gradient(150deg,color-mix(in srgb,var(--c) 20%,#0d0818),#0d0818 70%) padding-box,
    conic-gradient(from var(--ang),var(--c),transparent 30%,var(--c) 62%,transparent) border-box;
  animation:pop .7s var(--spring) both,rot 5s linear infinite;}
.verdict.flag{--c:var(--pink);box-shadow:0 30px 70px -36px var(--pink);}
.beam{position:absolute;left:0;right:0;height:90px;top:-90px;pointer-events:none;
  background:linear-gradient(to bottom,transparent,color-mix(in srgb,var(--c) 35%,transparent),transparent);animation:beam 1.6s var(--ease) .1s 1 both;}
.vgrid{display:grid;grid-template-columns:1fr 1fr;gap:10px;align-items:center;}
@media(max-width:760px){.vgrid{grid-template-columns:1fr;}}
.ic{width:60px;height:60px;border-radius:18px;display:grid;place-items:center;font-size:30px;background:var(--c);box-shadow:0 14px 30px -10px var(--c);}
.flag .ic{animation:shake .7s .6s both;}
.verdict h2{margin:16px 0 4px;font-size:2.1rem;font-weight:700;letter-spacing:-.6px;}
.verdict p{margin:0;color:var(--muted);}
.chips{display:flex;gap:8px;flex-wrap:wrap;margin-top:16px;}
.chip{padding:6px 14px;border-radius:10px;font-size:.84rem;font-weight:500;background:rgba(168,85,247,.14);border:1px solid var(--line);color:#ead9ff;}
.gauge{width:100%;max-width:340px;display:block;margin:0 auto;overflow:visible;}
.arc{stroke-dashoffset:var(--off);animation:draw 1.5s var(--ease) .15s both;}
.needle{transform-origin:120px 130px;transform:rotate(var(--a));animation:swing 1.5s var(--spring) .15s both;}
.gnum{text-align:center;margin-top:-4px;}
.gnum b{display:block;font-family:'Space Grotesk',sans-serif;font-size:2.2rem;color:var(--c);}
.gnum span{font-size:.78rem;color:var(--muted);letter-spacing:.06em;}

/* ---------- Streamlit widgets ---------- */
[data-testid="stSidebar"]{background:linear-gradient(180deg,#0d0719,#07040e);border-right:1px solid var(--line);}
.brand{display:flex;gap:10px;align-items:center;margin-bottom:10px;font-family:'Space Grotesk',sans-serif;font-weight:700;font-size:1.1rem;}
.brand i{font-style:normal;width:36px;height:36px;border-radius:11px;display:grid;place-items:center;background:linear-gradient(135deg,var(--p1),var(--p3));}
[data-testid="stMetric"]{background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:12px 16px;}
.stTabs [data-baseweb="tab-list"]{gap:6px;padding:6px;width:fit-content;max-width:100%;border-radius:18px;background:rgba(255,255,255,.04);border:1px solid var(--line);}
.stTabs [data-baseweb="tab"]{padding:10px 22px;border-radius:13px;color:var(--muted);font-weight:600;transition:color .25s,background .3s,transform .3s var(--spring),box-shadow .3s;}
.stTabs [data-baseweb="tab"]:hover{color:#fff;transform:translateY(-2px);background:rgba(168,85,247,.12);}
.stTabs [aria-selected="true"]{color:#fff!important;background:linear-gradient(110deg,var(--p1),var(--p3));box-shadow:0 10px 24px -10px var(--p2);}
.stTabs [data-baseweb="tab-highlight"],.stTabs [data-baseweb="tab-border"]{display:none;}
.stTabs [data-baseweb="tab-panel"]{padding-top:22px;animation:fade .45s var(--ease) both;}
.stButton>button,[data-testid="stFormSubmitButton"]>button{position:relative;overflow:hidden;border:0;border-radius:14px;color:#fff;font-weight:700;font-size:1rem;
  padding:.75rem 1.8rem;background:linear-gradient(110deg,var(--p1),var(--p3),var(--p1));background-size:220% 100%;
  transition:transform .3s var(--spring),box-shadow .3s,background-position .7s;}
.stButton>button:hover,[data-testid="stFormSubmitButton"]>button:hover{transform:translateY(-3px) scale(1.03);background-position:100% 0;box-shadow:0 18px 32px -14px var(--p2);color:#fff;}
.stButton>button:active,[data-testid="stFormSubmitButton"]>button:active{transform:scale(.97);}
[data-testid="stForm"]{border:1.5px solid transparent;border-radius:24px;padding:24px;
  background:linear-gradient(var(--panel2),var(--panel2)) padding-box,conic-gradient(from var(--ang),var(--p1),var(--p3),transparent 40%,var(--p1)) border-box;animation:rot 7s linear infinite;}
[data-testid="stFileUploaderDropzone"]{background:var(--panel);border:1.5px dashed var(--p2);border-radius:20px;padding:26px;transition:box-shadow .3s,transform .3s var(--ease);}
[data-testid="stFileUploaderDropzone"]:hover{box-shadow:0 0 40px -10px var(--p2);transform:translateY(-3px);}
[data-testid="stDataFrame"]{border:1px solid var(--line);border-radius:16px;overflow:hidden;}
[data-testid="stAlert"]{border-radius:16px;border:1px solid var(--line);animation:fade .4s var(--ease) both;}
[data-baseweb="input"],[data-baseweb="select"]>div,[data-baseweb="base-input"]{border-radius:12px!important;}
pre{background:rgba(8,4,16,.9)!important;border:1px solid var(--line);border-radius:16px!important;}

@keyframes rise{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}
@keyframes fade{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
@keyframes pop{from{opacity:0;transform:scale(.86) translateY(22px)}to{opacity:1;transform:none}}
@keyframes float{0%,100%{transform:translate(0,0) scale(1)}50%{transform:translate(60px,-40px) scale(1.15)}}
@keyframes floor{to{background-position:0 64px}}
@keyframes up{from{transform:translateY(0);opacity:0}10%{opacity:.9}to{transform:translateY(-110vh);opacity:0}}
@keyframes shine{to{background-position:230% 0}}
@keyframes ping{0%{box-shadow:0 0 0 0 rgba(52,211,153,.7)}100%{box-shadow:0 0 0 12px rgba(52,211,153,0)}}
@keyframes o1{from{transform:rotateX(68deg) rotateZ(0)}to{transform:rotateX(68deg) rotateZ(360deg)}}
@keyframes o2{from{transform:rotateY(68deg) rotateZ(0)}to{transform:rotateY(68deg) rotateZ(-360deg)}}
@keyframes o3{from{transform:rotateX(24deg) rotateY(24deg) rotateZ(0)}to{transform:rotateX(24deg) rotateY(24deg) rotateZ(360deg)}}
@keyframes bob{0%,100%{transform:translateY(0) rotate(0)}50%{transform:translateY(-10px) rotate(4deg)}}
@keyframes marq{to{transform:translateX(-50%)}}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes rot{to{--ang:360deg}}
@keyframes beam{to{transform:translateY(420px);opacity:0}}
@keyframes draw{from{stroke-dashoffset:282.74}}
@keyframes swing{from{transform:rotate(-90deg)}}
@keyframes shake{0%,100%{transform:none}20%{transform:rotate(-14deg)}40%{transform:rotate(11deg)}60%{transform:rotate(-8deg)}80%{transform:rotate(4deg)}}
@keyframes count{from{--n:0}to{--n:var(--to)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important;}}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

particles = "".join(
    f'<i style="left:{(i * 37) % 100}%;width:{2 + (i % 3) * 2}px;height:{2 + (i % 3) * 2}px;'
    f'animation-duration:{12 + (i * 5) % 14}s;animation-delay:-{(i * 3) % 12}s"></i>'
    for i in range(22)
)
st.markdown(f'<div class="bg"><div class="au au1"></div><div class="au au2"></div><div class="floor"></div>{particles}</div>',
            unsafe_allow_html=True)


# ====================================================================== LOGIN GATE
# Login, signup aur welcome screen src/auth_ui.py mein hain.
if not check_login():
    st.stop()


# ====================================================================== helpers
def head(title, sub=""):
    st.markdown(f'<div class="sec"><h3>{html.escape(title)}</h3><p>{html.escape(sub)}</p></div>', unsafe_allow_html=True)


def kpi(label, value, pct=False):
    return (f'<div class="kpi"><small>{html.escape(label)}</small>'
            f'<b class="cnt{" pct" if pct else ""}" style="--to:{int(value)}"></b></div>')


def kpi_text(label, text):
    return f'<div class="kpi"><small>{html.escape(label)}</small><b>{html.escape(str(text))}</b></div>'


def gauge(score, thr, color):
    """Semicircle risk gauge: arc fills to the score, needle points at it, white tick marks the threshold."""
    s = max(0.0, min(1.0, float(score)))
    t = max(0.0, min(1.0, float(thr)))
    ta = math.pi * (1 - t)
    x1, y1 = 120 + 70 * math.cos(ta), 130 - 70 * math.sin(ta)
    x2, y2 = 120 + 104 * math.cos(ta), 130 - 104 * math.sin(ta)
    lx, ly = 120 + 120 * math.cos(ta), 130 - 120 * math.sin(ta)
    path = "M30 130A90 90 0 0 1 210 130"
    return (
        '<svg class="gauge" viewBox="0 0 240 150">'
        '<defs><linearGradient id="gg" x1="0" x2="1"><stop offset="0" stop-color="#7c3aed"/>'
        '<stop offset=".55" stop-color="#e879f9"/><stop offset="1" stop-color="#f43f5e"/></linearGradient></defs>'
        f'<path d="{path}" fill="none" stroke="rgba(255,255,255,.08)" stroke-width="16" stroke-linecap="round"/>'
        f'<path class="arc" d="{path}" fill="none" stroke="url(#gg)" stroke-width="16" stroke-linecap="round" '
        f'stroke-dasharray="282.74" style="--off:{282.74 * (1 - s):.2f}"/>'
        f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#fff" stroke-width="3" stroke-linecap="round"/>'
        f'<text x="{lx:.1f}" y="{ly:.1f}" fill="#a99fc8" font-size="10" text-anchor="middle">T</text>'
        f'<g class="needle" style="--a:{s * 180 - 90:.1f}deg"><line x1="120" y1="130" x2="120" y2="58" stroke="#fff" '
        f'stroke-width="3" stroke-linecap="round"/><circle cx="120" cy="130" r="9" fill="#fff"/>'
        f'<circle cx="120" cy="130" r="4" fill="{color}"/></g></svg>'
    )


def style_chart(ch, height=240):
    return (ch.properties(height=height).configure(background="transparent").configure_view(strokeWidth=0)
            .configure_axis(labelColor="#a99fc8", titleColor="#a99fc8", gridColor="rgba(168,85,247,.14)",
                            domainColor="rgba(168,85,247,.2)", tickColor="rgba(168,85,247,.2)", labelFont="Outfit")
            .configure_legend(labelColor="#a99fc8", labelFont="Outfit", title=None, orient="bottom"))


# ====================================================================== dashboard
init_db()
model, threshold = get_model()
rows_all = fetch_history(100)

st.sidebar.markdown('<div class="brand"><i>🛡️</i>FraudGuard</div>', unsafe_allow_html=True)
st.sidebar.caption(f"Signed in as {st.session_state.get('username', '')}")
st.sidebar.metric("Decision threshold", f"{threshold:.4f}")
st.sidebar.caption(f"Model: {MODEL_VERSION}")
if st.sidebar.button("Logout"):
    for key in ("authenticated", "welcomed", "username"):
        st.session_state.pop(key, None)
    log.info("Logout")
    st.rerun()

st.markdown(
    '<div class="hero"><div>'
    '<span class="live"><i></i>System online</span>'
    '<h1>Sahulat FraudGuard AI</h1>'
    '<div class="sub">Payment Risk Monitor</div>'
    '<p>This is a decision-support tool. It does not give a guaranteed fraud verdict; it shows a risk score and a flag.</p>'
    '</div><div class="orbit"><div class="ring r1"></div><div class="ring r2"></div><div class="ring r3"></div>'
    '<div class="core">🛡️</div></div></div>',
    unsafe_allow_html=True,
)

items = ["Single payment scoring", "Bulk CSV analysis", "Threshold based flags", "Full audit history", "Live system logs", "Decision support"]
marq = "".join(f"<span>{t}</span>" for t in items * 4)
st.markdown(f'<div class="marq"><div>{marq}</div></div>', unsafe_allow_html=True)

_n = len(rows_all) if rows_all else 0
_f = sum(1 for r in rows_all if int(r["predicted_label"]) == 1) if rows_all else 0
st.markdown(
    '<div class="strip">' + kpi_text("Threshold", f"{threshold:.4f}") + kpi_text("Model", MODEL_VERSION)
    + kpi("Recent predictions", _n) + kpi("Flag rate", round(100 * _f / _n) if _n else 0, pct=True) + '</div>',
    unsafe_allow_html=True,
)

tab_single, tab_csv, tab_history = st.tabs(["Single payment", "CSV upload", "History & logs"])

# ====================================================================== Single payment
with tab_single:
    left, right = st.columns([1, 1.2], gap="large")
    with left:
        head("Analyze a payment", "Enter the amount and method, then run the model.")
        with st.form("single_form"):
            amount = st.number_input("Amount (PKR)", min_value=0.0, value=5000.0, step=100.0)
            method = st.selectbox("Payment method", ALLOWED_METHODS)
            submitted = st.form_submit_button("Analyze", use_container_width=True)

    with right:
        slot = st.empty()
        if not submitted:
            slot.markdown('<div class="panel idle"><div><div class="radar"></div><h4>Awaiting a payment</h4>'
                          '<p>Submit the form and the live risk gauge will appear here.</p></div></div>', unsafe_allow_html=True)
        else:
            log.info("Single prediction requested method=%s", method)
            slot.markdown('<div class="panel scan"><div><div class="radar"></div><h4>Scanning transaction...</h4>'
                          '<ul class="chk"><li>Validating input</li><li>Preparing features</li><li>Scoring with the model</li>'
                          '<li>Applying the decision threshold</li></ul></div></div>', unsafe_allow_html=True)
            errors = validate_input(amount, method)
            if errors:
                slot.empty()
                for err in errors:
                    st.error(err)
                log.warning("Validation failed: %s", "; ".join(errors))
            else:
                label, score = predict_one(model, threshold, amount, method)
                time.sleep(1.3)  # short pause so the scan animation is visible in the demo
                flagged_now = label == 1
                color = "#f43f5e" if flagged_now else "#34d399"
                slot.markdown(
                    f'<div class="verdict{" flag" if flagged_now else ""}"><div class="beam"></div><div class="vgrid">'
                    f'<div><div class="ic">{"🚨" if flagged_now else "✅"}</div>'
                    f'<h2>{"FLAGGED" if flagged_now else "NOT FLAGGED"}</h2>'
                    f'<p>{"This payment needs review." if flagged_now else "This payment looks normal."}</p>'
                    f'<div class="chips"><span class="chip">PKR {amount:,.0f}</span>'
                    f'<span class="chip">{html.escape(str(method))}</span></div></div>'
                    f'<div>{gauge(score, threshold, color)}<div class="gnum"><b>{score:.4f}</b>'
                    f'<span>MODEL SCORE · THRESHOLD {threshold:.4f}</span></div></div></div></div>',
                    unsafe_allow_html=True,
                )
                st.caption("Model score (probability estimate). It is a model estimate, not a guaranteed risk value.")
                try:
                    ref = f"TXN-{uuid.uuid4().hex[:10].upper()}"
                    record_id = save_prediction(ref, method, amount, label, score, threshold, MODEL_VERSION)
                    st.info(f"Saved to history (record_id={record_id}).")
                except Exception:
                    st.error("Could not save the prediction. Please check the logs.")
                log.info("Single prediction completed label=%s", label)

                exp = explain_one(model, amount, method)
                with st.expander("Why this score?"):
                    st.caption(
                        "Positive value pushes the score towards FLAGGED, negative value pushes it towards NOT FLAGGED. "
                        "These are log-odds contributions, not exact probabilities."
                    )
                    df_exp = pd.DataFrame(exp["contributions"])
                    if not df_exp.empty:
                        st.bar_chart(df_exp.set_index("feature")[["contribution"]], horizontal=True)
                    st.caption(f"Intercept (base value): {exp['intercept']:.4f}  |  Final log-odds: {exp['logit']:.4f}")

# ====================================================================== CSV upload
with tab_csv:
    head("Batch scoring", "Upload a CSV and score every valid row at once.")
    st.write("The CSV must contain the columns `amount_pkr` and `method`.")
    uploaded = st.file_uploader("Upload CSV", type=["csv"])

    if uploaded is not None:
        try:
            raw = pd.read_csv(uploaded)
        except Exception:
            raw = None
            st.error("Could not read the CSV. Please check the file format.")
            log.error("CSV read failed")

        if raw is not None:
            missing = {"amount_pkr", "method"} - set(raw.columns)
            if missing:
                st.error(f"Missing columns: {', '.join(sorted(missing))}")
            else:
                amounts = pd.to_numeric(raw["amount_pkr"], errors="coerce")
                valid = amounts.gt(0) & raw["method"].isin(ALLOWED_METHODS)
                skipped = int((~valid).sum())
                if skipped:
                    st.warning(f"{skipped} rows were skipped (invalid amount or method).")

                if st.button("Analyze CSV"):
                    log.info("CSV prediction requested rows=%d", int(valid.sum()))
                    valid_df = raw[valid].copy()
                    valid_df["amount_pkr"] = amounts[valid]
                    if valid_df.empty:
                        st.error("No valid rows found.")
                    else:
                        result = predict_batch(model, threshold, valid_df)
                        flagged = int(result["predicted_label"].sum())
                        total = len(result)
                        st.markdown(
                            '<div class="kpis">' + kpi("Total scored", total) + kpi("Flagged", flagged)
                            + kpi("Flag rate", round(100 * flagged / total) if total else 0, pct=True) + '</div>',
                            unsafe_allow_html=True)
                        st.caption(f"Total: {total} | Flagged: {flagged}")

                        head("Score distribution", "Dashed line is the decision threshold. Rows to its right are flagged.")
                        bars = alt.Chart(result[["model_score"]]).mark_bar(
                            cornerRadiusTopLeft=5, cornerRadiusTopRight=5, color="#a855f7").encode(
                            x=alt.X("model_score:Q", bin=alt.Bin(maxbins=24), title="Model score"),
                            y=alt.Y("count()", title="Rows"))
                        rule = alt.Chart(pd.DataFrame({"t": [float(threshold)]})).mark_rule(
                            color="#f43f5e", strokeDash=[6, 4], strokeWidth=2).encode(x="t:Q")
                        st.altair_chart(style_chart(bars + rule, 220), use_container_width=True, theme=None)

                        st.dataframe(
                            result.style.apply(
                                lambda r: ["background-color: rgba(244,63,94,.20)"] * len(r)
                                if r["predicted_label"] == 1 else [""] * len(r), axis=1),
                            use_container_width=True)
                        try:
                            for _, row in result.iterrows():
                                save_prediction(
                                    f"CSV-{uuid.uuid4().hex[:10].upper()}",
                                    row["method"], row["amount_pkr"],
                                    int(row["predicted_label"]), float(row["model_score"]),
                                    threshold, MODEL_VERSION,
                                )
                            st.info("All valid predictions were saved to history.")
                        except Exception:
                            st.error("Some predictions could not be saved. Please check the logs.")
                        log.info("CSV prediction completed flagged=%d", flagged)

# ====================================================================== History & logs
with tab_history:
    rows = fetch_history(100)
    if rows:
        history = pd.DataFrame(rows)
        counts = history["predicted_label"].map({0: "Normal", 1: "Flagged"}).value_counts()
        n_total, n_flag = len(history), int((history["predicted_label"] == 1).sum())
        st.markdown(
            '<div class="kpis">' + kpi("Saved predictions", n_total) + kpi("Flagged", n_flag)
            + kpi("Flag rate", round(100 * n_flag / n_total) if n_total else 0, pct=True) + '</div>',
            unsafe_allow_html=True)
        a, b = st.columns([1, 2], gap="large")
        with a:
            head("Normal vs flagged")
            cdf = counts.rename_axis("status").reset_index(name="n")
            donut = alt.Chart(cdf).mark_arc(innerRadius=62, outerRadius=98, cornerRadius=5, padAngle=0.03).encode(
                theta="n:Q",
                color=alt.Color("status:N", scale=alt.Scale(domain=["Normal", "Flagged"], range=["#8b5cf6", "#f43f5e"])),
                tooltip=["status", "n"])
            st.altair_chart(style_chart(donut, 240), use_container_width=True, theme=None)
        with b:
            head("Latest records", "Newest 100 predictions")
            st.dataframe(history, use_container_width=True)
    else:
        st.info("No predictions have been saved yet.")

    head("Recent logs")
    if LOG_PATH.exists():
        lines = LOG_PATH.read_text(encoding="utf-8").splitlines()[-30:]
        st.code("\n".join(lines))
    else:
        st.info("The log file has not been created yet.")

# ====================================================================== floating chatbot
render_chat_widget()