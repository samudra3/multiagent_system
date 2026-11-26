from state import GraphState
from llm import llm
from pydantic import BaseModel

class Research_model(BaseModel):
      claims: list[str]

llm_with_structure= llm.with_structured_output(Research_model)

async def researcher_node(state:GraphState):
      question=state["question"]
      prompt=f"""
       you are a research agent,
       your task is to investigate the question and
       identify the relevant finding and collect the evidence

       question: {question}
"""
      response= await llm_with_structure.ainvoke(prompt)
      research_evidence=[
            {"claim":claim}
            for claim in response.claims
      ]
      return {
            "research_evidence":research_evidence
      }

