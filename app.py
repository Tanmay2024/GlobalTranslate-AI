import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
import pyperclip
import os

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="GlobalTranslate AI",
    page_icon="🌐",
    layout="wide"
)

# ---------------- CSS ---------------- #

st.markdown("""
<style>

.stApp{
    background:
    radial-gradient(circle at top left,#2563eb33,transparent 35%),
    radial-gradient(circle at top right,#8b5cf633,transparent 35%),
    radial-gradient(circle at bottom,#06b6d433,transparent 35%),
    #0f172a;
}

/* Title */

.main-title{
    text-align:center;
    font-size:55px;
    font-weight:700;
    color:white;
    margin-bottom:5px;
    animation: glow 3s ease-in-out infinite;
}

@keyframes glow{

0%{
text-shadow:0 0 10px #3b82f6;
}

50%{
text-shadow:0 0 30px #8b5cf6;
}

100%{
text-shadow:0 0 10px #3b82f6;
}

}

.subtitle{
    text-align:center;
    color:#cbd5e1;
    font-size:18px;
    margin-bottom:25px;
}

/* Cards */

.result-card{
    background: rgba(255,255,255,0.05);
    backdrop-filter: blur(15px);
    border:1px solid rgba(255,255,255,0.1);
    border-radius:20px;
    padding:20px;
    min-height:180px;
    margin-bottom:20px;
}

.result-text{
    color:white;
    font-size:22px;
    line-height:1.8;
}

/* Stats */

.stats{
    background: rgba(255,255,255,0.05);
    backdrop-filter: blur(15px);
    border:1px solid rgba(255,255,255,0.1);
    border-radius:15px;
    padding:12px;
    text-align:center;
    color:white;
    margin-top:15px;
}

/* Buttons */

.stButton > button{
    border-radius:12px;
    font-weight:600;
}

/* Footer */

.footer{
    text-align:center;
    color:#94a3b8;
    margin-top:25px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ---------------- #

st.markdown(
"""
<div style='text-align:center;font-size:70px;margin-bottom:-10px;'>
🌐
</div>
""",
unsafe_allow_html=True
)

st.markdown(
    '<div class="main-title">GlobalTranslate AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">AI Powered Language Translator</div>',
    unsafe_allow_html=True
)

# ---------------- LANGUAGES ---------------- #

languages = {
    "English":"en",
    "Hindi":"hi",
    "Telugu":"te",
    "Tamil":"ta",
    "French":"fr",
    "German":"de",
    "Spanish":"es",
    "Japanese":"ja",
    "Chinese":"zh-cn"
}

# ---------------- SELECTORS ---------------- #

c1, c2 = st.columns(2)

with c1:
    source_lang = st.selectbox(
        "🌐 Source Language",
        list(languages.keys())
    )

with c2:
    target_lang = st.selectbox(
        "🎯 Target Language",
        list(languages.keys()),
        index=2
    )

# ---------------- MAIN LAYOUT ---------------- #

left, right = st.columns(2)

with left:

    st.markdown("### ✍ Source Text")

    text = st.text_area(
        "",
        height=180,
        placeholder="Type your text here..."
    )

with right:

    st.markdown("### 🌍 Translation")

    if "translated" not in st.session_state:

        st.markdown("""
        <div class="result-card">
            <p style="text-align:center;color:#94a3b8;margin-top:70px;">
            Translation will appear here...
            </p>
        </div>
        """, unsafe_allow_html=True)

    else:

        st.markdown(
            f"""
            <div class="result-card">
                <div class="result-text">
                {st.session_state["translated"]}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

# ---------------- BUTTONS ---------------- #

b1, b2, b3, b4 = st.columns(4)

with b1:
    translate_btn = st.button(
        "🚀 Translate",
        use_container_width=True
    )

with b2:
    copy_btn = st.button(
        "📋 Copy",
        use_container_width=True
    )

with b3:
    speak_btn = st.button(
        "🔊 Speak",
        use_container_width=True
    )

with b4:
    clear_btn = st.button(
        "🗑 Clear",
        use_container_width=True
    )

# ---------------- TRANSLATE ---------------- #

if translate_btn:

    if text.strip():

        try:

            translated = GoogleTranslator(
                source=languages[source_lang],
                target=languages[target_lang]
            ).translate(text)

            st.session_state["translated"] = translated
            st.session_state["target_lang"] = languages[target_lang]

            st.rerun()

        except Exception as e:
            st.error(f"Translation Error: {e}")

    else:
        st.warning("Please enter text.")

# ---------------- COPY ---------------- #

if copy_btn:

    if "translated" in st.session_state:

        pyperclip.copy(
            st.session_state["translated"]
        )

        st.success("Copied Successfully!")

# ---------------- SPEAK ---------------- #

if speak_btn:

    if "translated" in st.session_state:

        try:

            tts = gTTS(
                text=st.session_state["translated"],
                lang=st.session_state["target_lang"]
            )

            tts.save("translation.mp3")

            audio_file = open(
                "translation.mp3",
                "rb"
            )

            st.audio(audio_file.read())

        except:
            st.warning(
                "Speech unavailable for selected language."
            )

# ---------------- CLEAR ---------------- #

if clear_btn:

    st.session_state.clear()
    st.rerun()

# ---------------- STATS ---------------- #

if "translated" in st.session_state:

    words = len(
        st.session_state["translated"].split()
    )

    chars = len(
        st.session_state["translated"]
    )

    st.markdown(
        f"""
        <div class="stats">
        📝 Words: <b>{words}</b>
        &nbsp;&nbsp;&nbsp;&nbsp;|&nbsp;&nbsp;&nbsp;&nbsp;
        🔤 Characters: <b>{chars}</b>
        </div>
        """,
        unsafe_allow_html=True
    )

# ---------------- FOOTER ---------------- #

st.markdown("---")

st.markdown("""
<div class="footer">
Developed by <b>Tanmay Guruvugari</b><br>
CodeAlpha Artificial Intelligence Internship 2026
</div>
""", unsafe_allow_html=True)