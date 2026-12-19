
import streamlit as st
from app.agent import generate_research_answer

st.set_page_config(
    page_title="AI Research Agent",
    layout="wide"
)

st.title("AI Research Agent")
st.caption("Research smarter. Search the web. Get cited answers.")

question = st.text_area(
    "Your research question",
    placeholder="What would you like to research?",
    height=100
)

if st.button("Research", type="primary"):

    if not question.strip():
        st.warning("Please enter a research question.")

    else:
        try:
            with st.spinner("Searching and analyzing sources..."):
                result = generate_research_answer(question)

            metrics = result["metrics"]

            st.success("Research completed successfully!")

            # Research Answer
            st.subheader("Research Answer")
            st.markdown(result["answer"])

            # Citation Validation
            st.divider()
            st.subheader("Citation Validation")

            citation_check = result["citation_check"]

            if citation_check["valid"]:
                st.success(
                    "All citation numbers refer to available sources."
                )
            else:
                st.warning(
                    f"Invalid citation numbers found: "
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
            st.divider()
            st.subheader("Performance")

            col1, col2, col3, col4 = st.columns(4)

            col1.metric(
                "Total time",
                f"{metrics['total_time']} sec"
            )

            col2.metric(
                "Search time",
                f"{metrics['search_time']} sec"
            )

            col3.metric(
                "AI generation",
                f"{metrics['generation_time']} sec"
            )

            col4.metric(
                "Sources",
                metrics["source_count"]
            )

            # Sources
            st.divider()
            st.subheader("Sources")

            for index, source in enumerate(result["sources"], start=1):

                with st.expander(f"[{index}] {source['title']}"):
                    st.write(source["content"])

                    st.markdown(
                        f"[Open original source]({source['url']})"
                    )

        except Exception as error:
            st.error(f"Research failed: {error}")
