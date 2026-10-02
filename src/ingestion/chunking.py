from langchain_text_splitters import RecursiveCharacterTextSplitter
from config.settings import settings


def chunk_documents(chunks):
    splitter = RecursiveCharacterTextSplitter(
    chunk_size=settings.chunk_size,
    chunk_overlap=settings.overlap_size
    )
    chunks = splitter.split_documents(chunks)

    return chunks