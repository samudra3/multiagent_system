from pydantic import BaseModel
from llm import llm
from state import GraphState
class Analysis_model(BaseModel):
      analysis: str
llm_with_structure= llm.with_structured_output(Analysis_model)
async def analyst_node(state:GraphState):
      evidence=''
      for index,claim in enumerate(state["research_evidence"],start=1):
            evidence += f'{index} {claim["claims"]} \n'
      prompt=f"""
you are an analyst agent you job is to create the analysis based upon
the given evidence or claims, don't add anything from yourself that is
not in the evidence you are free to format it provide accurate headings,
and formulate it into a proper structured analysis report.

claims:
{evidence}
"""
      response= await llm_with_structure.ainvoke(prompt)
      return {
            "analyst":response.analysis
      }





