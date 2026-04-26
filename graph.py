from langgraph.graph import StateGraph, END
from state import LegalReviewState
from nodes import extract_clauses, retrieve_precedents, analyze_risks, generate_report

def build_graph():
   
    workflow = StateGraph(LegalReviewState)

   
    workflow.add_node("extract", extract_clauses)
    workflow.add_node("retrieve", retrieve_precedents)
    workflow.add_node("analyze", analyze_risks)
    workflow.add_node("report", generate_report)

    
    workflow.set_entry_point("extract")
    workflow.add_edge("extract", "retrieve")
    workflow.add_edge("retrieve", "analyze")
    workflow.add_edge("analyze", "report")
    workflow.add_edge("report", END)

    
    return workflow.compile()