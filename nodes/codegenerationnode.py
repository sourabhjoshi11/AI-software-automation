from langgraph.graph import StateGraph
from langchain.messages import SystemMessage,HumanMessage
from blueprint import GraphState
from llmmodel import model




CODE_PROMPT = """
You are a senior software engineer.
Design clean, simple, production-ready code for the given file.
Return ONLY the code.
Do not include explanations or unnecessary text.
"""

def code_generation(state: GraphState) -> GraphState:
    build_repo = {}
    
    file_paths = state["repo_structure"]["paths"] 

      
    
    for file in file_paths:
        messages = [
            SystemMessage(content=CODE_PROMPT),
            HumanMessage(
                content=f"""
            Project specification:
            {str(state['specification'])}

            Repository structure:
            {str(state['repo_structure'])}

            Generate code for file:
            {file}
            """
            )
        ]

        response = model.invoke(messages)
        build_repo[file] = response.content

    state["build_repo"] = build_repo
    return state


