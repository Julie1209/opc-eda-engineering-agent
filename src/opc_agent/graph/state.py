from typing import Optional, TypedDict





class AgentState(TypedDict):

    user_input: str

    input_type: Optional[str]

    result: Optional[dict]
