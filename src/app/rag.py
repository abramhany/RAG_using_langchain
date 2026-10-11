from models import get_llm
from prompt.prompt import rag_prompt
from vector_database import get_retriever
from langchain_core.output_parsers import  StrOutputParser
from langchain_core.runnables import RunnablePassthrough
retriever = get_retriever()

llm = get_llm()
prompt = rag_prompt()
rag_chain = (
    {"context": retriever, "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)

def rag(query: str) -> str:
    return rag_chain.invoke(query)
