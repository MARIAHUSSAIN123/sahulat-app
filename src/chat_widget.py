import json

import streamlit.components.v1 as components

from src.faq import faq_entries, FALLBACK

WIDGET_JS = r"""
(function () {
  if (document.getElementById('fg-chat-root')) return;
  var DATA = __DATA__;

  var css = [
    ".fg-fab{position:fixed;right:24px;bottom:24px;width:64px;height:64px;border-radius:50%;border:0;cursor:pointer;background:linear-gradient(135deg,#7c3aed,#e879f9);box-shadow:0 14px 34px -8px #a855f7;z-index:999999;font-size:30px;transition:transform .3s}",
    ".fg-fab:hover{transform:scale(1.08)}",
    ".fg-panel{position:fixed;right:24px;bottom:100px;width:360px;max-width:calc(100vw - 24px);height:min(480px,calc(100vh - 140px));display:none;flex-direction:column;background:#0d0818;border:1px solid rgba(168,85,247,.4);border-radius:22px;box-shadow:0 30px 60px -20px #7c3aed;z-index:999999;overflow:hidden;font-family:Outfit,sans-serif;color:#f4efff;box-sizing:border-box}",
    ".fg-panel.open{display:flex}",
    ".fg-head{display:flex;align-items:center;gap:10px;padding:14px 16px;background:linear-gradient(135deg,rgba(124,58,237,.5),rgba(232,121,249,.25));border-bottom:1px solid rgba(168,85,247,.3)}",
    ".fg-title{flex:1;font-family:'Space Grotesk',sans-serif;font-weight:700}",
    ".fg-btn{background:rgba(255,255,255,.1);border:0;color:#fff;border-radius:10px;padding:6px 10px;cursor:pointer;font-size:14px}",
    ".fg-msgs{flex:1;overflow-y:auto;padding:14px;display:flex;flex-direction:column;gap:10px}",
    ".fg-m{max-width:82%;padding:10px 14px;border-radius:14px;font-size:14px;line-height:1.5}",
    ".fg-bot{align-self:flex-start;background:rgba(168,85,247,.16);border:1px solid rgba(168,85,247,.3)}",
    ".fg-user{align-self:flex-end;background:linear-gradient(110deg,#7c3aed,#e879f9);color:#fff}",
    ".fg-row{display:flex;align-items:center;gap:8px;padding:12px;border-top:1px solid rgba(168,85,247,.25);box-sizing:border-box;width:100%}",
    ".fg-in{flex:1 1 0;min-width:0;width:100%;box-sizing:border-box;background:#140c26;border:1px solid rgba(168,85,247,.3);color:#f4efff;border-radius:12px;padding:10px 12px;outline:none;font-size:14px}",
    ".fg-send{flex:0 0 auto;background:linear-gradient(110deg,#7c3aed,#e879f9);border:0;color:#fff;border-radius:12px;padding:10px 14px;cursor:pointer;font-weight:700;font-size:14px}",
    ".fg-mic{flex:0 0 auto;background:rgba(168,85,247,.2);border:1px solid rgba(168,85,247,.4);color:#fff;border-radius:12px;padding:8px 12px;cursor:pointer;font-size:16px}",
    ".fg-mic.on{background:#f43f5e;animation:fgp 1s infinite}",
    "@keyframes fgp{0%,100%{box-shadow:0 0 0 0 rgba(244,63,94,.6)}50%{box-shadow:0 0 0 10px rgba(244,63,94,0)}}",
    "@media (max-width:500px){.fg-panel{left:8px;right:8px;bottom:84px;width:auto;max-width:none;height:min(460px,calc(100vh - 110px))}.fg-fab{right:14px;bottom:14px;width:56px;height:56px;font-size:26px}.fg-row{padding:10px;gap:6px}.fg-send{padding:10px 12px}.fg-m{max-width:88%}}"
  ].join("");

  var style = document.createElement("style");
  style.textContent = css;
  document.head.appendChild(style);

  var root = document.createElement("div");
  root.id = "fg-chat-root";
  root.innerHTML =
    '<button class="fg-fab" id="fg-fab" title="Chat with us">🤖</button>' +
    '<div class="fg-panel" id="fg-panel">' +
      '<div class="fg-head"><div class="fg-title">FraudGuard Assistant</div>' +
      '<button class="fg-btn" id="fg-spk" title="Voice reply on/off">🔊</button>' +
      '<button class="fg-btn" id="fg-x" title="Close">✕</button></div>' +
      '<div class="fg-msgs" id="fg-msgs"></div>' +
      '<div class="fg-row">' +
        '<button class="fg-mic" id="fg-mic" title="Speak your question">🎤</button>' +
        '<input class="fg-in" id="fg-in" placeholder="Type or speak..." />' +
        '<button class="fg-send" id="fg-send">Send</button>' +
      '</div>' +
    '</div>';
  document.body.appendChild(root);

  var fab = document.getElementById("fg-fab");
  var panel = document.getElementById("fg-panel");
  var msgs = document.getElementById("fg-msgs");
  var input = document.getElementById("fg-in");
  var micBtn = document.getElementById("fg-mic");
  var spkBtn = document.getElementById("fg-spk");
  var speakOn = true;

  function addMsg(role, text) {
    var d = document.createElement("div");
    d.className = "fg-m " + (role === "user" ? "fg-user" : "fg-bot");
    d.textContent = text;
    msgs.appendChild(d);
    msgs.scrollTop = msgs.scrollHeight;
  }

  function speak(text) {
    if (!speakOn || !window.speechSynthesis) return;
    window.speechSynthesis.cancel();
    var u = new SpeechSynthesisUtterance(text);
    u.lang = "en-IN";
    window.speechSynthesis.speak(u);
  }

  function answer(q) {
    var lower = q.toLowerCase();
    for (var i = 0; i < DATA.faq.length; i++) {
      var keys = DATA.faq[i].keys;
      for (var j = 0; j < keys.length; j++) {
        if (lower.indexOf(keys[j]) !== -1) return DATA.faq[i].text;
      }
    }
    return DATA.fallback;
  }

  function send(q) {
    q = (q || "").trim();
    if (!q) return;
    addMsg("user", q);
    var r = answer(q);
    addMsg("bot", r);
    speak(r);
    input.value = "";
  }

  fab.onclick = function () { panel.classList.toggle("open"); input.focus(); };
  document.getElementById("fg-x").onclick = function () { panel.classList.remove("open"); };
  spkBtn.onclick = function () {
    speakOn = !speakOn;
    spkBtn.textContent = speakOn ? "🔊" : "🔇";
    if (!speakOn && window.speechSynthesis) window.speechSynthesis.cancel();
  };
  document.getElementById("fg-send").onclick = function () { send(input.value); };
  input.addEventListener("keydown", function (e) { if (e.key === "Enter") send(input.value); });

  var SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  micBtn.onclick = function () {
    if (!SR) {
      addMsg("bot", "Voice input is not supported in this browser. Please use Chrome or Edge.");
      return;
    }
    var rec = new SR();
    rec.lang = "en-IN";
    rec.interimResults = false;
    rec.onstart = function () { micBtn.classList.add("on"); };
    rec.onend = function () { micBtn.classList.remove("on"); };
    rec.onerror = function () {
      micBtn.classList.remove("on");
      addMsg("bot", "Microphone error. Please allow microphone access and try again.");
    };
    rec.onresult = function (e) { send(e.results[0][0].transcript); };
    rec.start();
  };

  addMsg("bot", "Hi! Ask me about the model, threshold, recall, data or limitations. You can type or use the mic.");
})();
"""


def render_chat_widget():
    """Floating chat button and panel, shown at the bottom right of every page."""
    data = json.dumps({"faq": faq_entries(), "fallback": FALLBACK})
    code = WIDGET_JS.replace("__DATA__", data)
    components.html(
        "<script>(function(){"
        "var code=" + json.dumps(code) + ";"
        "var p=window.parent.document;"
        "if(p.getElementById('fg-chat-script'))return;"
        "var s=p.createElement('script');"
        "s.id='fg-chat-script';s.textContent=code;p.body.appendChild(s);"
        "})();</script>",
        height=0,
    )

    