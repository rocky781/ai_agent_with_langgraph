"""
Configuration settings for LangGraph agents
"""

import os
from typing import Optional


class AgentConfig:
    """Configuration for LangGraph agents."""
    
    def __init__(
        self,
        model_name: str = "gpt-4o",
        temperature: float = 0.7,
        max_tokens: Optional[int] = None,
        api_key: Optional[str] = None
    ):
        self.model_name = model_name
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
    
    def to_dict(self):
        """Convert config to dictionary."""
        return {
            "model_name": self.model_name,
            "temperature": self.temperature,
            "max_tokens": self.max_tokens,
            "api_key": "***" if self.api_key else None
        }


class GraphConfig:
    """Configuration for LangGraph graphs."""
    
    def __init__(
        self,
        debug: bool = False,
        checkpointer: Optional[object] = None,
        store: Optional[object] = None
    ):
        self.debug = debug
        self.checkpointer = checkpointer
        self.store = store


DEFAULT_CONFIG = AgentConfig()
GRAPH_CONFIG = GraphConfig()
