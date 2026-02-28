from src.states.blogstate import BlogState
from langchain_core.messages import SystemMessage, HumanMessage
from src.states.blogstate import Blog



class BlogNode:
    def __init__(self, llm):
        self.llm = llm

    def title_creation(self, state: BlogState):
        print(f"--- GENERATING TITLE FOR TOPIC: {state['topic']} ---") # Logger
        prompt = "Generate a creative SEO blog title for the topic: {topic}"
        message = prompt.format(topic=state["topic"])
        response = self.llm.invoke(message)
        print(f"--- TITLE CREATED: {response.content} ---") # Logger
        return {"blog": Blog(title=response.content, content="")}

    def content_generation(self, state: BlogState):
        print(f"--- GENERATING CONTENT FOR: {state['blog'].title} ---") # Logger
        prompt = "Write a detailed blog post for: {title}"
        message = prompt.format(title=state['blog'].title)
        response = self.llm.invoke(message)
        print("--- CONTENT GENERATION COMPLETE ---") # Logger
        return {"blog": Blog(title=state['blog'].title, content=response.content)}