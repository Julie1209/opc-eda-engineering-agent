from src.opc_agent.graph.router import route_task

from src.opc_agent.tools.knowledge_rag import answer_engineering_question

from src.opc_agent.tools.log_analyzer import analyze_log

from src.opc_agent.tools.code_optimizer import optimize_code

from src.opc_agent.tools.data_analyzer import analyze_process_data

from src.opc_agent.config import PROCESS_DATA_DIR





def router_node(state):

    user_input = state["user_input"]

    input_type = route_task(user_input)



    return {

        "user_input": user_input,

        "input_type": input_type,

        "result": None

    }





def rag_node(state):

    report = answer_engineering_question(state["user_input"])



    return {

        **state,

        "result": report.model_dump()

    }





def log_node(state):

    report = analyze_log(state["user_input"])



    return {

        **state,

        "result": report.model_dump()

    }





def data_node(state):

    csv_path = PROCESS_DATA_DIR / "wafer_process_data.csv"

    report = analyze_process_data(str(csv_path))



    return {

        **state,

        "result": report.model_dump()

    }





def code_node(state):

    report = optimize_code(state["user_input"])



    return {

        **state,

        "result": report.model_dump()

    }
