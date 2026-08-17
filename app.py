import time
import streamlit as st
from dotenv import load_dotenv

from utils.audio_processor import process_audio
from core.transcriber import transcribe_chunks
from core.extractor import extract_action_items, extract_key_decisions, extract_questions
from core.summarize import summarize, generate_title
from core.rag_engine import ask_question, build_rag_chain

load_dotenv()

st.set_page_config(
    page_title="MeetingMind AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown('''
<style>
:root{
  --primary:#4d38d6; --primary-dark:#3825b0; --soft:#eeeaff;
  --bg:#f7f8fb; --border:#e4e6ec; --muted:#747783;
}
.stApp{background:var(--bg)}
#MainMenu,footer,header{visibility:hidden}
.block-container{padding-top:1rem;max-width:1350px}
.topbar{background:#fff;border:1px solid var(--border);border-radius:14px;
padding:.9rem 1.25rem;display:flex;justify-content:space-between;
align-items:center;margin-bottom:1.4rem}
.brand{color:var(--primary);font-size:1.2rem;font-weight:800}
.hero{text-align:center;padding:1.6rem 0 1.3rem}
.hero h1{margin:0;font-size:3rem;font-weight:800;line-height:1.08}
.hero p,.muted{color:var(--muted)}
.card{background:#fff;border:1px solid var(--border);border-radius:14px;
padding:1.1rem;box-shadow:0 4px 18px rgba(20,20,40,.035)}
.feature{text-align:center;min-height:140px}
.icon{width:42px;height:42px;border-radius:50%;display:inline-flex;
align-items:center;justify-content:center;background:var(--soft);
color:var(--primary);margin-bottom:.7rem}
.section-title{font-size:.92rem;font-weight:700;margin-bottom:.7rem}
.processing-wrap{min-height:65vh;display:flex;align-items:center;justify-content:center}
.processing-card{width:430px;max-width:90vw;background:white;border:1px solid var(--border);
border-radius:18px;padding:2.2rem;text-align:center;box-shadow:0 12px 34px rgba(30,30,60,.07)}
.pulse{width:80px;height:80px;margin:0 auto 1rem;border-radius:50%;
background:var(--soft);color:var(--primary);display:flex;align-items:center;
justify-content:center;font-size:2rem;border:2px solid #ddd5ff}
[data-testid="stSidebar"]{background:#fff;border-right:1px solid var(--border)}
.dash-title{font-size:1.75rem;font-weight:800;margin-bottom:.3rem}
.pill{display:inline-block;padding:.25rem .55rem;border-radius:999px;
background:var(--soft);color:var(--primary);font-size:.72rem}
.stButton>button{border-radius:10px!important;min-height:42px;font-weight:700}
div[data-testid="stButton"]>button[kind="primary"]{
background:var(--primary);border-color:var(--primary)}
[data-testid="stChatMessage"]{background:#fff;border:1px solid var(--border);
border-radius:12px;padding:.55rem .7rem;margin-bottom:.6rem}

/* Hide Streamlit's small "Press Enter to apply/submit" helper text */
[data-testid="InputInstructions"]{
    display:none !important;
}

</style>
''', unsafe_allow_html=True)

defaults = {
    "page": "home",
    "result": None,
    "chat_history": [],
    "source": "",
    "processing_message": "Preparing meeting..."
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

def topbar(active):
    st.markdown(
        f'<div class="topbar"><div class="brand">MeetingMind</div>'
        f'<div class="muted">{active} &nbsp; ◐</div></div>',
        unsafe_allow_html=True
    )

def process_new_meeting(source):
    st.session_state.processing_message = "Processing audio..."
    chunks = process_audio(source)

    st.session_state.processing_message = "Transcribing meeting..."
    transcript = transcribe_chunks(chunks, translation=False)

    st.session_state.processing_message = "Generating title..."
    title = generate_title(transcript)

    st.session_state.processing_message = "Creating summary..."
    summary = summarize(transcript)

    st.session_state.processing_message = "Extracting action items..."
    action_items = extract_action_items(transcript)

    st.session_state.processing_message = "Extracting key decisions..."
    decisions = extract_key_decisions(transcript)

    st.session_state.processing_message = "Extracting open questions..."
    questions = extract_questions(transcript)

    st.session_state.processing_message = "Building RAG knowledge base..."
    rag_chain = build_rag_chain(transcript)

    return {
        "title": title,
        "transcript": transcript,
        "summary": summary,
        "action_items": action_items,
        "key_decisions": decisions,
        "open_questions": questions,
        "rag_chain": rag_chain
    }

def render_home():
    topbar("Home")
    st.markdown('''
    <div class="hero">
      <h1>Turn your meetings into<br>insights</h1>
      <p>Instantly generate summaries, extract action items, and query your meeting transcripts.</p>
    </div>
    ''', unsafe_allow_html=True)

    _, center, _ = st.columns([1.2, 4.4, 1.2])
    with center:
        with st.container(border=True):
            with st.form("process_meeting_form", clear_on_submit=False):
                source = st.text_input(
                    "Meeting URL or local file path",
                    placeholder="https://www.youtube.com/watch?v=... or E:\\meeting.mp4"
                )
                process_submit = st.form_submit_button(
                    "✨ Process Meeting",
                    type="primary",
                    use_container_width=True
                )

            if process_submit:
                if not source.strip():
                    st.warning("Please enter a YouTube URL or local file path.")
                else:
                    st.session_state.source = source.strip()
                    st.session_state.chat_history = []
                    st.session_state.page = "processing"
                    st.rerun()

    st.markdown("<h3 style='text-align:center;margin-top:3rem'>What you'll get</h3>",
                unsafe_allow_html=True)
    cols = st.columns(4)
    data = [
        ("📄","Summary","Concise overview of the discussion."),
        ("✓","Action Items","Clear next steps, owners and deadlines."),
        ("⚖","Key Decisions","Important decisions made in the meeting."),
        ("💬","Ask Questions","Chat with the meeting through RAG.")
    ]
    for col, (ico, title, desc) in zip(cols, data):
        with col:
            st.markdown(
                f'<div class="card feature"><div class="icon">{ico}</div>'
                f'<div style="font-weight:700">{title}</div>'
                f'<div class="muted" style="font-size:.82rem">{desc}</div></div>',
                unsafe_allow_html=True
            )

def render_processing():
    topbar("Processing")
    holder = st.empty()
    with holder.container():
        st.markdown(
            f'''<div class="processing-wrap"><div class="processing-card">
            <div class="pulse">◉</div>
            <h3 style="color:#3a28bd">Processing Meeting</h3>
            <div class="muted">{st.session_state.processing_message}</div>
            <div style="height:5px;background:#ececf2;border-radius:999px;margin-top:1.3rem">
              <div style="width:62%;height:100%;background:#4d38d6;border-radius:999px"></div>
            </div>
            <div class="muted" style="font-size:.67rem;margin-top:.55rem">This may take a few minutes.</div>
            </div></div>''',
            unsafe_allow_html=True
        )
    try:
        st.session_state.result = process_new_meeting(st.session_state.source)
        st.session_state.page = "dashboard"
        time.sleep(.2)
        st.rerun()
    except Exception as e:
        holder.empty()
        st.error(f"Processing failed: {e}")
        if st.button("← Back"):
            st.session_state.page = "home"
            st.rerun()

def render_dashboard():
    r = st.session_state.result
    if not r:
        st.session_state.page = "home"
        st.rerun()
        return

    with st.sidebar:
        st.markdown("### 🧠 MeetingMind AI")
        st.caption("Chat with your meeting")
        if st.button("＋ New Transcription", use_container_width=True):
            st.session_state.page = "home"
            st.session_state.result = None
            st.session_state.chat_history = []
            st.rerun()
        st.markdown("---")
        st.caption("RAG: ChromaDB")
        st.caption("LLM: Mistral")
        st.caption("Embeddings: MiniLM")

    topbar("Dashboard")
    left, right = st.columns([2.15, 1], gap="large")

    with left:
        st.markdown(
            f'<span class="pill">New analysis</span>'
            f'<div class="dash-title">{r["title"]}</div>',
            unsafe_allow_html=True
        )
        c1, c2 = st.columns([1.7,1], gap="medium")
        with c1:
            st.markdown('<div class="section-title">📋 Executive Summary</div>',
                        unsafe_allow_html=True)
            st.write(r["summary"])
        with c2:
            st.markdown('<div class="section-title">⚖ Key Decisions</div>',
                        unsafe_allow_html=True)
            st.write(r["key_decisions"])

        st.markdown('<div class="section-title">✅ Action Items</div>',
                    unsafe_allow_html=True)
        st.write(r["action_items"])

        st.markdown('<div class="section-title">❓ Open Questions</div>',
                    unsafe_allow_html=True)
        st.write(r["open_questions"])

        with st.expander("📝 Full Transcript"):
            st.text(r["transcript"])

    with right:
        st.markdown("### 💬 Ask MeetingMind")

        # Plain-text chat only: no custom HTML strings are used for messages.
        if not st.session_state.chat_history:
            with st.chat_message("assistant"):
                st.write("Hi! Ask me anything about this meeting.")

        for msg in st.session_state.chat_history:
            with st.chat_message(msg["role"]):
                st.write(msg["content"])

        with st.form("meeting_question_form", clear_on_submit=True):
            question = st.text_input(
                "Ask about this meeting",
                placeholder="Ask about this meeting...",
                label_visibility="collapsed",
                key="meeting_question"
            )
            send = st.form_submit_button(
                "Send →",
                type="primary",
                use_container_width=True
            )

        clear = st.button("Clear", use_container_width=True)

        if clear:
            st.session_state.chat_history = []
            st.rerun()

        if send and question.strip():
            try:
                with st.spinner("Thinking..."):
                    answer = ask_question(r["rag_chain"], question.strip())

                st.session_state.chat_history.append(
                    {"role":"user", "content":question.strip()}
                )
                st.session_state.chat_history.append(
                    {"role":"assistant", "content":str(answer)}
                )
                st.rerun()
            except Exception as e:
                st.error(f"Question failed: {e}")

if st.session_state.page == "home":
    render_home()
elif st.session_state.page == "processing":
    render_processing()
elif st.session_state.page == "dashboard":
    render_dashboard()
else:
    st.session_state.page = "home"
    st.rerun()
