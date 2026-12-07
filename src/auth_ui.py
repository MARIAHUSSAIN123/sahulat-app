"""Login, sign-up and welcome screens for Sahulat FraudGuard.

Built on src.auth (create_user / verify_user). Call check_login() as the gate in app.py:

    from src.auth_ui import check_login
    if not check_login():
        st.stop()

It relies on the shared black-purple CSS (orbit, .live, .grad, .welcome, .feat ...) that app.py
injects before the gate, and adds its own styles for the auth card.
"""
import html
import re

import streamlit as st

from src.auth import ITERATIONS, USERNAME_RE, create_user, init_users_table, verify_user
from src.logger import get_logger

log = get_logger("app")

ORBIT = ('<div class="orbit{cls}"><div class="ring r1"></div><div class="ring r2"></div><div class="ring r3"></div>'
         '<div class="core">🛡️</div></div>')

AUTH_CSS = """
<style>
/* ---------- left brand panel ---------- */
.au-brand{padding:8px 6px;animation:au-rise .9s var(--ease) both;}
.au-brand .orbit{margin:0 0 18px 0;}
.au-h1{margin:18px 0 12px;font-size:clamp(1.7rem,3.2vw,2.6rem);line-height:1.1;}
.au-lead{margin:0 0 22px;color:var(--muted);line-height:1.7;max-width:46ch;}
.au-feats{list-style:none;margin:0 0 22px;padding:0;display:grid;gap:12px;}
.au-feats li{display:flex;gap:14px;align-items:center;padding:12px 14px;border-radius:16px;background:rgba(18,11,36,.6);border:1px solid var(--line);
  backdrop-filter:blur(10px);animation:au-rise .7s var(--ease) both;transition:transform .35s var(--spring),border-color .3s;}
.au-feats li:nth-child(1){animation-delay:.2s}.au-feats li:nth-child(2){animation-delay:.32s}.au-feats li:nth-child(3){animation-delay:.44s}
.au-feats li:hover{transform:translateX(8px);border-color:var(--p2);}
.au-feats i{font-style:normal;width:42px;height:42px;border-radius:13px;display:grid;place-items:center;font-size:20px;flex:none;
  background:linear-gradient(135deg,rgba(124,58,237,.55),rgba(232,121,249,.3));}
.au-feats b{display:block;font-family:'Space Grotesk',sans-serif;font-size:.98rem;}
.au-feats span{color:var(--muted);font-size:.86rem;}
.au-trust{display:inline-flex;gap:10px;align-items:center;padding:10px 16px;border-radius:14px;font-size:.82rem;color:#d1fae5;
  background:rgba(52,211,153,.08);border:1px solid rgba(52,211,153,.3);}

/* ---------- right auth card ---------- */
.st-key-auth{padding:26px 30px 30px;border-radius:30px;border:1.5px solid transparent;backdrop-filter:blur(16px);
  background:linear-gradient(145deg,rgba(30,14,64,.94),rgba(10,6,22,.96)) padding-box,
    conic-gradient(from var(--ang),var(--p1),var(--p3),transparent 40%,var(--p2)) border-box;
  box-shadow:0 50px 100px -50px var(--p1);animation:au-rise .9s var(--ease) .1s both,rot 6s linear infinite;}
.st-key-auth .stTabs [data-baseweb="tab-list"]{width:100%;}
.st-key-auth .stTabs [data-baseweb="tab"]{flex:1;justify-content:center;}
.st-key-auth [data-testid="stForm"]{border:0;padding:0;background:none;animation:none;}
.st-key-auth [data-baseweb="input"],.st-key-auth [data-baseweb="base-input"]{background:rgba(255,255,255,.04)!important;}
.st-key-auth [data-baseweb="input"]{border:1px solid var(--line)!important;transition:border-color .25s,box-shadow .25s;}
.st-key-auth [data-baseweb="input"]:focus-within{border-color:var(--p3)!important;box-shadow:0 0 0 4px rgba(168,85,247,.18),0 0 30px -8px var(--p2);}
.st-key-auth label p{font-weight:600;color:#d9c9ff;}
.au-title{margin:6px 0 2px;font-family:'Space Grotesk',sans-serif;font-size:1.55rem;font-weight:700;letter-spacing:-.4px;}
.au-sub{margin:0 0 16px;color:var(--muted);font-size:.92rem;}

/* ---------- sign-up helpers ---------- */
.au-rules{list-style:none;margin:2px 0 8px;padding:0;display:grid;gap:4px;font-size:.82rem;}
.au-rules li{display:flex;gap:8px;align-items:center;color:var(--muted);transition:color .3s;}
.au-rules li::before{content:"○";width:16px;color:var(--muted);}
.au-rules li.ok{color:#a7f3d0;}
.au-rules li.ok::before{content:"✓";color:#34d399;font-weight:800;}
.au-rules li.bad{color:#fda4af;}
.au-rules li.bad::before{content:"✕";color:#f43f5e;font-weight:800;}
.au-meter{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin:4px 0 4px;}
.au-meter i{height:6px;border-radius:99px;background:rgba(255,255,255,.1);transform-origin:left;animation:au-seg .5s var(--ease) both;}
.au-metertxt{display:flex;justify-content:space-between;font-size:.78rem;color:var(--muted);margin-bottom:8px;}
.au-metertxt b{font-weight:700;}

/* ---------- welcome: signed-in pill ---------- */
.au-user{display:inline-flex;gap:8px;align-items:center;margin-top:16px;padding:7px 16px;border-radius:999px;font-size:.86rem;color:#ead9ff;
  background:rgba(168,85,247,.14);border:1px solid var(--line);animation:fade .6s var(--ease) .6s both;}
.au-user b{color:#fff;}

@keyframes au-rise{from{opacity:0;transform:translateY(20px)}to{opacity:1;transform:none}}
@keyframes au-seg{from{transform:scaleX(0)}to{transform:none}}
@media (prefers-reduced-motion:reduce){.st-key-auth,.au-brand,.au-feats li,.au-meter i{animation:none!important;}}
</style>
"""

BRAND_HTML = (
    '<div class="au-brand">'
    + ORBIT.format(cls=" sm")
    + '<span class="live"><i></i>Secure access</span>'
      '<h1 class="grad au-h1">Stop fraud before it settles.</h1>'
      '<p class="au-lead">Sahulat FraudGuard AI scores every payment, flags the risky ones, and keeps a full record for your admin team.</p>'
      '<ul class="au-feats">'
      '<li><i>⚡</i><div><b>Instant risk score</b><span>Every payment gets a score and a flag.</span></div></li>'
      '<li><i>📂</i><div><b>Bulk CSV scoring</b><span>Check many payments in one click.</span></div></li>'
      '<li><i>🗂️</i><div><b>Full audit trail</b><span>History and logs are always saved.</span></div></li>'
      '</ul>'
      f'<div class="au-trust">🔒 Passwords are salted and hashed with PBKDF2-SHA256 ({ITERATIONS:,} iterations).</div>'
      '</div>'
)


def _strength(pw):
    """Returns (score 0-4, label, colour) for the password strength meter."""
    score = 0
    if len(pw) >= 6:
        score += 1
    if len(pw) >= 10:
        score += 1
    if re.search(r"[a-z]", pw) and re.search(r"[A-Z]", pw):
        score += 1
    if re.search(r"\d", pw) and re.search(r"[^A-Za-z0-9]", pw):
        score += 1
    labels = ["Too short", "Weak", "Fair", "Good", "Strong"]
    colours = ["#f43f5e", "#f43f5e", "#fb923c", "#a855f7", "#34d399"]
    return score, labels[score], colours[score]


def _signup_callback():
    """Runs when 'Create account' is pressed (a callback, so the fields can be cleared safely)."""
    user = st.session_state.get("su_user", "")
    pw = st.session_state.get("su_pw", "")
    pw2 = st.session_state.get("su_pw2", "")
    if pw != pw2:
        st.session_state["su_msg"] = ("error", "Passwords do not match.")
        return
    ok, msg = create_user(user, pw)
    st.session_state["su_msg"] = ("success" if ok else "error", msg)
    if ok:
        for k in ("su_user", "su_pw", "su_pw2"):
            st.session_state[k] = ""


def _login_tab():
    st.markdown('<div class="au-title">Welcome back</div><div class="au-sub">Log in to open the dashboard.</div>',
                unsafe_allow_html=True)
    with st.form("login_form"):
        username = st.text_input("Username", placeholder="your_username")
        password = st.text_input("Password", type="password", placeholder="••••••••")
        submitted = st.form_submit_button("Login", use_container_width=True)
    if submitted:
        if not username.strip() or not password:
            st.warning("Enter your username and password.")
        else:
            with st.spinner("Verifying..."):
                ok = verify_user(username, password)
            if ok:
                st.session_state["authenticated"] = True
                st.session_state["username"] = username.strip()
                st.toast(f"Welcome back, {username.strip()}", icon="🔓")
                st.rerun()
            else:
                st.error("Incorrect username or password.")


def _signup_tab():
    st.markdown('<div class="au-title">Create your account</div><div class="au-sub">It only takes a few seconds.</div>',
                unsafe_allow_html=True)
    user = st.text_input("Username", key="su_user", placeholder="choose_a_username")
    pw = st.text_input("Password", type="password", key="su_pw", placeholder="at least 6 characters")
    pw2 = st.text_input("Confirm password", type="password", key="su_pw2", placeholder="repeat the password")

    # live feedback (updates when a field loses focus or Enter is pressed)
    u = user.strip()
    u_cls = "" if not u else ("ok" if USERNAME_RE.match(u) else "bad")
    p_cls = "" if not pw else ("ok" if len(pw) >= 6 else "bad")
    m_cls = "" if not pw2 else ("ok" if pw == pw2 else "bad")
    st.markdown(
        '<ul class="au-rules">'
        f'<li class="{u_cls}">Username: 3 to 20 characters, letters, numbers and _</li>'
        f'<li class="{p_cls}">Password: at least 6 characters</li>'
        f'<li class="{m_cls}">Both passwords match</li></ul>',
        unsafe_allow_html=True,
    )
    if pw:
        score, label, colour = _strength(pw)
        segs = "".join(
            f'<i style="background:{colour if k < max(score, 1) else "rgba(255,255,255,.1)"};animation-delay:{k * 0.06:.2f}s"></i>'
            for k in range(4)
        )
        st.markdown(f'<div class="au-meter">{segs}</div>'
                    f'<div class="au-metertxt"><span>Password strength</span><b style="color:{colour}">{html.escape(label)}</b></div>',
                    unsafe_allow_html=True)

    st.button("Create account", use_container_width=True, on_click=_signup_callback)
    msg = st.session_state.pop("su_msg", None)
    if msg:
        (st.success if msg[0] == "success" else st.error)(msg[1])


def show_welcome():
    """Welcome screen shown after login, then the dashboard."""
    name = html.escape(str(st.session_state.get("username", "")))
    pill = f'<div class="au-user">Signed in as <b>{name}</b></div>' if name else ""
    st.markdown(
        '<div class="welcome"><span class="live"><i></i>Access granted</span>'
        '<h1 class="grad type">Welcome to Sahulat FraudGuard</h1>'
        '<div class="sub">Payment Risk Monitor</div>'
        '<p>Your dashboard is ready. Explore the features below and continue.</p>'
        f'{pill}'
        '<div class="boot"><div>Authenticated</div><div>Secure session started</div><div>Dashboard ready</div></div></div>',
        unsafe_allow_html=True,
    )
    features = [
        ("🔍", "Single payment", "Enter one payment and see its risk score and flag"),
        ("📂", "CSV batch", "Score multiple payments at once"),
        ("🗂️", "History", "Every prediction is saved in SQLite"),
        ("📜", "Logs", "App events and errors in one place"),
    ]
    cards = "".join(
        f'<div class="feat"><div class="fi">{icon}</div><b>{title}</b><span>{desc}</span></div>'
        for icon, title, desc in features
    )
    st.markdown(f'<div class="feats">{cards}</div>', unsafe_allow_html=True)
    _, mid, _ = st.columns([1, 1, 1])
    with mid:
        if st.button("Open dashboard", use_container_width=True):
            st.session_state["welcomed"] = True
            log.info("Dashboard opened")
            st.rerun()


def check_login():
    """True only after a successful login and the welcome screen."""
    init_users_table()
    st.markdown(AUTH_CSS, unsafe_allow_html=True)
    if st.session_state.get("authenticated"):
        if st.session_state.get("welcomed"):
            return True
        show_welcome()
        return False

    left, right = st.columns([1.1, 1], gap="large", vertical_alignment="center")
    with left:
        st.markdown(BRAND_HTML, unsafe_allow_html=True)
    with right:
        with st.container(key="auth"):
            tab_login, tab_signup = st.tabs(["🔐 Login", "✨ Sign up"])
            with tab_login:
                _login_tab()
            with tab_signup:
                _signup_tab()
    return False