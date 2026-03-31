from langchain_groq import ChatGroq
from typing_extensions import TypedDict,List,Dict,Any
from pydantic import BaseModel, Field
import os 
from dotenv import load_dotenv
load_dotenv()


model=ChatGroq(model="llama-3.3-70b-versatile",api_key=os.getenv("GROQ_API_KEY"))


class RepoStructure(BaseModel):
    paths: List[str] = Field(description="A list of files for project")

modell = model.with_structured_output(RepoStructure)
