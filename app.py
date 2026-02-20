"""
DSA Tutor — Gradio Chat Interface (Professional UI)

Premium dark-themed chat UI with bot/user avatars.
Connects directly to the ADK agent.

Usage:
    python app.py
    Opens at http://localhost:7860
"""

import asyncio
import os
import base64
import gradio as gr
import session_manager

# ─── Create avatar images ───────────────────────────────────────────────────
ASSETS_DIR = os.path.join(os.path.dirname(__file__), "assets")
os.makedirs(ASSETS_DIR, exist_ok=True)

# Bot avatar — robot teacher (SVG → PNG via base64)
BOT_AVATAR_SVG = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#6C63FF"/>
      <stop offset="100%" style="stop-color:#3B82F6"/>
    </linearGradient>
  </defs>
  <circle cx="100" cy="100" r="100" fill="url(#bg)"/>
  <rect x="55" y="60" width="90" height="70" rx="15" fill="#fff" opacity="0.95"/>
  <circle cx="80" cy="90" r="10" fill="#6C63FF"/>
  <circle cx="120" cy="90" r="10" fill="#6C63FF"/>
  <circle cx="80" cy="90" r="4" fill="#fff"/>
  <circle cx="120" cy="90" r="4" fill="#fff"/>
  <rect x="75" y="110" width="50" height="6" rx="3" fill="#6C63FF"/>
  <rect x="85" y="45" width="30" height="20" rx="5" fill="#FFD700"/>
  <polygon points="100,30 120,50 80,50" fill="#FFD700"/>
  <rect x="60" y="135" width="80" height="35" rx="10" fill="#fff" opacity="0.9"/>
  <rect x="70" y="145" width="15" height="15" rx="3" fill="#10B981"/>
  <rect x="92" y="145" width="15" height="15" rx="3" fill="#F59E0B"/>
  <rect x="115" y="145" width="15" height="15" rx="3" fill="#EF4444"/>
</svg>'''

USER_AVATAR_SVG = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
  <defs>
    <linearGradient id="ubg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#10B981"/>
      <stop offset="100%" style="stop-color:#059669"/>
    </linearGradient>
  </defs>
  <circle cx="100" cy="100" r="100" fill="url(#ubg)"/>
  <circle cx="100" cy="75" r="30" fill="#fff" opacity="0.95"/>
  <path d="M50 160 Q50 120 100 115 Q150 120 150 160" fill="#fff" opacity="0.9"/>
  <circle cx="90" cy="72" r="4" fill="#059669"/>
  <circle cx="110" cy="72" r="4" fill="#059669"/>
  <path d="M90 85 Q100 92 110 85" fill="none" stroke="#059669" stroke-width="2.5"/>
</svg>'''


def _save_avatar(svg_content: str, filename: str) -> str:
    """Save SVG avatar to file."""
    path = os.path.join(ASSETS_DIR, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(svg_content)
    return path


BOT_AVATAR_PATH = _save_avatar(BOT_AVATAR_SVG, "bot_avatar.svg")
USER_AVATAR_PATH = _save_avatar(USER_AVATAR_SVG, "user_avatar.svg")

# ─── State ───────────────────────────────────────────────────────────────────
_default_session_id = None


async def _ensure_session() -> str:
    global _default_session_id
    if _default_session_id is None:
        _default_session_id = await session_manager.create_session()
    return _default_session_id


async def respond(message: str, history: list) -> str:
    """Handle a chat message: send to ADK agent, return response."""
    if not message.strip():
        return ""

    session_id = await _ensure_session()

    try:
        result = await session_manager.send_message(session_id, message)
        response = result.get("response", "")
        return response if response else "Let me think about that... Could you rephrase your question?"

    except Exception as e:
        error_msg = str(e)
        if "429" in error_msg or "rate" in error_msg.lower():
            return "⏳ Rate limit hit. Please wait a few seconds and try again."
        return "I encountered an issue processing your request. Please try asking again."


# ─── Premium CSS ─────────────────────────────────────────────────────────────
custom_css = """
/* ─── Global ─── */
.gradio-container {
    max-width: 950px !important;
    margin: 0 auto !important;
    font-family: 'Segoe UI', system-ui, -apple-system, sans-serif !important;
}

/* ─── Header ─── */
.header-section {
    text-align: center;
    padding: 20px 0 10px 0;
}
.header-section h1 {
    font-size: 2em !important;
    font-weight: 700 !important;
    margin-bottom: 4px !important;
}
.header-section p {
    opacity: 0.7;
    font-size: 0.95em;
    margin: 0 !important;
}
.badge-row {
    display: flex;
    justify-content: center;
    gap: 8px;
    margin-top: 10px;
    flex-wrap: wrap;
}
.badge {
    display: inline-block;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 0.75em;
    font-weight: 600;
    letter-spacing: 0.5px;
}
.badge-adk { background: rgba(108, 99, 255, 0.2); color: #a5a0ff; border: 1px solid rgba(108, 99, 255, 0.3); }
.badge-groq { background: rgba(249, 115, 22, 0.2); color: #fb923c; border: 1px solid rgba(249, 115, 22, 0.3); }
.badge-tools { background: rgba(16, 185, 129, 0.2); color: #6ee7b7; border: 1px solid rgba(16, 185, 129, 0.3); }

/* ─── Chat area ─── */
.chatbot-container {
    border: 1px solid rgba(255,255,255,0.08) !important;
    border-radius: 16px !important;
    overflow: hidden;
}

/* ─── Input area ─── */
.input-row {
    margin-top: 8px !important;
}
.input-row textarea {
    border-radius: 12px !important;
    padding: 12px 16px !important;
    font-size: 0.95em !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    transition: border-color 0.2s, box-shadow 0.2s !important;
}
.input-row textarea:focus {
    border-color: #6C63FF !important;
    box-shadow: 0 0 0 3px rgba(108, 99, 255, 0.15) !important;
}

/* ─── Send button ─── */
.send-btn {
    border-radius: 12px !important;
    font-weight: 600 !important;
    font-size: 0.95em !important;
    min-height: 46px !important;
    transition: transform 0.1s, box-shadow 0.2s !important;
}
.send-btn:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 12px rgba(108, 99, 255, 0.3) !important;
}

/* ─── Suggestion chips ─── */
.suggestions {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
    justify-content: center;
    margin-top: 12px;
    padding: 0 10px;
}
.chip {
    padding: 6px 16px;
    border-radius: 20px;
    font-size: 0.82em;
    cursor: pointer;
    border: 1px solid rgba(255,255,255,0.12);
    background: rgba(255,255,255,0.04);
    color: rgba(255,255,255,0.8);
    transition: all 0.2s;
}
.chip:hover {
    background: rgba(108, 99, 255, 0.15);
    border-color: rgba(108, 99, 255, 0.4);
    color: #fff;
}

/* ─── Footer ─── */
.footer {
    text-align: center;
    padding: 12px 0;
    opacity: 0.4;
    font-size: 0.78em;
}
"""

# ─── Welcome message ────────────────────────────────────────────────────────
WELCOME_MSG = """👋 **Hey there! I'm your DSA Tutor.**

I can help you with:
- 🧩 **LeetCode problems** — step-by-step solutions
- 📚 **DSA concepts** — arrays, trees, graphs, DP, and more
- 🐍 **Python tips** — list comprehensions, decorators, etc.
- 💡 **General CS questions** — APIs, Git, OOP, interviews

**Just type a question to start!** For example:
> *"Help me solve Two Sum"*
> *"Explain dynamic programming"*
> *"What is a hash table?"*"""

# ─── Build Gradio UI ────────────────────────────────────────────────────────
with gr.Blocks(
    title="DSA Tutor — ADK Agent",
    css=custom_css,
) as app:

    # Header
    gr.HTML("""
    <div class="header-section">
        <h1>🤖 DSA Tutor Agent</h1>
        <p>Your AI-powered Data Structures & Algorithms tutor</p>
        <div class="badge-row">
            <span class="badge badge-adk">Google ADK</span>
            <span class="badge badge-groq">Groq LLM</span>
            <span class="badge badge-tools">8 Tools</span>
        </div>
    </div>
    """)

    # Chat
    chatbot = gr.Chatbot(
        value=[{"role": "assistant", "content": WELCOME_MSG}],
        height=480,
        elem_classes=["chatbot-container"],
        avatar_images=(USER_AVATAR_PATH, BOT_AVATAR_PATH),
    )

    # Input
    with gr.Row(elem_classes=["input-row"]):
        msg = gr.Textbox(
            placeholder="Ask me anything about DSA, Python, or LeetCode...",
            show_label=False,
            lines=1,
            scale=5,
        )
        submit_btn = gr.Button("Send ➤", variant="primary", scale=1, elem_classes=["send-btn"])

    # Suggestion chips
    gr.HTML("""
    <div class="suggestions">
        <span class="chip" onclick="document.querySelector('textarea').value='Help me solve Two Sum'; document.querySelector('textarea').dispatchEvent(new Event('input', {bubbles:true}));">💡 Two Sum</span>
        <span class="chip" onclick="document.querySelector('textarea').value='Explain binary search'; document.querySelector('textarea').dispatchEvent(new Event('input', {bubbles:true}));">🔍 Binary Search</span>
        <span class="chip" onclick="document.querySelector('textarea').value='What is dynamic programming?'; document.querySelector('textarea').dispatchEvent(new Event('input', {bubbles:true}));">🧠 Dynamic Programming</span>
        <span class="chip" onclick="document.querySelector('textarea').value='Explain linked lists'; document.querySelector('textarea').dispatchEvent(new Event('input', {bubbles:true}));">🔗 Linked Lists</span>
        <span class="chip" onclick="document.querySelector('textarea').value='Python list comprehensions'; document.querySelector('textarea').dispatchEvent(new Event('input', {bubbles:true}));">🐍 Python Tips</span>
    </div>
    """)

    # Footer
    gr.HTML('<div class="footer">Built with Google ADK (Agent Development Kit) · Groq Llama 3.3 70B</div>')

    # ─── Event Handlers ──────────────────────────────────────────────────
    async def user_submit(message, history):
        if not message.strip():
            return history, ""
        history = history + [{"role": "user", "content": message}]
        response = await respond(message, history)
        history = history + [{"role": "assistant", "content": response}]
        return history, ""

    submit_btn.click(fn=user_submit, inputs=[msg, chatbot], outputs=[chatbot, msg])
    msg.submit(fn=user_submit, inputs=[msg, chatbot], outputs=[chatbot, msg])


# ─── Launch ──────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("[OK] DSA Tutor Gradio starting...")
    print("[OK] ADK Agent: dsa_tutor (8 tools)")
    print("[OK] Model: Groq llama-3.3-70b-versatile")
    print("[OK] Avatars: bot + student SVG avatars")
    app.launch(
        server_name="0.0.0.0",
        server_port=7860,
    )
