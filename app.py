import uvicorn
from fastapi import FastAPI,Request
from src.graphs import graph_builder
from src.graphs.graph_builder import GraphBuilder
from src.states.blogstate import Blog, BlogState
from src.llms.openaillm import GroqLLM
import os
from dotenv import load_dotenv
load_dotenv()

app = FastAPI()

os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY") or ""

#API's

@app.post("/blogs")
async def create_blog(request:Request):
    data=await request.json()
    topic=data.get("topic","")
    state = {}

    ## get the llm object
    if topic:
        openaillm = GroqLLM()
        llm = openaillm.get_llm()
        
        builder = GraphBuilder(llm)
        graph = builder.setup_graph(usecase="topic")
        
        # 3. Check if graph exists before invoking
        if graph:

            inputs: BlogState = {
                "topic": topic,
                "blog": Blog(title="", content=""), # Initializing with None is correct
                "current_language": "English"
            }
            state = graph.invoke(inputs)

    return {"data": state}


if __name__=="__main__":
    uvicorn.run("app:app",host="0.0.0.0",port=8000,reload=True)

