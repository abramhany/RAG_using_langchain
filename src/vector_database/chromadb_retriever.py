from models import get_embedding_model
from langchain_chroma import Chroma
from .chromadb_create import database_path
from config.settings import settings
emb = get_embedding_model()

def get_vector_store():



    return Chroma(
        persist_directory = str(database_path),
        collection_name = settings.vector_db_name,
        embedding_function = emb
    )


def get_retriever() : 

    vs = get_vector_store()

    return vs.as_retriever(
        search_kwargs={
            'k' : settings.top_k
        }
    )