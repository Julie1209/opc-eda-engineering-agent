from pathlib import Path

from typing import List



from langchain_core.documents import Document

from langchain_community.document_loaders import TextLoader, PyPDFLoader





def load_single_document(file_path: Path) -> List[Document]:

    suffix = file_path.suffix.lower()



    if suffix in [".txt", ".md", ".log", ".py"]:

        loader = TextLoader(str(file_path), encoding="utf-8")

        return loader.load()



    if suffix == ".pdf":

        loader = PyPDFLoader(str(file_path))

        return loader.load()



    return []





def load_documents_from_directory(document_dir: Path) -> List[Document]:

    documents: List[Document] = []



    for file_path in document_dir.rglob("*"):

        if file_path.is_file():

            loaded_docs = load_single_document(file_path)



            for doc in loaded_docs:

                doc.metadata["source"] = str(file_path)

                doc.metadata["file_name"] = file_path.name

                doc.metadata["file_type"] = file_path.suffix.lower()



            documents.extend(loaded_docs)



    return documents
