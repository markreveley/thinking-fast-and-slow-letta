"""
PlannerAgent (System 2) - Deliberate, multi-step reasoning

This agent handles:
- Complex queries requiring multi-step thinking
- Generating task plans
- Learning from successful strategies
"""

import json
from typing import Dict, Any, List
from datetime import datetime


class PlannerAgent:
    """System 2: Slow, deliberate multi-step planner"""

    def __init__(self, schema_path: str):
        """Initialize planner with state schema"""
        with open(schema_path, 'r') as f:
            self.state = json.load(f)

        # Initialize with basic strategies if empty
        if not self.state['strategies']:
            self._initialize_strategies()

    def _initialize_strategies(self):
        """Initialize basic planning strategies"""
        self.state['strategies'] = [
            {
                "name": "decompose_and_solve",
                "description": "Break complex problems into smaller steps",
                "priority": 1
            },
            {
                "name": "search_then_execute",
                "description": "Gather information before taking action",
                "priority": 2
            },
            {
                "name": "validate_then_commit",
                "description": "Verify results before finalizing",
                "priority": 3
            }
        ]

    def generate_plan(self, user_input: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Generate a multi-step plan for complex input

        Returns:
            {
                "plan_id": str,
                "steps": List[str],
                "strategy": str,
                "timestamp": str
            }
        """
        # Simple rule-based planning (in production, this would use LLM)
        steps = self._decompose_task(user_input)

        plan = {
            "plan_id": f"plan_{len(self.state['plans'])}_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            "input": user_input,
            "steps": steps,
            "strategy": self._select_strategy(user_input),
            "timestamp": datetime.now().isoformat(),
            "context": context or {}
        }

        return plan

    def _decompose_task(self, user_input: str) -> List[str]:
        """
        Decompose task into steps (simplified version)

        In production, this would use an LLM to generate steps
        """
        user_input_lower = user_input.lower()

        # Pattern-based decomposition
        if "scrape" in user_input_lower or "fetch" in user_input_lower:
            return [
                "Identify target URL or data source",
                "Validate source accessibility",
                "Extract relevant data",
                "Structure and validate output"
            ]
        elif "analyze" in user_input_lower or "compare" in user_input_lower:
            return [
                "Gather necessary data",
                "Process and normalize data",
                "Perform analysis",
                "Generate insights and summary"
            ]
        elif "build" in user_input_lower or "create" in user_input_lower:
            return [
                "Define requirements and constraints",
                "Design solution architecture",
                "Implement core functionality",
                "Test and validate"
            ]
        else:
            # Generic multi-step approach
            return [
                "Understand the request",
                "Gather required information",
                "Process and execute",
                "Validate and respond"
            ]

    def _select_strategy(self, user_input: str) -> str:
        """Select best strategy based on input"""
        # Simple heuristic - in production would be more sophisticated
        if len(user_input.split()) > 20:
            return "decompose_and_solve"
        elif any(word in user_input.lower() for word in ["search", "find", "lookup"]):
            return "search_then_execute"
        else:
            return "validate_then_commit"

    def store_plan(self, plan: Dict[str, Any], success: bool, quality_score: float):
        """
        Store a plan for future learning

        Args:
            plan: The plan that was executed
            success: Whether it succeeded
            quality_score: Quality rating (0-1)
        """
        plan_record = {
            **plan,
            "success": success,
            "quality_score": quality_score,
            "stored_at": datetime.now().isoformat()
        }

        self.state['plans'].append(plan_record)

        # Keep only last 50 plans to avoid bloat
        if len(self.state['plans']) > 50:
            self.state['plans'] = self.state['plans'][-50:]

    def get_similar_plans(self, user_input: str, limit: int = 3) -> List[Dict[str, Any]]:
        """
        Retrieve similar successful plans from memory

        This is a simple keyword-based similarity check
        In production, would use embeddings
        """
        input_words = set(user_input.lower().split())
        scored_plans = []

        for plan in self.state['plans']:
            if not plan.get('success', False):
                continue

            plan_words = set(plan['input'].lower().split())
            similarity = len(input_words & plan_words) / max(len(input_words), len(plan_words), 1)

            scored_plans.append((similarity, plan))

        # Sort by similarity and return top N
        scored_plans.sort(reverse=True, key=lambda x: x[0])
        return [plan for _, plan in scored_plans[:limit]]

    def mutate_strategy(self, mutation_type: str = "reprioritize"):
        """
        Mutate planning strategies (for evolution)

        Args:
            mutation_type: "reprioritize" | "add_step" | "modify_threshold"
        """
        if mutation_type == "reprioritize" and len(self.state['strategies']) > 1:
            # Swap priorities of two strategies
            import random
            idx1, idx2 = random.sample(range(len(self.state['strategies'])), 2)
            self.state['strategies'][idx1]['priority'], self.state['strategies'][idx2]['priority'] = \
                self.state['strategies'][idx2]['priority'], self.state['strategies'][idx1]['priority']

    def save_state(self, schema_path: str):
        """Persist state to disk"""
        with open(schema_path, 'w') as f:
            json.dump(self.state, f, indent=2)
