from langgraph.graph import StateGraph,END,START
from state import GraphState
from researcher import researcher_node
from analyst import analyst_node
from supervisor import supervisor_node

def router_function(state:GraphState):
      return state["next_agent"]

builder= StateGraph(GraphState)
builder.add_node("researcher",researcher_node)
builder.add_node("analyst",analyst_node)
builder.add_node("supervisor",supervisor_node)
builder.add_conditional_edges("supervisor",router_function,{
      "researcher":"researcher",
      "analyst":"analyst",
      "FINISH":END
})
builder.add_edge(START,"supervisor")
builder.add_edge("researcher","supervisor")
builder.add_edge("analyst","supervisor")
graph= builder.compile()