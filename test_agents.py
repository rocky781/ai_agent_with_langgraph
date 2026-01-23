"""
Testing utilities for LangGraph agents
"""

from typing import Any, Dict


def test_basic_agent():
    """Test basic agent creation."""
    try:
        from agents.basic_agent import create_basic_agent
        agent = create_basic_agent()
        print("Basic agent test: PASSED")
        return True
    except Exception as e:
        print(f"Basic agent test: FAILED - {e}")
        return False


def test_hello_world_graph():
    """Test hello world graph."""
    try:
        from graphs.hello_world import create_hello_world_graph
        graph = create_hello_world_graph()
        result = graph.compile()
        print("Hello world graph test: PASSED")
        return True
    except Exception as e:
        print(f"Hello world graph test: FAILED - {e}")
        return False


def test_sequential_agent():
    """Test sequential agent."""
    try:
        from agents.sequential_agent import create_sequential_agent
        agent = create_sequential_agent()
        print("Sequential agent test: PASSED")
        return True
    except Exception as e:
        print(f"Sequential agent test: FAILED - {e}")
        return False


def test_conditional_agent():
    """Test conditional agent."""
    try:
        from agents.conditional_agent import create_conditional_agent
        agent = create_conditional_agent()
        print("Conditional agent test: PASSED")
        return True
    except Exception as e:
        print(f"Conditional agent test: FAILED - {e}")
        return False


def run_all_tests():
    """Run all tests."""
    print("Running LangGraph Tests")
    print("=" * 40)
    
    tests = [
        test_basic_agent,
        test_hello_world_graph,
        test_sequential_agent,
        test_conditional_agent
    ]
    
    passed = 0
    for test in tests:
        if test():
            passed += 1
    
    print("=" * 40)
    print(f"Results: {passed}/{len(tests)} tests passed")


if __name__ == "__main__":
    run_all_tests()
