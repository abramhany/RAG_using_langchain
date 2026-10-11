from langchain_text_splitters import RecursiveCharacterTextSplitter
from config.settings import settings


def chunk_documents(docs):
    if not docs.page_content or not docs.page_content.strip():
        return None
    if not isinstance(docs, list):
        docs = [docs]
    splitter = RecursiveCharacterTextSplitter(
    chunk_size=settings.chunk_size,
    chunk_overlap=settings.overlap_size
    )
    chunks = splitter.split_documents(docs)

    return chunks