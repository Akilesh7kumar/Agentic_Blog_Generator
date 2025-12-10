from typing import TypedDict
from pydantic import BaseModel,Field
#om langgraph.graph.message 

class Blog(BaseModel):
      title : str= Field(description='Title of the blod post/')
      content : str=Field(description='Main content of the blog post')

class BlogState(TypedDict):
      topic : str
      blog : Blog
      current_language :str