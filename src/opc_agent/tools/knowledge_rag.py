from langchain_openai import ChatOpenAI



from src.opc_agent.config import OPENAI_MODEL

from src.opc_agent.rag.retriever import retrieve_documents

from src.opc_agent.schemas.report import EngineeringReport





def answer_engineering_question(question: str) -> EngineeringReport:

    docs = retrieve_documents(question, k=4)



    context_blocks = []

    evidence = []



    for i, doc in enumerate(docs, start=1):

        source = doc.metadata.get("file_name", "unknown")

        context_blocks.append(f"[Source {i}: {source}]\n{doc.page_content}")

        evidence.append(f"Retrieved source: {source}")



    context = "\n\n".join(context_blocks)



    prompt = f"""

You are an OPC / EDA engineering assistant.



Answer the user question based on the retrieved context.

Use a professional engineering tone.

Do not fabricate information that is not supported by the context.



Retrieved context:

{context}



User question:

{question}



Please provide:

1. Direct answer

2. Engineering explanation

3. Relevance to OPC / EDA workflow

4. Limitations

"""



    llm = ChatOpenAI(model=OPENAI_MODEL, temperature=0)

    response = llm.invoke(prompt)



    return EngineeringReport(

        task_type="knowledge_rag",

        summary="Answered an OPC / EDA engineering knowledge question using retrieved documents.",

        evidence=evidence,

        analysis=response.content,

        recommendations=[

            "Use retrieved sources to support technical explanation.",

            "Add more proprietary or domain-specific OPC documents to improve answer quality."

        ],

        confidence="medium",

        limitations="The answer depends on the coverage and quality of the local knowledge base."

    )
