from typing import List



from langchain_core.documents import Document

from langchain_openai import OpenAIEmbeddings

from langchain_community.vectorstores import Chroma



from src.opc_agent.config import VECTOR_DB_DIR





def get_retriever(k: int = 4):

    embeddings = OpenAIEmbeddings()



    vector_db = Chroma(

        persist_directory=str(VECTOR_DB_DIR),

        embedding_function=embeddings

    )



    return vector_db.as_retriever(search_kwargs={"k": k})





def retrieve_documents(query: str, k: int = 4) -> List[Document]:

    retriever = get_retriever(k=k)

    return retriever.invoke(query)
