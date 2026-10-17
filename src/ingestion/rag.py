from models import get_llm
from prompt.prompt import rag_prompt
from vector_database import get_retriever
from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser



llm = get_llm()
prompt = rag_prompt()
rag_chain = prompt | llm | StrOutputParser()

def rag_with_sources(query: str,search_type=None,top_k=None) -> tuple[str, list[Document]]:
    retriever = get_retriever(top_k=top_k,search_type_param=search_type)
    documents = retriever.invoke(query)
    context = "\n\n".join(document.page_content for document in documents)
    answer = rag_chain.invoke({"context": context, "question": query})
    return answer, documents


def rag(query: str) -> str:
    answer, _ = rag_with_sources(query,search_type=None,top_k=None)
    return answer
