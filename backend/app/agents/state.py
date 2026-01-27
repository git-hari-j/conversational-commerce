from typing import TypedDict, Annotated, List, Optional, Any
from langchain_core.messages import AnyMessage
import operator

class AgentState(TypedDict):
    messages: Annotated[List[AnyMessage], operator.add]
    cart_id: Optional[str]
    user_info: Optional[dict]
    next_agent: Optional[str]
