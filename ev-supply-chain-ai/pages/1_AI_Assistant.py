import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import streamlit as st
from dotenv import load_dotenv
from src.claude_agent import stream_response, SUGGESTED_QUESTIONS

load_dotenv()

st.set_page_config(page_title="AI Assistant · EVSage", page_icon="🤖", layout="wide")

st.markdown("""
<h2 style="background:linear-gradient(90deg,#00C851,#00aaff);
    -webkit-background-clip:text;-webkit-text-fill-color:transparent;margin-bottom:4px">
    🤖 EVSage — AI Supply Chain Assistant
</h2>
<p style="color:#90a4ae;margin-top:0">
    Powered by Claude · Expert in EV battery supply chains, fleet electrification, and India's 2030 Net Zero goals
</p>
""", unsafe_allow_html=True)

st.divider()

# ── Session state ─────────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
if "chat_started" not in st.session_state:
    st.session_state.chat_started = False

# ── Suggested questions (shown before first message) ─────────────────────────
if not st.session_state.chat_started:
    st.markdown("#### 💡 Try asking EVSage:")
    cols = st.columns(2)
    for i, q in enumerate(SUGGESTED_QUESTIONS):
        col = cols[i % 2]
        if col.button(f"  {q}", key=f"sq_{i}", use_container_width=True):
            st.session_state.messages.append({"role": "user", "content": q})
            st.session_state.chat_started = True
            st.rerun()
    st.divider()

# ── Chat history display ──────────────────────────────────────────────────────
for msg in st.session_state.messages:
    with st.chat_message(msg["role"], avatar="🧑‍💼" if msg["role"] == "user" else "⚡"):
        st.markdown(msg["content"])

# ── Chat input ────────────────────────────────────────────────────────────────
if prompt := st.chat_input("Ask about EV supply chains, battery health, risk mitigation, fleet TCO…"):
    st.session_state.chat_started = True
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar="🧑‍💼"):
        st.markdown(prompt)

    # Stream Claude's response
    with st.chat_message("assistant", avatar="⚡"):
        response_placeholder = st.empty()
        full_response = ""
        for chunk in stream_response(st.session_state.messages):
            full_response += chunk
            response_placeholder.markdown(full_response + "▌")
        response_placeholder.markdown(full_response)

    st.session_state.messages.append({"role": "assistant", "content": full_response})

# ── Sidebar controls ──────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### 🤖 EVSage Controls")
    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.chat_started = False
        st.rerun()

    st.divider()
    st.markdown("**EVSage knows about:**")
    topics = [
        "🔋 Battery chemistry (LFP vs NMC)",
        "⛏️ Lithium, Cobalt, Nickel supply chains",
        "🚛 Industrial fleet electrification",
        "🇮🇳 FAME-II, PLI scheme, SIAM data",
        "📊 Battery State of Health & APM",
        "🌏 Geopolitical supply chain risks",
        "💰 EV vs diesel TCO analysis",
        "🌿 Scope 1 & 2 carbon accounting",
    ]
    for t in topics:
        st.markdown(f"- {t}")

    st.divider()
    api_key_present = bool(os.getenv("ANTHROPIC_API_KEY"))
    if api_key_present:
        st.success("✅ API Key connected")
    else:
        st.error("❌ ANTHROPIC_API_KEY not set")
        st.markdown("""
**Setup:**
1. Copy `.env.example` → `.env`
2. Add your API key
3. Restart the app
""")
