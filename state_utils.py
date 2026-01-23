"""
State Management utilities for LangGraph
"""

from typing import TypedDict, Any, Dict


class StateManager:
    """Manages state for LangGraph applications."""
    
    def __init__(self):
        self.states: Dict[str, Any] = {}
    
    def create_initial_state(self, state_type: type, **kwargs) -> Any:
        """Create initial state for an agent."""
        return kwargs
    
    def update_state(self, current_state: Any, updates: Dict[str, Any]) -> Any:
        """Update state with new values."""
        if isinstance(current_state, dict):
            return {**current_state, **updates}
        return updates
    
    def get_state_value(self, state: Any, key: str, default: Any = None) -> Any:
        """Get a value from state."""
        if isinstance(state, dict):
            return state.get(key, default)
        return default
    
    def validate_state(self, state: Any, required_keys: list) -> bool:
        """Validate that state has required keys."""
        if not isinstance(state, dict):
            return False
        return all(key in state for key in required_keys)


class StateValidator:
    """Validates state for LangGraph nodes."""
    
    @staticmethod
    def validate_node_output(output: Dict, required_fields: list) -> bool:
        """Validate node output has required fields."""
        return all(field in output for field in required_fields)
    
    @staticmethod
    def merge_states(*states: Dict) -> Dict:
        """Merge multiple states into one."""
        result = {}
        for state in states:
            if isinstance(state, dict):
                result.update(state)
        return result
