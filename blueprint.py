from typing_extensions import TypedDict,List,Dict,Any
from langgraph.graph import StateGraph



class GraphState(TypedDict):   #blueprint of langgraph
    specification:str
    tasks:List[dict[str,Any]]
    repo_structure: dict[str, Any]  
    build_repo:dict[str,Any]
    build_test_repo:dict[str,Any]
    test_eval:dict[str,Any]
    response:str

