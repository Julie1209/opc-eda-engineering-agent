from fastapi import FastAPI, UploadFile, File

from pydantic import BaseModel

from pathlib import Path



from src.opc_agent.graph.builder import build_graph

from src.opc_agent.tools.log_analyzer import analyze_log

from src.opc_agent.tools.code_optimizer import optimize_code

from src.opc_agent.tools.data_analyzer import analyze_process_data

from src.opc_agent.config import UPLOAD_DIR



app = FastAPI(

    title="AI-Powered OPC / EDA Engineering Assistant",

    version="1.0.0"

)



agent_graph = build_graph()





class ChatRequest(BaseModel):

    message: str





@app.get("/")

def root():

    return {

        "message": "AI-Powered OPC / EDA Engineering Assistant API"

    }





@app.post("/chat")

def chat(request: ChatRequest):

    result = agent_graph.invoke({

        "user_input": request.message,

        "input_type": None,

        "result": None

    })



    return result





@app.post("/analyze-log")

async def analyze_log_file(file: UploadFile = File(...)):

    content = await file.read()

    text = content.decode("utf-8", errors="ignore")



    report = analyze_log(text)



    return report.model_dump()





@app.post("/optimize-code")

async def optimize_code_file(file: UploadFile = File(...)):

    content = await file.read()

    text = content.decode("utf-8", errors="ignore")



    report = optimize_code(text)



    return report.model_dump()





@app.post("/analyze-data")

async def analyze_data_file(file: UploadFile = File(...)):

    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)



    file_path = UPLOAD_DIR / file.filename



    content = await file.read()

    file_path.write_bytes(content)



    report = analyze_process_data(str(file_path))



    return report.model_dump()
