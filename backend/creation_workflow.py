import os
from agents import Agent, ModelSettings, TResponseInputItem, Runner, RunConfig, trace
from openai.types.shared.reasoning import Reasoning
from pydantic import BaseModel

pikoo_creation = Agent(
  name="Pikoo_Creation",
  instructions=""" add your agent instructions or system prompt here .
""",
  model="gpt-5.2",
  model_settings=ModelSettings(
    store=False,
    reasoning=Reasoning(
      effort="none",
      summary="auto"
    )
  )
)



class WorkflowInput(BaseModel):
  input_as_text: str


# Main code entrypoint
async def run_workflow(workflow_input: WorkflowInput , session):
  with trace("Pikoo_Sausi"): 
    print ("I am Saurabh Si ngh")
    pikoo_creation_result_temp = await Runner.run(
      pikoo_creation,
      input= workflow_input.input_as_text,
      session = session,
      run_config=RunConfig(trace_metadata={
        "__trace_source__": "agent-builder",
        "workflow_id": "wf_6974c2b55a8481908cdcf9ab11289b9c00f7dc941fe222ac"
      })
    )

    print(pikoo_creation_result_temp.final_output)

    
    return {
      "output_text": pikoo_creation_result_temp.final_output
    }
os.environ["OPENAI_API_KEY"] = "sk-...."