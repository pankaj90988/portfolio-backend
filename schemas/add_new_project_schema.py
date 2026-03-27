from pydantic import BaseModel, Field
from typing import List

# SCHEMA TO VALIDATE INPUT TEXT DATA OF ADD NEW PROJECT
class NewProjectSchema(BaseModel):
    title:str = Field(..., description="Required for Project")
    description:str = Field(..., description="Required for Project")
    techstack:List[str] = Field(..., description="Required for Project")
    githubUrl:str = Field(..., description="Required for Project")
    liveLink:str = Field(..., description="Required for Project")