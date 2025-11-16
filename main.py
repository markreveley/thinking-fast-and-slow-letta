#!/usr/bin/env python3
"""
Main Orchestrator for Multi-Agent Cognitive System

This is the entry point that initializes all agents and provides
a simple interface for running the agentic pipeline.

Usage:
    python main.py "Your question or task here"
    python main.py --interactive  # Interactive mode
    python main.py --stats        # Show performance stats
"""

import sys
import os
import argparse
from pathlib import Path

from agents.router_agent import RouterAgent
from agents.planner_agent import PlannerAgent
from agents.specialist_agent import SpecialistAgent
from agents.wrangler_agent import WranglerAgent


class AgenticSystem:
    """Main system orchestrator"""

    def __init__(self, base_path: str = None):
        """Initialize the multi-agent system"""
        if base_path is None:
            base_path = Path(__file__).parent

        self.base_path = Path(base_path)
        self.schemas_path = self.base_path / "schemas"

        # Initialize all agents
        print("🧠 Initializing Multi-Agent Cognitive System...")

        self.router = RouterAgent(
            schema_path=str(self.schemas_path / "router.json")
        )
        print("  ✓ RouterAgent (System 1) initialized")

        self.planner = PlannerAgent(
            schema_path=str(self.schemas_path / "planner.json")
        )
        print("  ✓ PlannerAgent (System 2) initialized")

        self.specialist = SpecialistAgent(
            schema_path=str(self.schemas_path / "specialist.json")
        )
        print("  ✓ SpecialistAgent initialized")

        self.wrangler = WranglerAgent(
            schema_path=str(self.schemas_path / "wrangler.json"),
            quality_threshold=0.7
        )
        print("  ✓ WranglerAgent (Supervisor) initialized")

        # Link agents together
        self.wrangler.set_agents(self.router, self.planner, self.specialist)
        print("  ✓ Agents connected\n")

    def run(self, user_input: str, verbose: bool = True) -> dict:
        """
        Run the agentic pipeline on user input

        Args:
            user_input: User's question or task
            verbose: Print detailed execution log

        Returns:
            Response dictionary with results
        """
        if verbose:
            print(f"📥 Input: {user_input}\n")
            print("=" * 60)

        # Run orchestration
        response = self.wrangler.orchestrate(user_input)

        if verbose:
            self._print_response(response)

        # Save all agent states after each run
        self._save_states()

        return response

    def _print_response(self, response: dict):
        """Pretty print the response"""
        print(f"\n🎯 Path taken: {response['path_taken']}")
        print(f"📊 Quality: {response['quality']:.2f}")

        if response.get('evolved', False):
            print("🧬 System evolved (mutation applied)")

        if 'execution_log' in response and response['execution_log']:
            print("\n📝 Execution Log:")
            for log_entry in response['execution_log']:
                print(f"  • {log_entry}")

        print(f"\n💬 Response:\n{response['final_response']}")
        print("=" * 60)

    def _save_states(self):
        """Save all agent states"""
        self.wrangler.save_all_states(
            router_path=str(self.schemas_path / "router.json"),
            planner_path=str(self.schemas_path / "planner.json"),
            specialist_path=str(self.schemas_path / "specialist.json"),
            wrangler_path=str(self.schemas_path / "wrangler.json")
        )

    def get_stats(self) -> dict:
        """Get performance statistics"""
        return self.wrangler.get_performance_stats()

    def print_stats(self):
        """Print performance statistics"""
        stats = self.get_stats()

        print("\n📈 Performance Statistics")
        print("=" * 60)
        print(f"Total sessions: {stats['total_sessions']}")
        print(f"Success rate: {stats['success_rate']:.1%}")
        print(f"Average quality: {stats['avg_quality']:.2f}")
        print(f"Mutations applied: {stats['mutations_applied']}")
        print("=" * 60)

    def interactive_mode(self):
        """Run in interactive mode"""
        print("\n🤖 Interactive Mode - Multi-Agent Cognitive System")
        print("=" * 60)
        print("Commands:")
        print("  - Type your question/task")
        print("  - 'stats' to see performance statistics")
        print("  - 'quit' or 'exit' to quit")
        print("=" * 60)

        while True:
            try:
                user_input = input("\n💭 You: ").strip()

                if not user_input:
                    continue

                if user_input.lower() in ['quit', 'exit', 'q']:
                    print("\n👋 Goodbye!")
                    break

                if user_input.lower() == 'stats':
                    self.print_stats()
                    continue

                # Process input
                self.run(user_input, verbose=True)

            except KeyboardInterrupt:
                print("\n\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"\n❌ Error: {e}")


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="Multi-Agent Cognitive System (Letta-inspired)"
    )
    parser.add_argument(
        'input',
        nargs='*',
        help='User input (question or task)'
    )
    parser.add_argument(
        '-i', '--interactive',
        action='store_true',
        help='Run in interactive mode'
    )
    parser.add_argument(
        '-s', '--stats',
        action='store_true',
        help='Show performance statistics'
    )
    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        default=True,
        help='Verbose output (default: True)'
    )

    args = parser.parse_args()

    # Initialize system
    system = AgenticSystem()

    # Handle different modes
    if args.stats:
        system.print_stats()
    elif args.interactive:
        system.interactive_mode()
    elif args.input:
        # Single query mode
        user_input = ' '.join(args.input)
        system.run(user_input, verbose=args.verbose)
    else:
        # No input - show help and enter interactive mode
        parser.print_help()
        print("\n")
        system.interactive_mode()


if __name__ == "__main__":
    main()
