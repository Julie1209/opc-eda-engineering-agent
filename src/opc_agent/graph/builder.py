from langgraph.graph import StateGraph, END



from src.opc_agent.graph.state import AgentState

from src.opc_agent.graph.nodes import (

    router_node,

    rag_node,

    log_node,

    data_node,

    code_node

)





def decide_next_node(state):

    input_type = state["input_type"]



    if input_type == "log":

        return "log"



    if input_type == "data":

        return "data"



    if input_type == "code":

        return "code"



    return "rag"





def build_graph():

    graph = StateGraph(AgentState)



    graph.add_node("router", router_node)

    graph.add_node("rag", rag_node)

    graph.add_node("log", log_node)

    graph.add_node("data", data_node)

    graph.add_node("code", code_node)



    graph.set_entry_point("router")



    graph.add_conditional_edges(

        "router",

        decide_next_node,

        {

            "rag": "rag",

            "log": "log",

            "data": "data",

            "code": "code"

        }

    )



    graph.add_edge("rag", END)

    graph.add_edge("log", END)

    graph.add_edge("data", END)

    graph.add_edge("code", END)



    return graph.compile()
