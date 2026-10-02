from langchain_community.document_loaders import DirectoryLoader,TextLoader,PyPDFLoader
from pathlib import Path

parent_path = Path(__file__).resolve().parent.parent
data_path = str(parent_path / 'data')

def load_docs():

    documents = []

    pdf_loader = DirectoryLoader(data_path,glob='**/*.pdf',
                                 loader_cls=PyPDFLoader,
                                 show_progress = True)

    txt_loader = DirectoryLoader(data_path,glob='**/*.txt',
                                 loader_cls=TextLoader,
                                 loader_kwargs = {'encoding':'utf-8'},
                                 show_progress = True)

    
    md_loader = DirectoryLoader(data_path,glob='**/*.md',
                                     loader_cls=TextLoader,
                                     show_progress = True)

    documents.extend(pdf_loader.load())
    documents.extend(txt_loader.load())
    documents.extend(md_loader.load())

    return documents
        