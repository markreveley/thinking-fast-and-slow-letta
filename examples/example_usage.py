#!/usr/bin/env python3
"""
Example usage of the Multi-Agent Cognitive System

This script demonstrates various usage patterns.
"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from main import AgenticSystem


def example_1_simple_query():
    """Example 1: Simple query (fast path)"""
    print("\n" + "=" * 70)
    print("EXAMPLE 1: Simple Query (Fast Path - RouterAgent)")
    print("=" * 70)

    system = AgenticSystem()

    queries = [
        "Hello",
        "Hi there",
        "Hey"
    ]

    for query in queries:
        print(f"\n→ Query: {query}")
        result = system.run(query, verbose=False)
        print(f"  Path: {result['path_taken']}")
        print(f"  Quality: {result['quality']:.2f}")
        print(f"  Response: {result['final_response']}")


def example_2_complex_query():
    """Example 2: Complex query (slow path)"""
    print("\n" + "=" * 70)
    print("EXAMPLE 2: Complex Query (Slow Path - PlannerAgent)")
    print("=" * 70)

    system = AgenticSystem()

    queries = [
        "How do I build a web scraper for product data?",
        "Explain how to analyze customer sentiment in reviews",
        "What steps are needed to create a data pipeline?"
    ]

    for query in queries:
        print(f"\n→ Query: {query}")
        result = system.run(query, verbose=False)
        print(f"  Path: {result['path_taken']}")
        print(f"  Quality: {result['quality']:.2f}")
        print(f"  Steps: {len(result.get('execution_log', []))}")


def example_3_evolution():
    """Example 3: Demonstrating evolution over multiple runs"""
    print("\n" + "=" * 70)
    print("EXAMPLE 3: Evolution Over Time")
    print("=" * 70)

    system = AgenticSystem()

    # Run multiple queries and watch the system evolve
    queries = [
        "Process this complex data transformation task",
        "Analyze this complicated scenario",
        "Build a comprehensive solution",
        "Design a multi-step workflow",
        "Create an integrated system"
    ]

    evolved_count = 0

    for i, query in enumerate(queries, 1):
        print(f"\n[Run {i}] Query: {query}")
        result = system.run(query, verbose=False)

        if result.get('evolved', False):
            evolved_count += 1
            print(f"  🧬 Evolution #{evolved_count} occurred!")

        print(f"  Quality: {result['quality']:.2f}")

    # Show final stats
    print("\n" + "-" * 70)
    stats = system.get_stats()
    print(f"Total runs: {stats['total_sessions']}")
    print(f"Success rate: {stats['success_rate']:.1%}")
    print(f"Average quality: {stats['avg_quality']:.2f}")
    print(f"Total mutations: {stats['mutations_applied']}")


def example_4_performance_comparison():
    """Example 4: Compare System 1 vs System 2 performance"""
    print("\n" + "=" * 70)
    print("EXAMPLE 4: System 1 vs System 2 Performance")
    print("=" * 70)

    system = AgenticSystem()

    test_cases = [
        ("Simple greeting", "hello", "Should use System 1 (Router)"),
        ("Complex task", "How to build a scalable microservices architecture?", "Should use System 2 (Planner)"),
        ("Another greeting", "hi", "Should use System 1 (Router)"),
        ("Multi-step problem", "Analyze user behavior and create recommendations", "Should use System 2 (Planner)")
    ]

    system1_count = 0
    system2_count = 0

    for name, query, expected in test_cases:
        print(f"\n→ {name}: '{query}'")
        print(f"  Expected: {expected}")

        result = system.run(query, verbose=False)

        if result['path_taken'] == 'router_direct':
            system1_count += 1
            print(f"  ✓ Used System 1 (Router) - Quality: {result['quality']:.2f}")
        else:
            system2_count += 1
            print(f"  ✓ Used System 2 (Planner) - Quality: {result['quality']:.2f}")

    print("\n" + "-" * 70)
    print(f"System 1 (Fast): {system1_count} queries")
    print(f"System 2 (Slow): {system2_count} queries")


def example_5_memory_persistence():
    """Example 5: Demonstrate memory persistence across sessions"""
    print("\n" + "=" * 70)
    print("EXAMPLE 5: Memory Persistence")
    print("=" * 70)

    # First session
    print("\n[Session 1] Running initial queries...")
    system1 = AgenticSystem()

    queries = [
        "Build a recommendation engine",
        "Create a data processing pipeline"
    ]

    for query in queries:
        result = system1.run(query, verbose=False)
        print(f"  • {query[:40]}... - Quality: {result['quality']:.2f}")

    stats1 = system1.get_stats()
    print(f"\nSession 1 stats: {stats1['total_sessions']} sessions, {stats1['avg_quality']:.2f} avg quality")

    # Second session (new system instance - memory persisted)
    print("\n[Session 2] Creating new system instance...")
    system2 = AgenticSystem()

    stats2 = system2.get_stats()
    print(f"Session 2 stats (loaded from disk): {stats2['total_sessions']} sessions, {stats2['avg_quality']:.2f} avg quality")

    if stats2['total_sessions'] == stats1['total_sessions']:
        print("✓ Memory successfully persisted and loaded!")
    else:
        print("✗ Memory persistence failed")


def main():
    """Run all examples"""
    print("\n" + "=" * 70)
    print("MULTI-AGENT COGNITIVE SYSTEM - USAGE EXAMPLES")
    print("=" * 70)

    examples = [
        ("Simple Queries", example_1_simple_query),
        ("Complex Queries", example_2_complex_query),
        ("Evolution", example_3_evolution),
        ("System 1 vs 2", example_4_performance_comparison),
        ("Memory Persistence", example_5_memory_persistence)
    ]

    print("\nAvailable examples:")
    for i, (name, _) in enumerate(examples, 1):
        print(f"  {i}. {name}")
    print(f"  {len(examples) + 1}. Run all examples")

    try:
        choice = input("\nSelect example (1-{}): ".format(len(examples) + 1)).strip()

        if choice == str(len(examples) + 1):
            # Run all
            for name, func in examples:
                func()
        elif choice.isdigit() and 1 <= int(choice) <= len(examples):
            # Run selected
            _, func = examples[int(choice) - 1]
            func()
        else:
            print("Invalid choice. Running all examples...")
            for name, func in examples:
                func()

    except KeyboardInterrupt:
        print("\n\nExamples interrupted by user.")
    except Exception as e:
        print(f"\nError: {e}")

    print("\n" + "=" * 70)
    print("Examples complete!")
    print("=" * 70)


if __name__ == "__main__":
    main()
