"""
Graph Visualization utilities for LangGraph
"""

def print_graph_structure(graph_name: str, nodes: list, edges: list) -> None:
    """Print a text representation of a graph structure."""
    print(f"\n{'=' * 40}")
    print(f"Graph: {graph_name}")
    print(f"{'=' * 40}")
    print("\nNodes:")
    for node in nodes:
        print(f"  - {node}")
    print("\nEdges:")
    for edge in edges:
        print(f"  {edge[0]} -> {edge[1]}")
    print()


def visualize_workflow(workflow_steps: list) -> None:
    """Visualize a workflow as a sequence diagram."""
    print("\nWorkflow Visualization:")
    print("-" * 40)
    for i, step in enumerate(workflow_steps, 1):
        print(f"Step {i}: {step}")
    print("-" * 40)


def describe_node(node_name: str, description: str, inputs: list, outputs: list) -> None:
    """Describe a node in the graph."""
    print(f"\nNode: {node_name}")
    print(f"Description: {description}")
    print(f"Inputs: {', '.join(inputs)}")
    print(f"Outputs: {', '.join(outputs)}")


if __name__ == "__main__":
    print_graph_structure(
        "Example Graph",
        ["node_a", "node_b", "node_c"],
        [("node_a", "node_b"), ("node_b", "node_c")]
    )
    
    visualize_workflow(["Analyze", "Process", "Validate", "Output"])
    
    describe_node(
        "process_data",
        "Processes input data and returns results",
        ["data", "config"],
        ["results", "status"]
    )
