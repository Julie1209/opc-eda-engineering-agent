from langchain_openai import ChatOpenAI



from src.opc_agent.config import OPENAI_MODEL

from src.opc_agent.schemas.report import EngineeringReport





def detect_code_evidence(code_text: str) -> list[str]:

    evidence = []



    if "for " in code_text and "range" in code_text:

        evidence.append("Detected Python for-loop with range().")



    if code_text.count("for ") >= 2:

        evidence.append("Detected possible nested loops.")



    if "open(" in code_text or "read_csv" in code_text:

        evidence.append("Detected file I/O operation.")



    if "numpy" not in code_text.lower() and "np." not in code_text:

        evidence.append("No obvious NumPy vectorization detected.")



    if "cuda" in code_text.lower() or "cupy" in code_text.lower():

        evidence.append("GPU-related code detected.")



    return evidence





def optimize_code(code_text: str) -> EngineeringReport:

    evidence = detect_code_evidence(code_text)



    prompt = f"""

You are a code runtime optimization assistant for OPC / EDA engineering workflows.



Analyze the following code and identify possible runtime bottlenecks.



Focus on:

- time complexity

- nested loops

- repeated I/O

- vectorization

- multiprocessing

- GPU acceleration using CuPy or CUDA when suitable



Code:

{code_text}



Generate:

1. Bottleneck Summary

2. Complexity Analysis

3. Why It Is Slow

4. Suggested Optimization

5. Optimized Code Example

6. GPU Acceleration Possibility

7. Profiling / Verification Method

"""



    llm = ChatOpenAI(model=OPENAI_MODEL, temperature=0)

    response = llm.invoke(prompt)



    return EngineeringReport(

        task_type="code_optimization",

        summary="Analyzed code for runtime bottlenecks and optimization opportunities.",

        evidence=evidence,

        analysis=response.content,

        recommendations=[

            "Profile the original implementation before optimization.",

            "Apply vectorization for array-like computation.",

            "Consider multiprocessing or GPU acceleration only after identifying the bottleneck."

        ],

        confidence="medium",

        limitations="The analysis is static; actual speedup must be verified by runtime profiling."

    )
