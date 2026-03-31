from langgraph.graph import StateGraph
from langchain.messages import SystemMessage,HumanMessage
from blueprint import GraphState
from llmmodel import model

TEST_PROMPT="""
You are a senior software engineer.
Design clean, simple, production-ready testing code for the given file.
Return ONLY the code.
Do not include explanations or unnecessary text.
"""


def testcode_generation(state:GraphState)-> GraphState:
    build_test_repo={}
    file_paths= state["repo_structure"]["paths"]
    

    for file in file_paths:
        messages=[
            SystemMessage(content=TEST_PROMPT),
            HumanMessage(
                content=f"""
            Project specification:
            {str(state['specification'])}

            Repository structure:
            {str(state['repo_structure'])}

            Generated code for files:
            {str(state['build_repo'])}

            Generate test for file:
            {file}
            """
            )
            
        ]

        response = model.invoke(messages)
        build_test_repo[file]=response.content
    
    state["build_test_repo"]=build_test_repo
    return state