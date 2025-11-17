# 🧠 Thinking Fast and Slow - Multi-Agent Cognitive System

A **Letta-inspired** multi-agent architecture implementing **System 1 (fast)** and **System 2 (slow)** thinking with persistent memory and evolutionary learning.

This is a **minimal viable product (MVP)** that demonstrates the core principles of cognitive agent architectures while remaining simple and practical.

---

## 📦 Two Implementations Available

This repository contains **two complete implementations** of the same architecture:

### 1. **Python Version** (Letta-Inspired - Pure Python)
- **Location**: Root directory
- **Language**: Python 3.8+
- **Dependencies**: None (pure stdlib)
- **Best for**: Understanding the concepts, educational purposes, Python developers
- **README**: [README.md](README.md) (this file)

### 2. **Letta SDK Version** (Node.js/TypeScript)
- **Location**: [`letta-sdk-version/`](letta-sdk-version/)
- **Language**: JavaScript (Node.js 18+)
- **Dependencies**: `@letta-ai/letta-client`
- **Best for**: Production use, Letta SDK integration, JavaScript/TypeScript developers
- **README**: [letta-sdk-version/README.md](letta-sdk-version/README.md)

**Choose based on your preferred stack and use case. Both implement the same cognitive architecture.**

---

## 🎯 Overview

This system implements a multi-agent cognitive pipeline inspired by:
- **Daniel Kahneman's "Thinking, Fast and Slow"** - dual-process theory
- **Letta (formerly MemGPT)** - stateful agents with persistent memory
- **Evolutionary computing** - self-improvement through mutation

### Architecture

```
User Input
   ↓
RouterAgent (System 1) ← Fast heuristic-based decisions
   ↓  (if easy)
answer directly
   ↓  (if complex)
PlannerAgent (System 2) ← Deliberate multi-step reasoning
   ↓
SpecialistAgent ← Domain-specific execution
   ↓
WranglerAgent ← Evaluation + Evolution
   ↓
Memory write + mutation cycle
   ↓
Return final answer
```

---

## 🧩 Agents

### 1. **RouterAgent** (System 1 - Fast Thinking)
- **Purpose**: Quick pattern-based routing
- **Memory**: Semantic memory (heuristics, patterns)
- **Behavior**:
  - If confidence ≥ threshold → answer directly
  - If confidence < threshold → escalate to planner
- **Evolution**: Threshold adjusts based on performance

### 2. **PlannerAgent** (System 2 - Slow Thinking)
- **Purpose**: Multi-step deliberate planning
- **Memory**: Stores successful plans and strategies
- **Behavior**:
  - Decomposes complex tasks into steps
  - Selects appropriate strategy
  - Learns from successful executions
- **Evolution**: Strategy priorities can be mutated

### 3. **SpecialistAgent** (Domain Worker)
- **Purpose**: Execute domain-specific tasks
- **Memory**: Domain knowledge (tools, best practices)
- **Behavior**:
  - Executes plan steps
  - Estimates execution quality
  - Returns structured results

### 4. **WranglerAgent** (Supervisor + Evolution Engine)
- **Purpose**: Orchestration, evaluation, evolution
- **Memory**: Performance logs, mutation history
- **Behavior**:
  - Routes requests through pipeline
  - Evaluates output quality
  - Triggers evolutionary mutations on poor performance
  - Stores successful patterns

---

## 📚 Memory System

### Semantic Memory (Fast Recall)
- Stored in RouterAgent
- Pattern-based heuristics
- Quick confidence scores
- Constantly updated through evolution

### Narrative Memory (Long-term Structured)
- Stored in PlannerAgent
- Successful plans and strategies
- Historical context
- Retrieved for similar future tasks

### Domain Knowledge
- Stored in SpecialistAgent
- Tools, best practices
- Execution patterns

### Performance Tracking
- Stored in WranglerAgent
- Session logs
- Mutation history
- Quality metrics

---

## 🔁 Evolution Loop

The system **self-improves** through a minimal mutation cycle:

```python
if output_quality < threshold:
    # Select mutation (avoid repeating recent mutations)
    mutation = select_mutation(quality)

    # Mutate ONE parameter
    if mutation == "router_threshold":
        adjust_routing_confidence()
    elif mutation == "planner_strategy":
        reprioritize_strategies()
    elif mutation == "add_semantic_memory":
        add_learned_pattern()
else:
    # Store successful plan
    store_plan_for_future_use()
```

**Rules:**
- Only **one mutation per iteration**
- No consecutive identical mutations
- Quality-based mutation selection

---

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/markreveley/thinking-fast-and-slow-letta.git
cd thinking-fast-and-slow-letta

# No external dependencies needed! Uses Python stdlib
# Python 3.8+ required

# Make main.py executable (optional)
chmod +x main.py
```

### Usage

#### Interactive Mode (Recommended)
```bash
python main.py --interactive
```

#### Single Query
```bash
python main.py "How do I scrape data from a website?"
```

#### View Statistics
```bash
python main.py --stats
```

---

## 📖 Examples

### Example 1: Simple Query (Fast Path)

```bash
$ python main.py "Hello"

🧠 Initializing Multi-Agent Cognitive System...
  ✓ RouterAgent (System 1) initialized
  ✓ PlannerAgent (System 2) initialized
  ✓ SpecialistAgent initialized
  ✓ WranglerAgent (Supervisor) initialized
  ✓ Agents connected

📥 Input: Hello

🎯 Path taken: router_direct
📊 Quality: 0.95

💬 Response:
Hello! How can I help you?
```

### Example 2: Complex Query (Slow Path)

```bash
$ python main.py "How do I build a web scraper for product data?"

📥 Input: How do I build a web scraper for product data?

🎯 Path taken: planner_specialist
📊 Quality: 0.85

📝 Execution Log:
  • Step 1: Identify target URL or data source -> success
  • Step 2: Validate source accessibility -> success
  • Step 3: Extract relevant data -> success
  • Step 4: Structure and validate output -> success

💬 Response:
Identified requirements for: Identify target URL or data source ->
Validated: Validate source accessibility ->
Gathered data for: Extract relevant data ->
Processed: Structure and validate output
```

### Example 3: Evolution in Action

When quality is poor, the system automatically evolves:

```bash
🎯 Path taken: planner_specialist
📊 Quality: 0.45
🧬 System evolved (mutation applied)
```

The mutation might:
- Adjust router threshold (be more/less conservative)
- Reprioritize planning strategies
- Add new semantic memory patterns

---

## 📊 Performance Tracking

View cumulative statistics:

```bash
$ python main.py --stats

📈 Performance Statistics
============================================================
Total sessions: 42
Success rate: 85.7%
Average quality: 0.78
Mutations applied: 6
============================================================
```

---

## 🛠️ Project Structure

```
thinking-fast-and-slow-letta/
├── agents/
│   ├── __init__.py
│   ├── router_agent.py      # System 1 (fast thinking)
│   ├── planner_agent.py     # System 2 (slow thinking)
│   ├── specialist_agent.py  # Domain executor
│   └── wrangler_agent.py    # Supervisor + evolution
├── schemas/
│   ├── router.json          # Router state
│   ├── planner.json         # Planner state
│   ├── specialist.json      # Specialist state
│   └── wrangler.json        # Wrangler state
├── examples/
│   └── example_usage.py     # Usage examples
├── main.py                  # Main orchestrator
├── requirements.txt
├── setup.py
├── .gitignore
└── README.md
```

---

## 🔬 How It Works

### 1. Initialization
All agents load their state from JSON schemas in `schemas/` directory.

### 2. Request Processing
```python
# User input flows through the pipeline
result = wrangler.orchestrate(user_input)

# Internally:
# 1. Router checks confidence
# 2. If low, escalates to Planner
# 3. Planner generates multi-step plan
# 4. Specialist executes each step
# 5. Wrangler evaluates quality
# 6. On poor quality → evolve
# 7. On good quality → store for learning
```

### 3. State Persistence
After each run, all agent states are saved back to schemas/, creating a **persistent memory** that survives restarts.

### 4. Continuous Improvement
The evolution loop ensures the system gets better over time:
- Learns which patterns to route fast
- Learns which planning strategies work
- Adjusts decision thresholds
- Accumulates domain knowledge

---

## 🎓 Learning Resources

### Letta (MemGPT)
- [Letta Documentation](https://docs.letta.com/)
- [Letta GitHub](https://github.com/letta-ai/letta)
- [MemGPT Paper](https://arxiv.org/abs/2310.08560)

### Dual-Process Theory
- "Thinking, Fast and Slow" by Daniel Kahneman
- [Wikipedia: Dual Process Theory](https://en.wikipedia.org/wiki/Dual_process_theory)

### Multi-Agent Systems
- [Agent Architecture Patterns](https://www.letta.com/blog/ai-agents-stack)

---

## 🚧 Future Enhancements

This is an **MVP**. Potential improvements:

1. **LLM Integration**
   - Replace pattern matching with real LLM calls
   - Use Claude/GPT for actual planning and reasoning

2. **Vector Embeddings**
   - Replace keyword matching with semantic similarity
   - Use sentence-transformers for memory retrieval

3. **More Specialists**
   - Web scraping agent
   - Data analysis agent
   - Code generation agent

4. **Advanced Evolution**
   - Genetic algorithms for multi-parameter optimization
   - A/B testing of mutations
   - Fitness scoring

5. **Letta SDK Integration**
   - Connect to actual Letta server
   - Use Letta's memory blocks
   - Leverage Letta's advanced context management

---

## 🤝 Contributing

Contributions welcome! This is a learning project demonstrating core concepts.

Areas for contribution:
- Additional specialist agents
- Better planning heuristics
- Evolution strategies
- Testing and benchmarks
- Documentation

---

## 📄 License

MIT License - feel free to use and modify for your projects.

---

## 🙏 Acknowledgments

- **Letta team** for pioneering stateful agent memory
- **Daniel Kahneman** for dual-process theory
- **Anthropic** for Claude and agent frameworks

---

## 💡 Philosophy

This system demonstrates that **effective AI agents don't need to be complex**. The key principles:

1. **Fast vs. Slow thinking** - optimize for common cases, deep-think when needed
2. **Persistent memory** - agents that learn and remember
3. **Self-improvement** - evolutionary feedback loops
4. **Minimal viable complexity** - ~600 lines of clear, understandable code

The goal is **educational and practical** - understanding these patterns helps build better agent systems.

---

**Built with Python 3.8+ • No external dependencies required • Inspired by Letta**
