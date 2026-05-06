from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_openai import OpenAIEmbeddings

from langchain_community.vectorstores import Chroma



from src.opc_agent.config import DOCUMENT_DIR, VECTOR_DB_DIR

from src.opc_agent.rag.loaders import load_documents_from_directory





def build_vector_db() -> None:

    documents = load_documents_from_directory(DOCUMENT_DIR)



    if not documents:

        raise RuntimeError(f"No documents found in {DOCUMENT_DIR}")



    splitter = RecursiveCharacterTextSplitter(

        chunk_size=800,

        chunk_overlap=150

    )



    chunks = splitter.split_documents(documents)



    embeddings = OpenAIEmbeddings()



    vector_db = Chroma.from_documents(

        documents=chunks,

        embedding=embeddings,

        persist_directory=str(VECTOR_DB_DIR)

    )



    print("Vector database created successfully.")

    print(f"Document directory: {DOCUMENT_DIR}")

    print(f"Vector DB directory: {VECTOR_DB_DIR}")

    print(f"Loaded documents: {len(documents)}")

    print(f"Created chunks: {len(chunks)}")





if __name__ == "__main__":

    build_vector_db()
