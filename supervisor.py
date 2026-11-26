from state import GraphState
from pydantic import BaseModel
from typing import Literal
from llm import llm
import json

class Supervisor_model(BaseModel):
      next_agent: Literal["researcher","analyst","FINISH"]

llm_with_structure= llm.with_structured_output(Supervisor_model)

async def supervisor_node(state:GraphState):
      evidence= json.dumps(state["research_evidence"],indent=2)
      prompt = f"""
you are an supervisor agent that task is to decide which agent should
run next based upon the current state given to you.
state:
research_evidence: {evidence}
analysis: {state["analyst"]}

decision making points:
1. If research_evidence is empty or insufficient, select researcher.
2. If sufficient evidence exists but analysis is empty, select analyst.
3. If analysis exists but needs improvement, select analyst.
4. If analysis is satisfactory and supported by the evidence, select FINISH.
"""
      #
      response= await llm_with_structure.ainvoke(prompt)


      return {
            "next_agent":response.next_agent
      }

