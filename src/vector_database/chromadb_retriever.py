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


def get_retriever(top_k=None,search_type_param=None) : 

    search_types = ['similarity','mmr','similarity_score_threshold']
    
    vs = get_vector_store()
    top_k = top_k if top_k is not None else settings.top_k

    if search_type_param not in search_types:
        search_type_param = search_types[0]

    return vs.as_retriever(
        search_type=search_type_param,
        search_kwargs={
            'k' : top_k
        }
    )