from langchain_groq import ChatGroq
from typing_extensions import TypedDict,List,Dict,Any
from langgraph.graph import StateGraph
from langchain.messages import SystemMessage,HumanMessage
import os 
from dotenv import load_dotenv
load_dotenv()
from pydantic import BaseModel, Field
from nodes.tasknode import task_node
from llmmodel import model
from blueprint import GraphState
from nodes.reponode import repo_node
from nodes.codegenerationnode import code_generation
from nodes.filewritenode import file_writer_node
from nodes.testgennode import testcode_generation
from nodes.testevaluationnode import test_evaluation


builder=StateGraph(GraphState)

builder.add_node("task_node",task_node)
builder.add_node("repo_node",repo_node)
builder.add_node("code_generation",code_generation)
builder.add_node("file_writer", file_writer_node)
builder.add_node("testcode_generation",testcode_generation)
builder.add_node("test_evaluation",test_evaluation)

builder.set_entry_point("task_node")

builder.add_edge("task_node","repo_node")
builder.add_edge("repo_node","code_generation")
builder.add_edge("code_generation", "testcode_generation") 
builder.add_edge("testcode_generation","test_evaluation")
builder.add_edge("test_evaluation","file_writer")
builder.set_finish_point("file_writer")

app=builder.compile()



print("type the specification for the project")


while True:
    user_input = input("user: ")
    
    if user_input.strip().lower() in ['exit', 'quit']:
        print("byy")
        break

    state={"specification":user_input}

    result = app.invoke(state)
    

    
    
