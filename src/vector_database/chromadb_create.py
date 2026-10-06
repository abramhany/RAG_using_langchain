from langchain_chroma import Chroma
from pathlib import Path
from config.settings import settings
from embedding.embedding_model import embedding_model

parent_path = Path(__file__).resolve().parent.parent
database_path = parent_path / 'data' / 'vectordb.chroma'


def create_chromadb(documents):

    emb = embedding_model()
    vector_store = Chroma(settings.vector_db_name,embedding_function=emb,create_collection_if_not_exists=True,persist_directory=str(database_path))
    vector_store.from_documents(documents=documents)

    




