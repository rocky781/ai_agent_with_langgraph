"""
Final example: Complete LangGraph workflow

This combines all concepts learned in the course.
"""

from typing import TypedDict
from langgraph.graph import StateGraph, START, END


class CompleteState(TypedDict):
    """Complete state for full workflow."""
    input_data: str
    processed: str
    validated: str
    result: str


def start_workflow(state: CompleteState) -> CompleteState:
    """Start the workflow."""
    print("Starting complete workflow...")
    return {"processed": "Workflow started"}


def process_data(state: CompleteState) -> CompleteState:
    """Process input data."""
    print("Processing data...")
    return {"validated": "Data processed"}


def validate_result(state: CompleteState) -> CompleteState:
    """Validate the result."""
    print("Validating result...")
    return {"result": "Complete"}


def create_complete_workflow():
    """Create a complete workflow combining all concepts."""
    graph = StateGraph(CompleteState)
    
    graph.add_node("start", start_workflow)
    graph.add_node("process", process_data)
    graph.add_node("validate", validate_result)
    
    graph.add_edge(START, "start")
    graph.add_edge("start", "process")
    graph.add_edge("process", "validate")
    graph.add_edge("validate", END)
    
    return graph.compile()


if __name__ == "__main__":
    workflow = create_complete_workflow()
    result = workflow.invoke({
        "input_data": "Test",
        "processed": "",
        "validated": "",
        "result": ""
    })
    print(f"Workflow result: {result.get('result')}")
