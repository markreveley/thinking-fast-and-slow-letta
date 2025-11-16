"""
SpecialistAgent - Domain-specific task executor

This agent executes plans with domain-specific knowledge.
For MVP, implements a basic placeholder with simple task execution.
"""

import json
from typing import Dict, Any, List
from datetime import datetime


class SpecialistAgent:
    """Domain worker that executes specific tasks"""

    def __init__(self, schema_path: str):
        """Initialize specialist with state schema"""
        with open(schema_path, 'r') as f:
            self.state = json.load(f)

        # Initialize with basic domain knowledge
        if not self.state['domain_knowledge']:
            self._initialize_domain_knowledge()

    def _initialize_domain_knowledge(self):
        """Initialize basic domain knowledge"""
        self.state['domain_knowledge'] = [
            {
                "domain": "web_scraping",
                "tools": ["requests", "beautifulsoup", "selenium"],
                "best_practices": [
                    "Check robots.txt",
                    "Rate limiting",
                    "User-agent headers"
                ]
            },
            {
                "domain": "data_analysis",
                "tools": ["pandas", "numpy", "matplotlib"],
                "best_practices": [
                    "Validate input data",
                    "Handle missing values",
                    "Normalize before comparison"
                ]
            },
            {
                "domain": "text_processing",
                "tools": ["re", "nltk", "spacy"],
                "best_practices": [
                    "Lowercase normalization",
                    "Remove special characters",
                    "Tokenization"
                ]
            }
        ]

    def execute_plan(self, plan: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute a plan and return results

        Args:
            plan: Plan object from PlannerAgent with 'steps' field

        Returns:
            {
                "result": Any,
                "quality_estimate": float (0-1),
                "execution_log": List[str],
                "success": bool
            }
        """
        execution_log = []
        results = []

        try:
            # Execute each step in the plan
            for i, step in enumerate(plan.get('steps', [])):
                step_result = self._execute_step(step, i)
                execution_log.append(f"Step {i+1}: {step} -> {step_result['status']}")
                results.append(step_result)

            # Evaluate overall success
            success = all(r['status'] == 'success' for r in results)
            quality_estimate = self._estimate_quality(results, plan)

            return {
                "result": {
                    "steps_completed": len(results),
                    "steps_succeeded": sum(1 for r in results if r['status'] == 'success'),
                    "output": self._synthesize_output(results)
                },
                "quality_estimate": quality_estimate,
                "execution_log": execution_log,
                "success": success,
                "timestamp": datetime.now().isoformat()
            }

        except Exception as e:
            return {
                "result": None,
                "quality_estimate": 0.0,
                "execution_log": execution_log + [f"Error: {str(e)}"],
                "success": False,
                "error": str(e)
            }

    def _execute_step(self, step: str, step_index: int) -> Dict[str, Any]:
        """
        Execute a single step (simplified placeholder)

        In production, this would:
        - Parse the step
        - Call appropriate tools
        - Use domain knowledge
        - Return real results
        """
        step_lower = step.lower()

        # Simple pattern matching for demonstration
        if any(word in step_lower for word in ["identify", "define", "understand"]):
            return {
                "status": "success",
                "output": f"Identified requirements for: {step}",
                "confidence": 0.85
            }
        elif any(word in step_lower for word in ["validate", "verify", "check"]):
            return {
                "status": "success",
                "output": f"Validated: {step}",
                "confidence": 0.90
            }
        elif any(word in step_lower for word in ["extract", "fetch", "gather"]):
            return {
                "status": "success",
                "output": f"Gathered data for: {step}",
                "confidence": 0.80
            }
        elif any(word in step_lower for word in ["process", "analyze", "execute"]):
            return {
                "status": "success",
                "output": f"Processed: {step}",
                "confidence": 0.85
            }
        else:
            return {
                "status": "success",
                "output": f"Completed: {step}",
                "confidence": 0.75
            }

    def _estimate_quality(self, results: List[Dict[str, Any]], plan: Dict[str, Any]) -> float:
        """
        Estimate quality of execution (0-1)

        Based on:
        - Success rate
        - Average confidence
        - Plan complexity
        """
        if not results:
            return 0.0

        success_rate = sum(1 for r in results if r['status'] == 'success') / len(results)
        avg_confidence = sum(r.get('confidence', 0.5) for r in results) / len(results)

        # Weight: 60% success, 40% confidence
        quality = (success_rate * 0.6) + (avg_confidence * 0.4)

        return round(quality, 2)

    def _synthesize_output(self, results: List[Dict[str, Any]]) -> str:
        """Synthesize final output from step results"""
        outputs = [r.get('output', '') for r in results if r.get('output')]
        return " -> ".join(outputs)

    def add_domain_knowledge(self, domain: str, tools: List[str], best_practices: List[str]):
        """Add new domain knowledge to memory"""
        self.state['domain_knowledge'].append({
            "domain": domain,
            "tools": tools,
            "best_practices": best_practices,
            "added_at": datetime.now().isoformat()
        })

    def get_domain_knowledge(self, domain: str) -> Dict[str, Any]:
        """Retrieve domain-specific knowledge"""
        for knowledge in self.state['domain_knowledge']:
            if knowledge['domain'] == domain:
                return knowledge
        return {}

    def save_state(self, schema_path: str):
        """Persist state to disk"""
        with open(schema_path, 'w') as f:
            json.dump(self.state, f, indent=2)
