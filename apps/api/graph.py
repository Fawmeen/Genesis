"""Optional LangGraph exercise. No credentials, network calls or external model."""
from typing import TypedDict
from packages.learning_engine.binary import trace
class State(TypedDict,total=False):
    topic:str
    values:list[int]
    target:int
    response:dict

def lesson(s):
    events=trace(s["values"],s["target"])
    return {"response":{"kind":"widget","component":"binary_search","step":events[0].public()}}

def fallback(s):
    return {"response":{"kind":"unsupported","message":"Select binary search for local practice."}}

def build_graph():
    from langgraph.graph import StateGraph,START,END
    g=StateGraph(State)
    g.add_node("widget",lesson)
    g.add_node("fallback",fallback)
    g.add_conditional_edges(START,lambda s:"widget" if s["topic"]=="binary_search" else "fallback")
    for node in ("widget","fallback"):g.add_edge(node,END)
    return g.compile()

if __name__=="__main__":
    print(build_graph().invoke({"topic":"binary_search","values":[2,5,8,12,16,23,38],"target":23})["response"])
