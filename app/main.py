
import os
import sys
from pathlib import Path
from datetime import datetime

import streamlit as st

# --------------------------------------------------
# PATH AND SECRETS
# --------------------------------------------------

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR))

try:
    for key in ("LLM_API_KEY", "SEARCH_API_KEY"):
        if key in st.secrets:
            os.environ[key] = st.secrets[key]
except FileNotFoundError:
    pass

from app.agent import generate_research_answer


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI Research Agent",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "research_history" not in st.session_state:
    st.session_state.research_history = []

if "latest_result" not in st.session_state:
    st.session_state.latest_result = None

if "question_input" not in st.session_state:
    st.session_state.question_input = ""


def reuse_question(question):
    st.session_state.question_input = question


def clear_history():
    st.session_state.research_history = []


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

.stApp {
    background: #0b1020;
    color: #e8ecf7;
    font-family: 'DM Sans', sans-serif;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

[data-testid="stSidebar"] {
    background: #10172a;
    border-right: 1px solid #202b43;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    font-family: 'Space Grotesk', sans-serif;
    color: #f1f5ff;
}

.hero {
    padding: 30px;
    border-radius: 20px;
    background: linear-gradient(
        120deg,
        #171f3b,
        #25204b,
        #172b4b
    );
    border: 1px solid #343b68;
    margin-bottom: 28px;
}

.hero-label {
    color: #a5a9ff;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.hero h1 {
    font-family: 'Space Grotesk', sans-serif;
    color: #ffffff;
    font-size: 34px;
    margin: 12px 0 8px 0;
}

.hero p {
    color: #c2c9df;
    font-size: 15px;
    margin-bottom: 0;
}

.section-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 21px;
    font-weight: 600;
    color: #f1f5ff;
    margin: 20px 0 12px 0;
}

.info-card {
    background: #141d32;
    border: 1px solid #27334d;
    padding: 18px;
    border-radius: 14px;
    margin-bottom: 12px;
}

.info-card p {
    color: #aebbd3;
    margin-bottom: 0;
    font-size: 13px;
}

div[data-testid="stMetric"] {
    background: #141d32;
    border: 1px solid #27334d;
    padding: 16px;
    border-radius: 14px;
}

div[data-testid="stMetricLabel"] {
    color: #aebbd3;
}

div[data-testid="stMetricValue"] {
    color: #ffffff;
}

.stTextArea textarea {
    background: #111a2e !important;
    color: #ffffff !important;
    border: 1px solid #34415f !important;
    border-radius: 12px !important;
}

.stTextArea textarea:focus {
    border-color: #8b82ff !important;
    box-shadow: 0 0 0 1px #8b82ff !important;
}

.stButton button {
    border-radius: 10px;
    font-weight: 600;
    min-height: 42px;
}

.stButton button[kind="primary"] {
    background: linear-gradient(90deg, #7167f5, #9875ff);
    border: none;
    color: white;
}

.stButton button[kind="secondary"] {
    background: #1a2540;
    color: #dce4ff;
    border: 1px solid #34415f;
}

div[data-testid="stExpander"] {
    background: #141d32;
    border: 1px solid #27334d;
    border-radius: 12px;
}

hr {
    border-color: #293650;
}

small, .muted {
    color: #aebbd3;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown(
        "<h2> Research Agent</h2>",
        unsafe_allow_html=True
    )

    st.caption("Your AI-powered research workspace")

    st.divider()

    st.markdown("### Research History")

    history = st.session_state.research_history

    if history:

        for index, item in enumerate(history):

            with st.container():

                st.caption(item["time"])

                st.button(
                    item["question"],
                    key=f"history_{index}",
                    use_container_width=True,
                    on_click=reuse_question,
                    args=(item["question"],)
                )

        st.divider()

        st.button(
            "Clear History",
            use_container_width=True,
            on_click=clear_history
        )

    else:
        st.info("Your previous research questions will appear here.")

    st.divider()

    st.caption("Powered by Gemini AI + Tavily Search")


# --------------------------------------------------
# HERO SECTION
# --------------------------------------------------

st.markdown("""
<div class="hero">
    <div class="hero-label">AI Research Workspace</div>
    <h1>Research smarter.</h1>
    <p>
        Ask questions, explore reliable sources and generate
        AI-powered research with citations.
    </p>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# RESEARCH INPUT
# --------------------------------------------------

st.markdown(
    '<div class="section-title">What would you like to research?</div>',
    unsafe_allow_html=True
)

question = st.text_area(
    "Research question",
    key="question_input",
    placeholder="Example: What is Agentic AI and how does it work?",
    height=120,
    label_visibility="collapsed"
)

col1, col2 = st.columns([1, 5])

with col1:
    research_clicked = st.button(
        "Research →",
        type="primary",
        use_container_width=True
    )

with col2:
    st.caption("The agent searches the web and generates a cited answer.")


# --------------------------------------------------
# EXAMPLE QUESTIONS
# --------------------------------------------------

st.markdown("**Try an example:**")

examples = [
    "What is Agentic AI?",
    "How does Retrieval-Augmented Generation work?",
    "Explain the applications of AI in healthcare."
]

example_columns = st.columns(3)

for index, example in enumerate(examples):

    with example_columns[index]:

        st.button(
            example,
            key=f"example_{index}",
            use_container_width=True,
            on_click=reuse_question,
            args=(example,)
        )


# --------------------------------------------------
# RUN RESEARCH
# --------------------------------------------------

if research_clicked:

    current_question = question.strip()

    if not current_question:
        st.warning("Please enter a research question.")

    else:

        try:
            with st.spinner("Searching the web and analyzing sources..."):

                result = generate_research_answer(current_question)

            st.session_state.latest_result = result

            # Add question to history without duplicates
            history = st.session_state.research_history

            history = [
                item for item in history
                if item["question"].lower() != current_question.lower()
            ]

            history.insert(
                0,
                {
                    "question": current_question,
                    "time": datetime.now().strftime("%d %b %Y, %I:%M %p")
                }
            )

            st.session_state.research_history = history[:10]

            st.success("Research completed successfully!")

        except Exception as error:
            st.error(f"Research failed: {error}")


# --------------------------------------------------
# DISPLAY RESEARCH RESULTS
# --------------------------------------------------

result = st.session_state.latest_result

if result:

    st.divider()

    st.markdown(
        '<div class="section-title">Research Results</div>',
        unsafe_allow_html=True
    )

    st.caption(f"Question: {result['question']}")

    # Answer
    st.markdown("### Research Answer")

    with st.container(border=True):
        st.markdown(result["answer"])

    # Citation validation
    st.markdown("### Citation Validation")

    citation_check = result["citation_check"]

    if citation_check["valid"]:
        st.success(
            "All citation numbers refer to available sources."
        )
    else:
        st.warning(
            f"Invalid citation numbers: "
            f"{citation_check['invalid_citations']}"
        )

    st.write(
        "Citations used:",
        ", ".join(
            f"[{number}]"
            for number in citation_check["used_citations"]
        ) or "None"
    )

    # Performance
    st.markdown("### Performance")

    metrics = result["metrics"]

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Time",
        f"{metrics['total_time']} sec"
    )

    col2.metric(
        "Search Time",
        f"{metrics['search_time']} sec"
    )

    col3.metric(
        "AI Generation",
        f"{metrics['generation_time']} sec"
    )

    col4.metric(
        "Sources Found",
        metrics["source_count"]
    )

    # Sources
    st.markdown("### Research Sources")

    for index, source in enumerate(result["sources"], start=1):

        with st.expander(
            f"[{index}] {source['title']}"
        ):

            st.write(source["content"])

            st.markdown(
                f"[Open Original Source]({source['url']})"
            )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.markdown(
    """
    <p style="text-align:center; color:#8290ad; font-size:12px;">
        AI Research Agent · Built with Python, Streamlit,
        Gemini and Tavily By Rabeesa
    </p>
    """,
    unsafe_allow_html=True
)
