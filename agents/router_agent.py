"""
RouterAgent (System 1) - Fast-path decision maker

This agent quickly decides whether input requires:
- Reflexive answer (high confidence)
- Escalation to PlannerAgent (low confidence/complex)
"""

import json
import re
from typing import Dict, Any, Optional


class RouterAgent:
    """System 1: Fast heuristic-based routing"""

    def __init__(self, schema_path: str):
        """Initialize router with state schema"""
        with open(schema_path, 'r') as f:
            self.state = json.load(f)

        # Initialize with some basic routing heuristics
        if not self.state['semantic_memory']:
            self._initialize_heuristics()

    def _initialize_heuristics(self):
        """Initialize basic routing heuristics"""
        self.state['semantic_memory'] = [
            {
                "pattern": r"\b(hello|hi|hey)\b",
                "response": "Hello! How can I help you?",
                "confidence": 0.95
            },
            {
                "pattern": r"\b(what is|define)\b.*\b(simple|basic)\b",
                "response": "simple_definition",
                "confidence": 0.85
            },
            {
                "pattern": r"\b(how to|explain)\b",
                "response": "escalate",
                "confidence": 0.6
            }
        ]

    def process(self, user_input: str) -> Dict[str, Any]:
        """
        Process input and decide routing

        Returns:
            {
                "action": "answer" | "escalate",
                "response": str (if action=answer),
                "confidence": float
            }
        """
        user_input_lower = user_input.lower()

        # Check against semantic memory patterns
        best_match = None
        highest_confidence = 0.0

        for memory in self.state['semantic_memory']:
            if re.search(memory['pattern'], user_input_lower, re.IGNORECASE):
                if memory['confidence'] > highest_confidence:
                    highest_confidence = memory['confidence']
                    best_match = memory

        # Decision logic
        threshold = self.state['routing_threshold']

        if best_match and highest_confidence >= threshold:
            # High confidence - answer directly
            if best_match['response'] == 'escalate':
                return {
                    "action": "escalate",
                    "confidence": highest_confidence,
                    "reason": "Pattern matched but requires deep thinking"
                }
            else:
                return {
                    "action": "answer",
                    "response": best_match['response'],
                    "confidence": highest_confidence
                }
        else:
            # Low confidence - escalate to planner
            return {
                "action": "escalate",
                "confidence": highest_confidence if best_match else 0.0,
                "reason": "Low confidence or no pattern match"
            }

    def update_threshold(self, new_threshold: float):
        """Update routing threshold (for evolution)"""
        self.state['routing_threshold'] = max(0.0, min(1.0, new_threshold))

    def add_memory(self, pattern: str, response: str, confidence: float):
        """Add new pattern to semantic memory"""
        self.state['semantic_memory'].append({
            "pattern": pattern,
            "response": response,
            "confidence": confidence
        })

    def save_state(self, schema_path: str):
        """Persist state to disk"""
        with open(schema_path, 'w') as f:
            json.dump(self.state, f, indent=2)
