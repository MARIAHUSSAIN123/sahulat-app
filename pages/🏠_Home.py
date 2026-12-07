import streamlit as st

from src.theme import apply_theme
from src.chat_widget import render_chat_widget

st.set_page_config(page_title="Home | Sahulat FraudGuard", page_icon="🛡️", layout="wide")
apply_theme()
from src.navbar import render_navbar 
render_navbar()

# ---------------------------------------------------------------- live stats (real data, hidden if the DB is unavailable)
stats_html = ""
try:
    from src.database import init_db, fetch_history

    init_db()
    _rows = fetch_history(100) or []
    _n = len(_rows)
    _f = sum(1 for r in _rows if int(r["predicted_label"]) == 1)
    _rate = round(100 * _f / _n) if _n else 0
    stats_html = (
        '<div class="hm-stats">'
        f'<div class="hm-stat"><small>Recent predictions</small><b class="hm-cnt" style="--to:{_n}"></b></div>'
        f'<div class="hm-stat"><small>Flagged</small><b class="hm-cnt" style="--to:{_f}"></b></div>'
        f'<div class="hm-stat"><small>Flag rate</small><b class="hm-cnt hm-pct" style="--to:{_rate}"></b></div>'
        '</div>'
    )
except Exception:
    stats_html = ""

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Unbounded:wght@600;700&family=Space+Grotesk:wght@500;600;700&family=Outfit:wght@400;500;600&display=swap');
@property --hm-ang{syntax:'<angle>';inherits:false;initial-value:0deg;}
@property --hm-n{syntax:'<integer>';inherits:false;initial-value:0;}
.stApp{background:radial-gradient(1000px 600px at 82% -10%,rgba(124,58,237,.36),transparent 60%),
  radial-gradient(800px 600px at -8% 25%,rgba(232,121,249,.14),transparent 55%),#05030b;}
[data-testid="stAppViewContainer"],[data-testid="stMain"]{background:transparent!important;}
[data-testid="stHeader"]{background:transparent;}
.block-container{position:relative;z-index:1;max-width:1240px;padding-top:1.2rem;}
::selection{background:#a855f7;color:#fff;}

/* ---------- living background ---------- */
.hm-bg{position:fixed;inset:0;z-index:-1;pointer-events:none;overflow:hidden;}
.hm-au{position:absolute;border-radius:50%;filter:blur(90px);opacity:.5;}
.hm-au.a{width:500px;height:500px;left:-120px;top:12%;background:#6d28d9;animation:hm-drift 18s ease-in-out infinite;}
.hm-au.b{width:440px;height:440px;right:-100px;top:40%;background:#c026d3;opacity:.28;animation:hm-drift 22s ease-in-out infinite reverse;}
.hm-floor{position:absolute;left:-50%;right:-50%;bottom:-8vh;height:46vh;opacity:.34;transform:perspective(420px) rotateX(62deg);transform-origin:50% 100%;
  background-image:linear-gradient(rgba(168,85,247,.55) 1px,transparent 1px),linear-gradient(90deg,rgba(168,85,247,.55) 1px,transparent 1px);
  background-size:64px 64px;animation:hm-floor 3.2s linear infinite;
  -webkit-mask-image:linear-gradient(to top,#000,transparent 85%);mask-image:linear-gradient(to top,#000,transparent 85%);}

/* ---------- page scope ---------- */
.hm{--p1:#7c3aed;--p2:#a855f7;--p3:#e879f9;--ok:#34d399;--pink:#f43f5e;--line:rgba(168,85,247,.26);--muted:#b4a8d6;
  --panel:rgba(18,11,36,.72);--ease:cubic-bezier(.2,.8,.2,1);--spring:cubic-bezier(.34,1.56,.64,1);
  font-family:'Outfit',sans-serif;color:#f4efff;font-variant-numeric:tabular-nums;}
.hm *{box-sizing:border-box;}

/* ---------- hero ---------- */
.hm-hero{position:relative;overflow:hidden;display:grid;grid-template-columns:1.1fr .9fr;gap:20px;align-items:center;
  padding:52px 56px;border-radius:34px;border:1.5px solid transparent;
  background:linear-gradient(135deg,#1b0e3b,#0c071a 70%) padding-box,
    conic-gradient(from var(--hm-ang),var(--p1),var(--p3),transparent 40%,var(--p2)) border-box;
  box-shadow:0 50px 100px -56px var(--p1);animation:hm-rise .9s var(--ease) both,hm-rot 8s linear infinite;}
.hm-hero::before{content:"";position:absolute;width:460px;height:460px;right:-120px;top:-180px;border-radius:50%;
  background:radial-gradient(circle,rgba(168,85,247,.38),transparent 65%);pointer-events:none;}
.hm-tag{display:inline-flex;align-items:center;gap:9px;padding:7px 15px;border-radius:999px;font-size:.74rem;font-weight:600;
  letter-spacing:.16em;text-transform:uppercase;color:#d9f99d;background:rgba(52,211,153,.10);border:1px solid rgba(52,211,153,.35);}
.hm-tag i{width:8px;height:8px;border-radius:50%;background:var(--ok);animation:hm-ping 1.6s ease-out infinite;}
.hm-h1{margin:20px 0 10px;font-family:'Unbounded',sans-serif;font-weight:700;font-size:clamp(2rem,4.4vw,3.4rem);line-height:1.06;letter-spacing:-1.2px;
  background:linear-gradient(95deg,#fff 10%,#d8b4fe 45%,#f0abfc 70%,#fff);background-size:230% 100%;-webkit-background-clip:text;
  -webkit-text-fill-color:transparent;animation:hm-shine 7s linear infinite;}
.hm-lead{margin:0;color:var(--muted);font-size:1.08rem;line-height:1.75;max-width:58ch;}
.hm-rot{position:relative;height:1.7em;margin:16px 0 4px;font-family:'Space Grotesk',sans-serif;font-weight:600;font-size:1.15rem;color:#f0abfc;}
.hm-rot span{position:absolute;left:0;top:0;white-space:nowrap;animation:hm-swap 9s ease-in-out infinite both;}
.hm-rot span:nth-child(2){animation-delay:3s}.hm-rot span:nth-child(3){animation-delay:6s}
.hm-stats{display:flex;gap:12px;flex-wrap:wrap;margin-top:22px;}
.hm-stat{min-width:128px;padding:12px 18px;border-radius:16px;background:rgba(255,255,255,.05);border:1px solid var(--line);
  transition:transform .3s var(--spring),border-color .3s;}
.hm-stat:hover{transform:translateY(-4px) scale(1.03);border-color:var(--p2);}
.hm-stat small{display:block;color:var(--muted);font-size:.7rem;letter-spacing:.12em;text-transform:uppercase;font-weight:600;}
.hm-stat b{font-family:'Space Grotesk',sans-serif;font-size:1.7rem;font-weight:700;}
.hm-cnt{--hm-n:var(--to);counter-reset:hmn var(--hm-n);animation:hm-count 1.5s var(--ease) both;}
.hm-cnt::after{content:counter(hmn);}
.hm-cnt.hm-pct::after{content:counter(hmn) "%";}

/* ---------- robot stage ---------- */
.hm-stage{position:relative;height:400px;display:grid;place-items:center;perspective:900px;}
.hm-orb{position:absolute;width:320px;height:320px;transform-style:preserve-3d;}
.hm-ring{position:absolute;inset:0;border-radius:50%;border:3px solid transparent;
  background:conic-gradient(from 0deg,transparent 0,var(--p3) 35%,transparent 65%) border-box;
  -webkit-mask:linear-gradient(#fff 0 0) padding-box,linear-gradient(#fff 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#fff 0 0) padding-box,linear-gradient(#fff 0 0);mask-composite:exclude;}
.hm-ring.r1{animation:hm-o1 10s linear infinite;}
.hm-ring.r2{inset:26px;background:conic-gradient(from 90deg,transparent 0,#60a5fa 35%,transparent 65%) border-box;animation:hm-o2 8s linear infinite;}
.hm-ring.r3{inset:54px;background:conic-gradient(from 180deg,transparent 0,var(--p2) 40%,transparent 70%) border-box;animation:hm-o3 12s linear infinite;}
.hm-bot{position:relative;z-index:2;width:240px;animation:hm-bob 4.5s ease-in-out infinite;filter:drop-shadow(0 26px 40px rgba(168,85,247,.55));transition:transform .5s var(--spring);}
.hm-stage:hover .hm-bot{transform:scale(1.06) rotate(-2deg);}
.hm-eye{animation:hm-blink 4.5s infinite;transform-origin:center;transform-box:fill-box;}
.hm-pupil{animation:hm-look 6s ease-in-out infinite;}
.hm-ant{animation:hm-pulse 1.6s ease-in-out infinite;}
.hm-arm{transform-origin:top center;transform-box:fill-box;animation:hm-wave 3.2s ease-in-out infinite;}
.hm-beam{position:absolute;z-index:3;left:14%;right:14%;height:2px;background:linear-gradient(90deg,transparent,var(--p3),transparent);
  box-shadow:0 0 20px 2px var(--p3);animation:hm-scan 3.6s ease-in-out infinite;}
.hm-chip{position:absolute;z-index:4;padding:8px 14px;border-radius:14px;background:rgba(20,12,40,.86);border:1px solid var(--line);
  backdrop-filter:blur(8px);font-size:.82rem;font-weight:600;box-shadow:0 16px 30px -18px var(--p2);animation:hm-float 6s ease-in-out infinite;}
.hm-chip.c1{top:10%;left:0;}.hm-chip.c2{top:26%;right:-2%;animation-delay:-1.5s;color:#fda4af;}
.hm-chip.c3{bottom:20%;left:2%;animation-delay:-3s;color:#6ee7b7;}.hm-chip.c4{bottom:8%;right:6%;animation-delay:-4.5s;}

/* ---------- section headings ---------- */
.hm-sec{margin:54px 0 20px;}
.hm-sec h2{margin:0;font-family:'Space Grotesk',sans-serif;font-size:1.7rem;font-weight:700;letter-spacing:-.5px;}
.hm-sec p{margin:6px 0 0;color:var(--muted);}

/* ---------- pipeline ---------- */
.hm-flow{position:relative;display:grid;grid-template-columns:repeat(5,1fr);gap:14px;}
.hm-line{position:absolute;left:10%;right:10%;top:38px;height:3px;border-radius:99px;background:rgba(168,85,247,.2);overflow:hidden;}
.hm-fill{display:block;height:100%;width:100%;background:linear-gradient(90deg,var(--p1),var(--p3));box-shadow:0 0 14px var(--p3);animation:hm-fillx 10s linear infinite;}
.hm-node{position:relative;text-align:center;}
.hm-ico{width:76px;height:76px;margin:0 auto 14px;border-radius:24px;display:grid;place-items:center;font-size:32px;background:#120a26;
  border:1.5px solid var(--line);animation:hm-lit 10s ease-in-out infinite;}
.hm-node:nth-child(2) .hm-ico{animation-delay:0s}.hm-node:nth-child(3) .hm-ico{animation-delay:1.8s}.hm-node:nth-child(4) .hm-ico{animation-delay:3.6s}
.hm-node:nth-child(5) .hm-ico{animation-delay:5.4s}.hm-node:nth-child(6) .hm-ico{animation-delay:7.2s}
.hm-node b{display:block;font-family:'Space Grotesk',sans-serif;font-size:1.02rem;}
.hm-node span{display:block;margin-top:4px;color:var(--muted);font-size:.88rem;line-height:1.5;padding:0 6px;}
@media(max-width:860px){.hm-flow{grid-template-columns:1fr;}.hm-line{display:none;}.hm-hero{grid-template-columns:1fr;padding:30px 24px;}.hm-stage{height:340px;}}

/* ---------- cards ---------- */
.hm-cards{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;}
@media(max-width:860px){.hm-cards{grid-template-columns:1fr;}}
.hm-card{position:relative;overflow:hidden;padding:26px;border-radius:24px;background:var(--panel);backdrop-filter:blur(12px);border:1px solid var(--line);
  transition:transform .4s var(--ease),border-color .3s,box-shadow .4s;animation:hm-rise .7s var(--ease) both;}
.hm-card:nth-child(2){animation-delay:.1s}.hm-card:nth-child(3){animation-delay:.2s}
.hm-card::before{content:"";position:absolute;left:0;top:0;height:3px;width:30%;background:linear-gradient(90deg,var(--p1),var(--p3));transition:width .5s var(--ease);}
.hm-card::after{content:"";position:absolute;inset:0;pointer-events:none;background:linear-gradient(120deg,transparent 30%,rgba(232,121,249,.16),transparent 70%);
  transform:translateX(-120%);transition:transform .9s var(--ease);}
.hm-card:hover{transform:perspective(900px) rotateX(4deg) translateY(-8px);border-color:var(--p2);box-shadow:0 30px 50px -28px var(--p2);}
.hm-card:hover::before{width:100%;}.hm-card:hover::after{transform:translateX(120%);}
.hm-card .ci{width:52px;height:52px;border-radius:16px;display:grid;place-items:center;font-size:26px;margin-bottom:16px;
  background:linear-gradient(135deg,rgba(124,58,237,.55),rgba(232,121,249,.3));box-shadow:0 12px 24px -10px var(--p2);transition:transform .45s var(--spring);}
.hm-card:hover .ci{transform:rotate(-8deg) scale(1.12);}
.hm-card b{display:block;font-family:'Space Grotesk',sans-serif;font-size:1.2rem;}
.hm-card > span{display:block;margin-top:8px;color:var(--muted);line-height:1.6;font-size:.96rem;}
.hm-meter{position:relative;height:10px;margin-top:20px;border-radius:99px;background:linear-gradient(90deg,#4c1d95,#a855f7 55%,#f43f5e);}
.hm-meter i{position:absolute;top:50%;left:12%;width:18px;height:18px;margin:-9px 0 0 -9px;border-radius:50%;background:#fff;border:4px solid var(--p2);
  box-shadow:0 0 18px var(--p3);animation:hm-sweep 5s ease-in-out infinite;}
.hm-meter em{position:absolute;left:68%;top:-5px;width:2px;height:20px;background:#fff;border-radius:2px;}
.hm-mini{display:flex;gap:8px;flex-wrap:wrap;margin-top:20px;}
.hm-mini s{text-decoration:none;padding:6px 13px;border-radius:10px;font-size:.82rem;font-weight:600;background:rgba(168,85,247,.14);border:1px solid var(--line);color:#ead9ff;}
.hm-dots{display:flex;gap:6px;flex-wrap:wrap;margin-top:20px;}
.hm-dots i{width:20px;height:20px;border-radius:6px;background:linear-gradient(135deg,#6d28d9,#8b5cf6);animation:hm-pop .5s var(--spring) both;}
.hm-dots i.f{background:linear-gradient(135deg,#f43f5e,#fb7185);box-shadow:0 0 12px rgba(244,63,94,.6);}
.hm-foot{margin:34px 0 8px;text-align:center;color:var(--muted);font-size:.88rem;}

/* scroll reveal where supported */
@supports (animation-timeline: view()){
  .hm-card,.hm-sec{animation:hm-rise both;animation-timeline:view();animation-range:entry 0% cover 28%;}
}

@keyframes hm-rise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}
@keyframes hm-drift{0%,100%{transform:translate(0,0) scale(1)}50%{transform:translate(60px,-40px) scale(1.15)}}
@keyframes hm-floor{to{background-position:0 64px}}
@keyframes hm-rot{to{--hm-ang:360deg}}
@keyframes hm-shine{to{background-position:230% 0}}
@keyframes hm-ping{0%{box-shadow:0 0 0 0 rgba(52,211,153,.7)}100%{box-shadow:0 0 0 12px rgba(52,211,153,0)}}
@keyframes hm-swap{0%{opacity:0;transform:translateY(12px)}6%,30%{opacity:1;transform:none}36%,100%{opacity:0;transform:translateY(-12px)}}
@keyframes hm-count{from{--hm-n:0}to{--hm-n:var(--to)}}
@keyframes hm-o1{from{transform:rotateX(68deg) rotateZ(0)}to{transform:rotateX(68deg) rotateZ(360deg)}}
@keyframes hm-o2{from{transform:rotateY(68deg) rotateZ(0)}to{transform:rotateY(68deg) rotateZ(-360deg)}}
@keyframes hm-o3{from{transform:rotateX(24deg) rotateY(24deg) rotateZ(0)}to{transform:rotateX(24deg) rotateY(24deg) rotateZ(360deg)}}
@keyframes hm-bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-12px)}}
@keyframes hm-blink{0%,92%,100%{transform:scaleY(1)}95%{transform:scaleY(.08)}}
@keyframes hm-look{0%,100%{transform:translateX(0)}30%{transform:translateX(5px)}65%{transform:translateX(-5px)}}
@keyframes hm-pulse{0%,100%{opacity:.4}50%{opacity:1}}
@keyframes hm-wave{0%,100%{transform:rotate(0)}50%{transform:rotate(-14deg)}}
@keyframes hm-scan{0%,100%{top:24%;opacity:0}15%,85%{opacity:1}50%{top:76%}}
@keyframes hm-float{0%,100%{transform:translateY(0)}50%{transform:translateY(-14px)}}
@keyframes hm-fillx{0%{width:0;opacity:1}88%{width:100%;opacity:1}96%{width:100%;opacity:0}100%{width:0;opacity:0}}
@keyframes hm-lit{0%,22%,100%{border-color:rgba(168,85,247,.26);box-shadow:none;transform:none}
  4%,16%{border-color:#e879f9;box-shadow:0 0 34px -4px #a855f7;transform:translateY(-7px) scale(1.06)}}
@keyframes hm-sweep{0%,100%{left:12%}50%{left:92%}}
@keyframes hm-pop{from{opacity:0;transform:scale(.6)}to{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){
  .hm *,.hm-bg *,.hm-hero{animation:none!important;transition:none!important;}
  .hm-rot span:not(:first-child){display:none;}
}
</style>
"""

BG = ('<div class="hm-bg"><div class="hm-au a"></div><div class="hm-au b"></div><div class="hm-floor"></div></div>')

ROBOT = (
    '<svg class="hm-bot" viewBox="0 0 240 270" xmlns="http://www.w3.org/2000/svg">'
    '<defs>'
    '<linearGradient id="hmg1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2a1a52"/><stop offset="1" stop-color="#150c2e"/></linearGradient>'
    '<linearGradient id="hmg2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7c3aed"/><stop offset="1" stop-color="#e879f9"/></linearGradient>'
    '</defs>'
    '<ellipse cx="120" cy="258" rx="62" ry="8" fill="rgba(168,85,247,.35)"/>'
    '<line x1="120" y1="20" x2="120" y2="50" stroke="#a855f7" stroke-width="4"/>'
    '<circle class="hm-ant" cx="120" cy="16" r="9" fill="#e879f9"/>'
    '<rect x="50" y="50" width="140" height="110" rx="28" fill="url(#hmg1)" stroke="url(#hmg2)" stroke-width="3"/>'
    '<rect x="64" y="66" width="112" height="56" rx="18" fill="#0b0618"/>'
    '<circle class="hm-eye" cx="96" cy="94" r="14" fill="#34d399"/>'
    '<circle class="hm-eye" cx="144" cy="94" r="14" fill="#34d399"/>'
    '<circle class="hm-pupil" cx="96" cy="94" r="6" fill="#052e1f"/>'
    '<circle class="hm-pupil" cx="144" cy="94" r="6" fill="#052e1f"/>'
    '<rect x="92" y="134" width="56" height="8" rx="4" fill="url(#hmg2)"/>'
    '<rect x="70" y="170" width="100" height="74" rx="20" fill="url(#hmg1)" stroke="#7c3aed" stroke-width="3"/>'
    '<path d="M120 182l20 7v13c0 12-9 20-20 24-11-4-20-12-20-24v-13z" fill="url(#hmg2)"/>'
    '<path d="M112 206l6 6 11-12" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'
    '<rect class="hm-arm" x="28" y="178" width="30" height="16" rx="8" fill="#7c3aed"/>'
    '<rect x="182" y="178" width="30" height="16" rx="8" fill="#7c3aed"/>'
    '</svg>'
)

HERO = (
    '<div class="hm-hero"><div>'
    '<span class="hm-tag"><i></i>Payment Risk Monitor</span>'
    '<h1 class="hm-h1">Sahulat FraudGuard AI</h1>'
    '<p class="hm-lead">A smart watchman that looks at every payment and tells you which one may be fraud. '
    'The AI model learns from past data and flags risky payments early, so the admin team can decide quickly.</p>'
    '<div class="hm-rot"><span>Spot risky payments early.</span><span>Understand every score.</span><span>Keep a full audit trail.</span></div>'
    + stats_html +
    '</div><div class="hm-stage">'
    '<div class="hm-orb"><div class="hm-ring r1"></div><div class="hm-ring r2"></div><div class="hm-ring r3"></div></div>'
    '<div class="hm-beam"></div>'
    '<span class="hm-chip c1">💳 Payment in</span><span class="hm-chip c2">🚩 Flagged</span>'
    '<span class="hm-chip c3">✅ Normal</span><span class="hm-chip c4">🧠 Risk score</span>'
    + ROBOT +
    '</div></div>'
)

FLOW = (
    '<div class="hm-sec"><h2>How a payment is checked</h2><p>From the moment it is entered to the moment it is saved.</p></div>'
    '<div class="hm-flow"><div class="hm-line"><span class="hm-fill"></span></div>'
    '<div class="hm-node"><div class="hm-ico">💳</div><b>Payment in</b><span>Amount and payment method are entered.</span></div>'
    '<div class="hm-node"><div class="hm-ico">🧠</div><b>Model score</b><span>The AI model estimates a risk score.</span></div>'
    '<div class="hm-node"><div class="hm-ico">🎚️</div><b>Threshold</b><span>The score is compared with the decision threshold.</span></div>'
    '<div class="hm-node"><div class="hm-ico">🚩</div><b>Flag or clear</b><span>Risky payments are flagged for review.</span></div>'
    '<div class="hm-node"><div class="hm-ico">🗄️</div><b>Saved</b><span>The result goes to history and the logs.</span></div>'
    '</div>'
)

DOTS = "".join(
    f'<i class="{"f" if k in (3, 8) else ""}" style="animation-delay:{k * 0.06:.2f}s"></i>' for k in range(14)
)

CARDS = (
    '<div class="hm-sec"><h2>Everything in one place</h2><p>Simple to use, easy to trust.</p></div>'
    '<div class="hm-cards">'
    '<div class="hm-card"><div class="ci">📊</div><b>Risk score</b>'
    '<span>The model gives every payment a score, and the threshold decides whether it is flagged.</span>'
    '<div class="hm-meter"><em></em><i></i></div></div>'
    '<div class="hm-card"><div class="ci">🧭</div><b>How to use</b>'
    '<span>Check a single payment or upload a CSV, and see the result instantly.</span>'
    '<div class="hm-mini"><s>🔍 Single payment</s><s>📂 CSV upload</s></div></div>'
    '<div class="hm-card"><div class="ci">🗂️</div><b>Always saved</b>'
    '<span>Every result is stored in the database, and events are recorded in the logs.</span>'
    f'<div class="hm-dots">{DOTS}</div></div>'
    '</div>'
    '<div class="hm-foot">Decision-support tool: it shows a risk score and a flag, not a guaranteed fraud verdict.</div>'
)

st.markdown(CSS + BG, unsafe_allow_html=True)
st.markdown('<div class="hm">' + HERO + FLOW + CARDS + '</div>', unsafe_allow_html=True)

render_chat_widget()
