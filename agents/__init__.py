"""
Multi-Agent Cognitive System (Letta-inspired)

System 1 (Fast) + System 2 (Slow) architecture with evolutionary learning
"""

from agents.router_agent import RouterAgent
from agents.planner_agent import PlannerAgent
from agents.specialist_agent import SpecialistAgent
from agents.wrangler_agent import WranglerAgent

__all__ = [
    'RouterAgent',
    'PlannerAgent',
    'SpecialistAgent',
    'WranglerAgent'
]
