from langchain_openai import ChatOpenAI



from src.opc_agent.config import OPENAI_MODEL

from src.opc_agent.schemas.report import EngineeringReport





def classify_log_type(log_text: str) -> str:

    text = log_text.lower()



    if "drc" in text or "design rule" in text:

        return "DRC"

    if "lvs" in text or "ncc" in text or "mismatch" in text:

        return "LVS/NCC"

    if "spice" in text or ".tran" in text or "singular matrix" in text or "model" in text:

        return "SPICE"

    if "cuda" in text or "gpu" in text or "out of memory" in text:

        return "CUDA/GPU"

    if "permission denied" in text or "no such file" in text or "command not found" in text:

        return "Linux"

    if "traceback" in text or "exception" in text:

        return "Python"



    return "Unknown"





def extract_key_evidence(log_text: str) -> list[str]:

    evidence = []

    keywords = [

        "mismatch",

        "floating",

        "missing",

        "permission denied",

        "no such file",

        "out of memory",

        "model not found",

        "traceback",

        "singular matrix",

        "failed",

        "aborted"

    ]



    for line in log_text.splitlines():

        lower_line = line.lower()

        if any(keyword in lower_line for keyword in keywords):

            evidence.append(line.strip())



    return evidence[:10]





def analyze_log(log_text: str) -> EngineeringReport:

    log_type = classify_log_type(log_text)

    evidence = extract_key_evidence(log_text)



    prompt = f"""

You are an EDA / OPC debugging assistant.



Analyze the following engineering log.



Predicted log type:

{log_type}



Key evidence:

{evidence}



Full log:

{log_text}



Generate a structured debugging report:

1. Error Type

2. Key Evidence

3. Possible Root Causes

4. Suggested Fixes

5. Verification Steps

6. Confidence Level

"""



    llm = ChatOpenAI(model=OPENAI_MODEL, temperature=0)

    response = llm.invoke(prompt)



    return EngineeringReport(

        task_type="log_diagnosis",

        summary=f"Detected log type: {log_type}",

        evidence=evidence if evidence else [f"Predicted log type: {log_type}"],

        analysis=response.content,

        recommendations=[

            "Check the key evidence lines first.",

            "Apply suggested fixes and re-run the corresponding EDA or simulation flow.",

            "Compare the new log with the original failure log."

        ],

        confidence="medium",

        limitations="The diagnosis is based on log text patterns and LLM reasoning; final verification requires rerunning the tool."

    )
