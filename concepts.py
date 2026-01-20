"""
LangGraph Concepts Summary

This module provides a summary of key LangGraph concepts learned in the course.
"""

CONCEPTS = {
    "State": "A shared data structure holding application context",
    "Node": "Individual functions that process data in the graph",
    "Edge": "Connections between nodes determining execution flow",
    "Start": "Virtual entry point marking where workflow begins",
    "End": "Virtual point marking where workflow completes",
    "TypedDict": "Type-safe dictionaries for state definition",
    "Conditional Edge": "Edges that decide next node based on state",
    "Tool": "Functions that nodes can use to perform specific tasks",
    "Tool Node": "Special node whose job is to run a tool"
}

AGENT_TYPES = {
    "Basic Agent": "Simple message processing agent",
    "Sequential Agent": "Multi-step sequential processing",
    "Conditional Agent": "Branching logic based on state",
    "RAG Agent": "Retrieval Augmented Generation",
    "Memory Agent": "Conversation history management",
    "ReAct Agent": "Reasoning and Acting pattern",
    "Drafter Agent": "Content generation with revisions",
    "Tool Agent": "Tool usage and execution",
    "Chat Agent": "Conversational AI"
}


def print_concepts():
    """Print all LangGraph concepts."""
    print("\n" + "=" * 50)
    print("LangGraph Concepts")
    print("=" * 50)
    for concept, description in CONCEPTS.items():
        print(f"\n{concept}:")
        print(f"  {description}")


def print_agent_types():
    """Print all agent types."""
    print("\n" + "=" * 50)
    print("Agent Types")
    print("=" * 50)
    for agent_type, description in AGENT_TYPES.items():
        print(f"\n{agent_type}:")
        print(f"  {description}")


if __name__ == "__main__":
    print_concepts()
    print_agent_types()
