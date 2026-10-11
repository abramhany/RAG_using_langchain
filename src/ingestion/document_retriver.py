from langchain_community.document_loaders import DirectoryLoader,TextLoader,PyPDFLoader
from pathlib import Path

parent_path = Path(__file__).resolve().parent.parent
data_path = parent_path / 'data'/'unchunked'
target_path = parent_path / 'data'/'chunked'

def load_docs():

    documents = []

    target_path.mkdir(parents=True,exist_ok=True)
    pdf_loader = DirectoryLoader(str(data_path),glob='**/*.pdf',
                                 loader_cls=PyPDFLoader,
                                 show_progress = True)

    txt_loader = DirectoryLoader(str(data_path),glob='**/*.txt',
                                 loader_cls=TextLoader,
                                 loader_kwargs = {'encoding':'utf-8'},
                                 show_progress = True)

    
    md_loader = DirectoryLoader(str(data_path),glob='**/*.md',
                                     loader_cls=TextLoader,
                                     show_progress = True)

    documents.extend(pdf_loader.lazy_load())
    documents.extend(txt_loader.lazy_load())
    documents.extend(md_loader.lazy_load())

    """for f in data_path.iterdir():
        if f.is_file():
            dest_file = target_path / f.relative_to(data_path)
            dest_file.parent.mkdir(parents=True, exist_ok=True)
            f.replace(dest_file)
"""

    return documents
        