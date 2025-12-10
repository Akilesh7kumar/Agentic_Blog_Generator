from langgraph.graph import StateGraph,START,END
from langchain_core.messages import SystemMessage,HumanMessage
from src.states.blogstate import BlogState
from src.states.blogstate import Blog
class BlogNode:
    """
    A  class to represent the blog node
    """
    def __init__(self,llm):
        self.llm = llm
       

    def title_creation(self,state:BlogState):
        """
        create title for teh blog
        """
        if 'topic' in state and state['topic']:
            prompt = """
                     You are an expert blog content writer. Usr Markdown formatting.
                     Generate a blog title for the topic - {topic}.The title should be creative and SEO friendly
                     """
            system_message = prompt.format(topic = state['topic'])
            response = self.llm.invoke(system_message)
            return {'blog' : {'title':response.content}}
    
    def content_generation(self,state:BlogState):
        if 'topic' in state and state['topic']:
            prompt = """
                     You are an expert blog content writer. Usr Markdown formatting.
                     Generate a detailed blog content for the topic - {topic}.The title should be creative and SEO friendly
                     """
            system_message = prompt.format(topic = state['topic'])
            response = self.llm.invoke(system_message)
            return {'blog' : {'title':state['blog']['title'],'content':response.content}}
    
    def translation(self,state:BlogState):
        """
        Translate the content to the specified language
        """
        translation_prompt = """
          Translate the following into {current_language}
          - Maintain the original tone, style and formatting
          - Adapt cultural references and idioms appropriate for {current_language}

        ORIGINAL CONTENT:
        {blog_content}
        """
        print('*****language******',state['current_language'])
        
        blog_content = state['blog']['content']
        messages = [
            HumanMessage(translation_prompt.format(current_language = state['current_language'],blog_content = blog_content))
        ]
        translation_content = self.llm.with_structured_output(Blog).invoke(messages)
        return {'blog' : {'content':translation_content}}
    
    def route(self, state: BlogState):
        return {"current_language": state['current_language'] }

    def route_decision(self, state: BlogState):
        """
        Route the content to the respective translation function.
        """
        if state["current_language"] == "hindi":
            return "hindi"
        elif state["current_language"] == "french": 
            return "french"
        else:
            return state['current_language']
