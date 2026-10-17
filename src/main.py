from pathlib import Path

import streamlit as st
from ingestion.rag import rag_with_sources


st.set_page_config(
    page_title="Knowledge desk",
    page_icon="K",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.session_state.setdefault("messages", [])
st.session_state.setdefault("sources", [])

with st.sidebar:
    st.caption("Evidence")
    st.subheader("Retrieved sources")
    if st.session_state.sources:
        st.caption("Sources used for the latest answer")
        for index, source in enumerate(st.session_state.sources, start=1):
            st.caption(f"Source {index}")
            st.write(source["name"])
            if source["page"] is not None:
                st.caption(f"Page {source['page']}")
            with st.expander("View excerpt"):
                st.write(source["content"] or "No text excerpt available.")
            if source["location"]:
                st.caption(source["location"])
    else:
        st.caption("Sources will appear here after you ask a question.")

st.caption("Retrieval augmented assistant")
st.title("Knowledge desk")
st.caption("Ask a question about your knowledge base. Answers are grounded in the retrieved material.")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Ask your knowledge base")
slider_val = st.slider("Select a value for the number of docments to retrieve", min_value=0, max_value=20, value=5)
option = st.selectbox(
    "Choose a search method:",
    ['similarity','mmr','similarity_score_threshold'],
    index=0  # Pre-selects "Clothing"
)
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Searching your knowledge base..."):
            try:
                answer, documents = rag_with_sources(question,top_k=slider_val)
                st.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})
                st.session_state.sources = []
                for document in documents:
                    metadata = document.metadata
                    source_path = str(metadata.get("source", "Unknown source"))
                    page = metadata.get("page")
                    st.session_state.sources.append(
                        {
                            "name": Path(source_path).name,
                            "location": source_path if source_path != "Unknown source" else "",
                            "page": page + 1 if isinstance(page, int) else None,
                            "content": document.page_content.strip(),
                        }
                    )
            except Exception as error:
                error_message = f"I couldn't complete that request: {error}"
                st.error(error_message)
                st.session_state.messages.append(
                    {"role": "assistant", "content": error_message}
                )
                st.session_state.sources = []

    st.rerun()