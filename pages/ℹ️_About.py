import html

import streamlit as st

from src.theme import apply_theme

st.set_page_config(page_title="About | Sahulat FraudGuard", page_icon="🛡️", layout="wide")
apply_theme()
from src.navbar import render_navbar 
render_navbar()

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Unbounded:wght@600;700&family=Space+Grotesk:wght@500;600;700&family=Outfit:wght@400;500;600&display=swap');
@property --ab-ang{syntax:'<angle>';inherits:false;initial-value:0deg;}
@property --ab-d{syntax:'<integer>';inherits:false;initial-value:0;}
.stApp{background:radial-gradient(1000px 600px at 12% -10%,rgba(232,121,249,.24),transparent 60%),
  radial-gradient(900px 600px at 100% 20%,rgba(124,58,237,.26),transparent 55%),#05030b;}
[data-testid="stAppViewContainer"],[data-testid="stMain"]{background:transparent!important;}
[data-testid="stHeader"]{background:transparent;}
.block-container{position:relative;z-index:1;max-width:1180px;padding-top:1.2rem;}
::selection{background:#a855f7;color:#fff;}

/* ---------- living background ---------- */
.ab-bg{position:fixed;inset:0;z-index:-1;pointer-events:none;overflow:hidden;}
.ab-au{position:absolute;border-radius:50%;filter:blur(90px);opacity:.5;}
.ab-au.a{width:480px;height:480px;left:-120px;top:14%;background:#6d28d9;animation:ab-drift 18s ease-in-out infinite;}
.ab-au.b{width:420px;height:420px;right:-100px;top:46%;background:#c026d3;opacity:.26;animation:ab-drift 22s ease-in-out infinite reverse;}
.ab-floor{position:absolute;left:-50%;right:-50%;bottom:-8vh;height:44vh;opacity:.3;transform:perspective(420px) rotateX(62deg);transform-origin:50% 100%;
  background-image:linear-gradient(rgba(168,85,247,.55) 1px,transparent 1px),linear-gradient(90deg,rgba(168,85,247,.55) 1px,transparent 1px);
  background-size:64px 64px;animation:ab-floor 3.2s linear infinite;
  -webkit-mask-image:linear-gradient(to top,#000,transparent 85%);mask-image:linear-gradient(to top,#000,transparent 85%);}

/* ---------- scope ---------- */
.ab{--p1:#7c3aed;--p2:#a855f7;--p3:#e879f9;--ok:#34d399;--pink:#f43f5e;--line:rgba(168,85,247,.26);--muted:#b4a8d6;
  --panel:rgba(18,11,36,.74);--ease:cubic-bezier(.2,.8,.2,1);--spring:cubic-bezier(.34,1.56,.64,1);
  font-family:'Outfit',sans-serif;color:#f4efff;font-variant-numeric:tabular-nums;}
.ab *{box-sizing:border-box;}

/* ---------- hero ---------- */
.ab-hero{position:relative;overflow:hidden;display:grid;grid-template-columns:1.2fr .8fr;gap:20px;align-items:center;padding:48px 54px;border-radius:32px;
  border:1.5px solid transparent;
  background:linear-gradient(135deg,#1b0e3b,#0c071a 70%) padding-box,
    conic-gradient(from var(--ab-ang),var(--p1),var(--p3),transparent 40%,var(--p2)) border-box;
  box-shadow:0 50px 100px -56px var(--p1);animation:ab-rise .9s var(--ease) both,ab-rot 8s linear infinite;}
.ab-hero::before{content:"";position:absolute;width:440px;height:440px;right:-120px;top:-170px;border-radius:50%;
  background:radial-gradient(circle,rgba(168,85,247,.36),transparent 65%);pointer-events:none;}
.ab-badges{display:flex;gap:8px;flex-wrap:wrap;}
.ab-badge{display:inline-flex;align-items:center;gap:8px;padding:7px 14px;border-radius:999px;font-size:.74rem;font-weight:600;letter-spacing:.14em;text-transform:uppercase;
  color:#ead9ff;background:rgba(168,85,247,.14);border:1px solid var(--line);}
.ab-badge.g{color:#d9f99d;background:rgba(52,211,153,.10);border-color:rgba(52,211,153,.35);}
.ab-badge.g i{width:8px;height:8px;border-radius:50%;background:var(--ok);animation:ab-ping 1.6s ease-out infinite;}
.ab-hero h1{margin:20px 0 12px;font-family:'Unbounded',sans-serif;font-weight:700;font-size:clamp(1.9rem,4vw,3.1rem);line-height:1.08;letter-spacing:-1px;
  background:linear-gradient(95deg,#fff 10%,#d8b4fe 45%,#f0abfc 70%,#fff);background-size:230% 100%;-webkit-background-clip:text;
  -webkit-text-fill-color:transparent;animation:ab-shine 7s linear infinite;}
.ab-hero p{margin:0;color:var(--muted);font-size:1.06rem;line-height:1.8;max-width:60ch;}
.ab-orbit{position:relative;width:250px;height:250px;margin:auto;perspective:900px;transform-style:preserve-3d;}
.ab-ring{position:absolute;inset:0;border-radius:50%;border:3px solid transparent;background:conic-gradient(from 0deg,transparent 0,var(--p3) 35%,transparent 65%) border-box;
  -webkit-mask:linear-gradient(#fff 0 0) padding-box,linear-gradient(#fff 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#fff 0 0) padding-box,linear-gradient(#fff 0 0);mask-composite:exclude;}
.ab-ring.r1{animation:ab-o1 9s linear infinite;}
.ab-ring.r2{inset:22px;background:conic-gradient(from 90deg,transparent 0,#60a5fa 35%,transparent 65%) border-box;animation:ab-o2 7s linear infinite;}
.ab-ring.r3{inset:44px;background:conic-gradient(from 180deg,transparent 0,var(--p2) 40%,transparent 70%) border-box;animation:ab-o3 11s linear infinite;}
.ab-core{position:absolute;inset:84px;border-radius:32px;display:grid;place-items:center;font-size:50px;background:linear-gradient(135deg,var(--p1),var(--p3));
  box-shadow:0 0 0 8px rgba(168,85,247,.14),0 0 70px -6px var(--p2);animation:ab-bob 5s ease-in-out infinite;}

/* ---------- headings ---------- */
.ab-sec{margin:56px 0 20px;}
.ab-sec small{display:block;margin-bottom:6px;font-family:'Space Grotesk',sans-serif;font-size:.74rem;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:var(--p3);}
.ab-sec h2{margin:0;font-family:'Space Grotesk',sans-serif;font-size:1.8rem;font-weight:700;letter-spacing:-.5px;}
.ab-sec p{margin:8px 0 0;color:var(--muted);line-height:1.75;max-width:78ch;font-size:1.02rem;}

/* ---------- stat cards + odometer digits ---------- */
.ab-stats{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:18px;}
.ab-stat{position:relative;overflow:hidden;padding:22px;border-radius:22px;background:var(--panel);backdrop-filter:blur(12px);border:1px solid var(--line);
  animation:ab-rise .7s var(--ease) both;transition:transform .4s var(--ease),border-color .3s,box-shadow .4s;}
.ab-stat:nth-child(2){animation-delay:.08s}.ab-stat:nth-child(3){animation-delay:.16s}.ab-stat:nth-child(4){animation-delay:.24s}
.ab-stat::before{content:"";position:absolute;left:0;top:0;height:3px;width:30%;background:linear-gradient(90deg,var(--p1),var(--p3));transition:width .5s var(--ease);}
.ab-stat::after{content:"";position:absolute;inset:0;pointer-events:none;background:linear-gradient(120deg,transparent 30%,rgba(232,121,249,.16),transparent 70%);transform:translateX(-120%);transition:transform .9s var(--ease);}
.ab-stat:hover{transform:perspective(900px) rotateX(4deg) translateY(-8px);border-color:var(--p2);box-shadow:0 30px 50px -28px var(--p2);}
.ab-stat:hover::before{width:100%;}.ab-stat:hover::after{transform:translateX(120%);}
.ab-num{display:block;font-family:'Space Grotesk',sans-serif;font-size:2.3rem;font-weight:700;letter-spacing:-.5px;line-height:1.1;}
.ab-dg{--ab-d:var(--to);counter-reset:abd var(--ab-d);display:inline-block;animation:ab-dig 1.8s var(--ease) both;}
.ab-dg::after{content:counter(abd);}
.ab-lit{display:inline-block;}
.ab-stat > span{display:block;margin-top:6px;color:var(--muted);font-size:.9rem;}
.ab-mini{margin-top:14px;height:8px;border-radius:99px;background:rgba(255,255,255,.08);overflow:hidden;}
.ab-mini i{display:block;height:100%;width:var(--w);min-width:4px;border-radius:99px;background:linear-gradient(90deg,var(--p1),var(--p3));animation:ab-grow 1.3s var(--ease) .3s both;}
.ab-dots{display:flex;gap:7px;margin-top:14px;}
.ab-dots i{width:16px;height:16px;border-radius:50%;background:var(--ok);box-shadow:0 0 12px rgba(52,211,153,.6);animation:ab-pop .5s var(--spring) both;}
.ab-chip{display:inline-block;margin-top:12px;padding:4px 11px;border-radius:9px;font-size:.74rem;font-weight:600;color:#ead9ff;background:rgba(168,85,247,.14);border:1px solid var(--line);}
@media(max-width:900px){.ab-stats{grid-template-columns:repeat(2,1fr);}.ab-hero{grid-template-columns:1fr;padding:30px 24px;}.ab-orbit{display:none;}}

/* ---------- model: timeline + duel + threshold ---------- */
.ab-two{display:grid;grid-template-columns:1fr 1.1fr;gap:18px;margin-top:6px;}
@media(max-width:900px){.ab-two{grid-template-columns:1fr;}}
.ab-card{padding:26px;border-radius:24px;background:var(--panel);backdrop-filter:blur(12px);border:1px solid var(--line);}
.ab-card h3{margin:0 0 16px;font-family:'Space Grotesk',sans-serif;font-size:1.1rem;}
.ab-tl{position:relative;margin:0;padding:0 0 0 34px;list-style:none;}
.ab-tl::before{content:"";position:absolute;left:11px;top:6px;bottom:6px;width:2px;background:linear-gradient(var(--p1),var(--p3),transparent);}
.ab-tl li{position:relative;padding:0 0 20px;animation:ab-rise .6s var(--ease) both;}
.ab-tl li:nth-child(2){animation-delay:.12s}.ab-tl li:nth-child(3){animation-delay:.24s}.ab-tl li:nth-child(4){animation-delay:.36s}
.ab-tl li::before{content:attr(data-n);position:absolute;left:-34px;top:0;width:24px;height:24px;border-radius:50%;display:grid;place-items:center;font-size:.74rem;font-weight:700;
  background:linear-gradient(135deg,var(--p1),var(--p3));box-shadow:0 0 18px -2px var(--p2);}
.ab-tl b{display:block;font-family:'Space Grotesk',sans-serif;}
.ab-tl span{color:var(--muted);font-size:.93rem;line-height:1.55;}
.ab-duel{display:grid;grid-template-columns:1fr auto 1fr;gap:12px;align-items:stretch;}
.ab-m{position:relative;padding:18px;border-radius:18px;background:rgba(255,255,255,.04);border:1px solid var(--line);transition:transform .35s var(--spring),border-color .3s;}
.ab-m:hover{transform:translateY(-5px);border-color:var(--p2);}
.ab-m.win{border-color:#34d399;background:linear-gradient(160deg,rgba(52,211,153,.14),rgba(255,255,255,.03));box-shadow:0 18px 40px -26px #34d399;}
.ab-m h4{margin:0 0 6px;font-family:'Space Grotesk',sans-serif;font-size:1rem;}
.ab-m p{margin:0;color:var(--muted);font-size:.86rem;line-height:1.5;}
.ab-m .tag{position:absolute;top:-10px;right:12px;padding:3px 10px;border-radius:99px;font-size:.66rem;font-weight:800;letter-spacing:.08em;background:#34d399;color:#04210f;}
.ab-m .sc{margin-top:12px;font-size:.8rem;color:#d1fae5;}
.ab-vs{align-self:center;font-family:'Space Grotesk',sans-serif;font-weight:700;color:var(--muted);}
@media(max-width:600px){.ab-duel{grid-template-columns:1fr;}.ab-vs{text-align:center;}}
.ab-thr{margin-top:24px;padding-top:6px;}
.ab-track{position:relative;height:16px;border-radius:99px;background:linear-gradient(90deg,#4c1d95,#a855f7 60%,#f43f5e);}
.ab-track .z{position:absolute;top:24px;font-size:.74rem;color:var(--muted);letter-spacing:.08em;text-transform:uppercase;}
.ab-track .z.l{left:0}.ab-track .z.r{right:0;color:#fda4af;}
.ab-mark{position:absolute;top:50%;left:99.73%;width:24px;height:24px;margin:-12px 0 0 -12px;border-radius:50%;background:#fff;border:5px solid var(--pink);
  box-shadow:0 0 0 6px rgba(244,63,94,.18),0 0 26px var(--pink);animation:ab-slide 1.6s var(--ease) .2s both;}
.ab-mark b{position:absolute;bottom:34px;right:-6px;padding:4px 11px;border-radius:9px;background:var(--pink);font-size:.8rem;white-space:nowrap;}
.ab-ticks{display:flex;justify-content:space-between;margin-top:42px;font-size:.72rem;color:var(--muted);}
.ab-note{margin:10px 0 0;color:var(--muted);font-size:.88rem;line-height:1.6;}

/* ---------- limitations ---------- */
.ab-cases{display:flex;gap:10px;flex-wrap:wrap;margin:6px 0 14px;}
.ab-cases i{width:44px;height:44px;border-radius:14px;display:grid;place-items:center;font-style:normal;font-weight:800;animation:ab-pop .5s var(--spring) both;}
.ab-cases .ok{background:linear-gradient(135deg,#059669,#34d399);color:#04210f;box-shadow:0 0 24px -2px #34d399;}
.ab-cases .miss{background:rgba(244,63,94,.12);border:1px dashed rgba(244,63,94,.55);color:#fda4af;}
.ab-cap{color:var(--muted);font-size:.95rem;}.ab-cap b{color:#f4efff;}
.ab-lims{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:16px;}
@media(max-width:900px){.ab-lims{grid-template-columns:1fr;}}
.ab-lim{padding:22px;border-radius:22px;background:var(--panel);border:1px solid rgba(244,63,94,.28);transition:transform .4s var(--ease),border-color .3s,box-shadow .4s;animation:ab-rise .7s var(--ease) both;}
.ab-lim:nth-child(2){animation-delay:.1s}.ab-lim:nth-child(3){animation-delay:.2s}
.ab-lim:hover{transform:perspective(900px) rotateX(4deg) translateY(-7px);border-color:#fb7185;box-shadow:0 26px 44px -26px #f43f5e;}
.ab-lim .ci{width:46px;height:46px;border-radius:14px;display:grid;place-items:center;font-size:23px;margin-bottom:12px;background:rgba(244,63,94,.16);transition:transform .45s var(--spring);}
.ab-lim:hover .ci{transform:rotate(-8deg) scale(1.12);}
.ab-lim b{display:block;font-family:'Space Grotesk',sans-serif;font-size:1.05rem;}
.ab-lim span{display:block;margin-top:6px;color:var(--muted);line-height:1.6;font-size:.94rem;}
.ab-call{position:relative;overflow:hidden;margin-top:18px;padding:22px 26px;border-radius:22px;border:1px solid var(--line);
  background:linear-gradient(120deg,rgba(124,58,237,.35),rgba(232,121,249,.16));font-family:'Space Grotesk',sans-serif;font-weight:600;font-size:1.08rem;text-align:center;}
.ab-call::after{content:"";position:absolute;inset:0;pointer-events:none;background:linear-gradient(120deg,transparent 30%,rgba(255,255,255,.12),transparent 70%);transform:translateX(-120%);animation:ab-sheen 5s ease-in-out infinite;}

/* scroll reveal where supported */
@supports (animation-timeline: view()){
  .ab-sec,.ab-card,.ab-lim{animation:ab-rise both;animation-timeline:view();animation-range:entry 0% cover 28%;}
}

@keyframes ab-rise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}
@keyframes ab-drift{0%,100%{transform:translate(0,0) scale(1)}50%{transform:translate(60px,-40px) scale(1.15)}}
@keyframes ab-floor{to{background-position:0 64px}}
@keyframes ab-rot{to{--ab-ang:360deg}}
@keyframes ab-shine{to{background-position:230% 0}}
@keyframes ab-ping{0%{box-shadow:0 0 0 0 rgba(52,211,153,.7)}100%{box-shadow:0 0 0 12px rgba(52,211,153,0)}}
@keyframes ab-o1{from{transform:rotateX(68deg) rotateZ(0)}to{transform:rotateX(68deg) rotateZ(360deg)}}
@keyframes ab-o2{from{transform:rotateY(68deg) rotateZ(0)}to{transform:rotateY(68deg) rotateZ(-360deg)}}
@keyframes ab-o3{from{transform:rotateX(24deg) rotateY(24deg) rotateZ(0)}to{transform:rotateX(24deg) rotateY(24deg) rotateZ(360deg)}}
@keyframes ab-bob{0%,100%{transform:translateY(0) rotate(0)}50%{transform:translateY(-10px) rotate(4deg)}}
@keyframes ab-dig{from{--ab-d:0}to{--ab-d:var(--to)}}
@keyframes ab-grow{from{width:0}}
@keyframes ab-pop{from{opacity:0;transform:scale(.5)}to{opacity:1;transform:none}}
@keyframes ab-slide{from{left:0}}
@keyframes ab-sheen{0%,60%{transform:translateX(-120%)}100%{transform:translateX(120%)}}
@media (prefers-reduced-motion:reduce){.ab *,.ab-bg *,.ab-hero{animation:none!important;transition:none!important;}}
</style>
"""

BG = '<div class="ab-bg"><div class="ab-au a"></div><div class="ab-au b"></div><div class="ab-floor"></div></div>'


def odometer(text):
    """Render a number string so each digit counts up on its own (works for 5,088 / 1.16% / 0.380 / 5 / 5)."""
    out = []
    d = 0
    for ch in text:
        if ch.isdigit():
            out.append(f'<span class="ab-dg" style="--to:{ch};animation-delay:{d * 0.09:.2f}s"></span>')
            d += 1
        else:
            out.append(f'<span class="ab-lit">{html.escape(ch) if ch != " " else "&nbsp;"}</span>')
    return f'<b class="ab-num">{"".join(out)}</b>'


HERO = (
    '<div class="ab-hero"><div>'
    '<div class="ab-badges"><span class="ab-badge g"><i></i>Sahulat FemHack 2026</span>'
    '<span class="ab-badge">Saylani IT</span><span class="ab-badge">Option 2</span></div>'
    '<h1>About the project</h1>'
    '<p>Sahulat FraudGuard AI is a payment risk monitor built for the Sahulat FemHack 2026 (Saylani IT). '
    'It is Option 2: Payment Fraud Detection. Its goal is to help the admin team identify risky payments quickly.</p>'
    '</div><div class="ab-orbit"><div class="ab-ring r1"></div><div class="ab-ring r2"></div><div class="ab-ring r3"></div>'
    '<div class="ab-core">🛡️</div></div></div>'
)

STATS = (
    '<div class="ab-stats">'
    f'<div class="ab-stat">{odometer("5,088")}<span>Payments (synthetic data)</span><div class="ab-chip">Synthetic</div></div>'
    f'<div class="ab-stat">{odometer("1.16%")}<span>Share of fraud</span><div class="ab-mini"><i style="--w:1.16%"></i></div></div>'
    f'<div class="ab-stat">{odometer("0.380")}<span>CV PR-AUC (Logistic Regression)</span><div class="ab-mini"><i style="--w:38%"></i></div></div>'
    f'<div class="ab-stat">{odometer("5 / 5")}<span>Manual tests passed</span>'
    '<div class="ab-dots">' + "".join(f'<i style="animation-delay:{0.3 + k * 0.1:.1f}s"></i>' for k in range(5)) + '</div></div>'
    '</div>'
)

MODEL = (
    '<div class="ab-sec"><small>Model</small><h2>How the model works</h2>'
    '<p>Two models were compared: Logistic Regression and Random Forest. Both were tested with 5-fold cross-validation. '
    'Logistic Regression had the higher PR-AUC, so it was selected. The threshold (0.9973) was chosen on training data only.</p></div>'
    '<div class="ab-two">'
    '<div class="ab-card"><h3>The selection process</h3><ol class="ab-tl">'
    '<li data-n="1"><b>Two models compared</b><span>Logistic Regression and Random Forest.</span></li>'
    '<li data-n="2"><b>5-fold cross-validation</b><span>Both models were tested the same way.</span></li>'
    '<li data-n="3"><b>Higher PR-AUC wins</b><span>Logistic Regression scored higher, so it was selected.</span></li>'
    '<li data-n="4"><b>Threshold set to 0.9973</b><span>Chosen on training data only.</span></li>'
    '</ol></div>'
    '<div class="ab-card"><h3>Model face-off</h3><div class="ab-duel">'
    '<div class="ab-m win"><span class="tag">SELECTED</span><h4>Logistic Regression</h4><p>Higher PR-AUC in 5-fold cross-validation.</p>'
    '<div class="sc">CV PR-AUC 0.380</div></div><div class="ab-vs">VS</div>'
    '<div class="ab-m"><h4>Random Forest</h4><p>Compared using the same 5-fold cross-validation.</p></div></div>'
    '<div class="ab-thr"><div class="ab-track"><span class="z l">Not flagged</span><span class="z r">Flagged</span>'
    '<i class="ab-mark"><b>Threshold 0.9973</b></i></div>'
    '<div class="ab-ticks"><span>0</span><span>0.5</span><span>1</span></div>'
    '<p class="ab-note">Payments scoring above the threshold are flagged for review.</p></div></div>'
    '</div>'
)

CASES = '<i class="ok" style="animation-delay:.1s">✓</i>' + "".join(
    f'<i class="miss" style="animation-delay:{0.15 + k * 0.06:.2f}s">✕</i>' for k in range(11)
)

LIMITS = (
    '<div class="ab-sec"><small>Transparency</small><h2>Honest limitations</h2>'
    '<p>On the test set, the model caught only 1 of 12 fraud cases (recall 0.083). The data is synthetic, and only two '
    'features (amount and method) are used. This is a decision-support tool, not a guaranteed fraud detector.</p></div>'
    '<div class="ab-card"><h3>Test set: the 12 fraud cases</h3>'
    f'<div class="ab-cases">{CASES}</div>'
    '<div class="ab-cap"><b>1 caught</b> · 11 not caught · recall 0.083</div></div>'
    '<div class="ab-lims">'
    '<div class="ab-lim"><div class="ci">📉</div><b>Low recall</b><span>Only 1 of 12 fraud cases was caught on the test set (recall 0.083).</span></div>'
    '<div class="ab-lim"><div class="ci">🧪</div><b>Synthetic data</b><span>The 5,088 payments in the dataset are synthetic.</span></div>'
    '<div class="ab-lim"><div class="ci">🧩</div><b>Only two features</b><span>The model uses just the amount and the payment method.</span></div>'
    '</div>'
    '<div class="ab-call">This is a decision-support tool, not a guaranteed fraud detector.</div>'
)

st.markdown(CSS + BG, unsafe_allow_html=True)
st.markdown('<div class="ab">' + HERO + STATS + MODEL + LIMITS + '</div>', unsafe_allow_html=True)

from src.chat_widget import render_chat_widget
render_chat_widget()