from langchain_chroma import Chroma
from pathlib import Path
from config.settings import settings
from models import get_embedding_model

parent_path = Path(__file__).resolve().parent.parent
database_path = parent_path / 'database'
emb = get_embedding_model()
   
db = Chroma(
    collection_name=settings.vector_db_name,
    embedding_function=emb,
    persist_directory=str(database_path),
)
def chromadb(documents):
    if not documents:
        return None
    db.add_documents(documents)

    




