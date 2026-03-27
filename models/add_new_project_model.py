from pydantic import BaseModel,Field
from typing import List
from datetime import datetime,timezone

# ===================
#STRUCTURE OF PROJECT DATA WHICH WILL BE SAVED IN DB
class NewProjectModel(BaseModel):
    title:str
    description:str
    techstack:List[str]
    githubUrl:str
    liveLink:str
    created_at:datetime = Field(default_factory=lambda:datetime.now(timezone.utc))


