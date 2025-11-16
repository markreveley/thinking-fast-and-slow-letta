"""
WranglerAgent - Supervisor and Evolution Engine

This agent:
- Orchestrates the entire multi-agent pipeline
- Evaluates output quality
- Manages memory persistence
- Runs the evolutionary mutation loop
"""

import json
import random
from typing import Dict, Any, Optional
from datetime import datetime

from agents.router_agent import RouterAgent
from agents.planner_agent import PlannerAgent
from agents.specialist_agent import SpecialistAgent


class WranglerAgent:
    """Supervisor: orchestration + evaluation + evolution"""

    def __init__(self, schema_path: str, quality_threshold: float = 0.7):
        """Initialize wrangler with state schema"""
        with open(schema_path, 'r') as f:
            self.state = json.load(f)

        self.quality_threshold = quality_threshold
        self.router = None
        self.planner = None
        self.specialist = None

    def set_agents(self, router: RouterAgent, planner: PlannerAgent, specialist: SpecialistAgent):
        """Set references to other agents"""
        self.router = router
        self.planner = planner
        self.specialist = specialist

    def orchestrate(self, user_input: str) -> Dict[str, Any]:
        """
        Main orchestration flow

        Pipeline:
        1. RouterAgent decides: answer or escalate
        2. If escalate -> PlannerAgent generates plan
        3. SpecialistAgent executes plan
        4. WranglerAgent evaluates quality
        5. Store successful plans or run mutation

        Returns:
            {
                "final_response": str,
                "quality": float,
                "path_taken": str,
                "evolved": bool
            }
        """
        session_id = f"session_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

        try:
            # Step 1: Router decision
            router_result = self.router.process(user_input)

            if router_result['action'] == 'answer':
                # Fast path - direct answer
                response = {
                    "final_response": router_result['response'],
                    "quality": router_result['confidence'],
                    "path_taken": "router_direct",
                    "evolved": False,
                    "session_id": session_id
                }

                self._log_performance(session_id, "router_direct", router_result['confidence'], True)
                return response

            # Step 2: Slow path - escalate to planner
            plan = self.planner.generate_plan(user_input, context={"router_confidence": router_result['confidence']})

            # Step 3: Execute plan with specialist
            execution_result = self.specialist.execute_plan(plan)

            # Step 4: Evaluate quality
            quality = execution_result['quality_estimate']
            success = execution_result['success']

            # Step 5: Memory management and evolution
            evolved = False

            if success and quality >= self.quality_threshold:
                # Store successful plan
                self.planner.store_plan(plan, success=True, quality_score=quality)
                self._log_performance(session_id, "planner_specialist", quality, True)

            else:
                # Poor quality - trigger evolution
                self._evolve_system(quality, plan, execution_result)
                evolved = True
                self._log_performance(session_id, "planner_specialist", quality, False)

            # Build final response
            response = {
                "final_response": execution_result['result']['output'],
                "quality": quality,
                "path_taken": "planner_specialist",
                "evolved": evolved,
                "execution_log": execution_result.get('execution_log', []),
                "session_id": session_id
            }

            return response

        except Exception as e:
            # Error handling
            self._log_performance(session_id, "error", 0.0, False, error=str(e))
            return {
                "final_response": f"Error in processing: {str(e)}",
                "quality": 0.0,
                "path_taken": "error",
                "evolved": False,
                "session_id": session_id
            }

    def _evolve_system(self, quality: float, plan: Dict[str, Any], execution_result: Dict[str, Any]):
        """
        Evolutionary mutation loop

        Rules:
        - Only mutate ONE parameter per iteration
        - Avoid mutating twice in a row (track last mutation)
        - Choose mutation based on failure analysis
        """
        # Determine what to mutate based on quality score
        mutation_type = self._select_mutation(quality)

        mutation_record = {
            "timestamp": datetime.now().isoformat(),
            "quality_trigger": quality,
            "mutation_type": mutation_type,
            "plan_id": plan.get('plan_id', 'unknown')
        }

        # Execute mutation
        if mutation_type == "router_threshold":
            # Adjust router threshold
            old_threshold = self.router.state['routing_threshold']
            # If quality is low, increase threshold (be more conservative)
            adjustment = -0.05 if quality < 0.5 else -0.02
            new_threshold = max(0.5, min(0.95, old_threshold + adjustment))
            self.router.update_threshold(new_threshold)

            mutation_record['details'] = {
                "old_threshold": old_threshold,
                "new_threshold": new_threshold
            }

        elif mutation_type == "planner_strategy":
            # Mutate planner strategies
            self.planner.mutate_strategy("reprioritize")
            mutation_record['details'] = {"action": "reprioritized strategies"}

        elif mutation_type == "add_semantic_memory":
            # Add pattern to router's semantic memory based on plan
            # This helps router recognize similar patterns in future
            pattern = self._extract_pattern(plan['input'])
            self.router.add_memory(pattern, "escalate", 0.7)
            mutation_record['details'] = {"pattern": pattern}

        # Log mutation
        self.state['mutation_history'].append(mutation_record)

        # Keep only last 100 mutations
        if len(self.state['mutation_history']) > 100:
            self.state['mutation_history'] = self.state['mutation_history'][-100:]

    def _select_mutation(self, quality: float) -> str:
        """
        Select which mutation to apply

        Based on quality level and recent mutation history
        """
        # Avoid repeating the same mutation
        recent_mutations = [m['mutation_type'] for m in self.state['mutation_history'][-3:]]

        mutations = ["router_threshold", "planner_strategy", "add_semantic_memory"]

        # Filter out recently used mutations
        available = [m for m in mutations if m not in recent_mutations]

        if not available:
            available = mutations  # Reset if all were used

        # Select based on quality
        if quality < 0.4:
            # Very poor - adjust router threshold
            return "router_threshold" if "router_threshold" in available else random.choice(available)
        elif quality < 0.6:
            # Poor - adjust planner
            return "planner_strategy" if "planner_strategy" in available else random.choice(available)
        else:
            # Moderate - add learning
            return "add_semantic_memory" if "add_semantic_memory" in available else random.choice(available)

    def _extract_pattern(self, text: str) -> str:
        """Extract a regex pattern from text (simplified)"""
        # Simple word extraction for pattern
        words = text.lower().split()[:3]  # First 3 words
        return r"\b(" + "|".join(words) + r")\b"

    def _log_performance(self, session_id: str, path: str, quality: float, success: bool, error: str = None):
        """Log performance metrics"""
        log_entry = {
            "session_id": session_id,
            "timestamp": datetime.now().isoformat(),
            "path_taken": path,
            "quality": quality,
            "success": success
        }

        if error:
            log_entry['error'] = error

        self.state['performance_log'].append(log_entry)

        # Keep only last 200 entries
        if len(self.state['performance_log']) > 200:
            self.state['performance_log'] = self.state['performance_log'][-200:]

    def get_performance_stats(self) -> Dict[str, Any]:
        """Get performance statistics"""
        if not self.state['performance_log']:
            return {
                "total_sessions": 0,
                "success_rate": 0.0,
                "avg_quality": 0.0
            }

        total = len(self.state['performance_log'])
        successes = sum(1 for log in self.state['performance_log'] if log['success'])
        avg_quality = sum(log['quality'] for log in self.state['performance_log']) / total

        return {
            "total_sessions": total,
            "success_rate": round(successes / total, 2),
            "avg_quality": round(avg_quality, 2),
            "mutations_applied": len(self.state['mutation_history'])
        }

    def save_all_states(self, router_path: str, planner_path: str, specialist_path: str, wrangler_path: str):
        """Save all agent states to disk"""
        self.router.save_state(router_path)
        self.planner.save_state(planner_path)
        self.specialist.save_state(specialist_path)
        self.save_state(wrangler_path)

    def save_state(self, schema_path: str):
        """Persist wrangler state to disk"""
        with open(schema_path, 'w') as f:
            json.dump(self.state, f, indent=2)
