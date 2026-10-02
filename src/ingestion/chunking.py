from langchain_text_splitters import RecursiveCharacterTextSplitter
from ..config import settings


def chunk_documents(chunks):
    splitter = RecursiveCharacterTextSplitter(
    chunk_size=settings.chunk_size,
    chunk_overlap=settings.chunk_overlap
    )
    chunks = splitter.split_documents(chunks)

    return chunks