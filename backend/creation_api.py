from fastapi import FastAPI
from pydantic import BaseModel
from agents import SQLiteSession
from fastapi.middleware.cors import CORSMiddleware
import uuid

# Import your workflow
from creation_workflow import run_workflow, WorkflowInput




app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
         "http://127.0.0.1:5501",
        "http://localhost:5501"
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)




DB_PATH = "pikoo_sessions.db"




class ChatRequest(BaseModel):
    message: str
    session_id: str | None = None


class ChatResponse(BaseModel):
    response: str
    session_id: str




@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):

    
    session_id = request.session_id or str(uuid.uuid4())

   
    session = SQLiteSession(
        session_id=session_id,
        db_path=DB_PATH
    )


    
    workflow_input = WorkflowInput(
        input_as_text=request.message
    )

    
    result = await run_workflow(
        workflow_input=workflow_input,
        session=session
    )
    

    return ChatResponse(
        response=result["output_text"],
        session_id=session_id
    )
