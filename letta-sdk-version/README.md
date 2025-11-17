# 🧠 Multi-Agent Cognitive System (Letta SDK Version)

A **minimal MVP** multi-agent architecture built with the **Letta SDK** implementing **System 1 (fast)** and **System 2 (slow)** thinking with persistent memory and evolutionary learning.

This is the **simplest possible Letta-based implementation** that preserves all core cognitive architecture principles.

---

## 🎯 Overview

This system uses the **Letta TypeScript SDK** (@letta-ai/letta-client) to implement a multi-agent cognitive pipeline with:

- **4 specialized agents** (Router, Planner, Specialist, Wrangler)
- **Persistent state** through Letta memory blocks and local schemas
- **Dual-process thinking** (fast heuristics + slow deliberation)
- **Self-improvement** via evolutionary mutation loop

### Architecture

```
User Input
   ↓
RouterAgent (System 1) ← Fast pattern matching
   ↓  (high confidence)
answer directly
   ↓  (low confidence)
PlannerAgent (System 2) ← Deliberate multi-step planning
   ↓
SpecialistAgent ← Execute plan steps
   ↓
WranglerAgent ← Evaluate + Evolve
   ↓
Memory write + optional mutation
   ↓
Return final answer
```

---

## 🚀 Quick Start

### Prerequisites

- **Node.js 18+**
- **npm or yarn**
- **Letta API key** (optional - see below)

### Installation

```bash
# Install dependencies
npm install

# Or with yarn
yarn install
```

### Configuration

**Option 1: Standalone Mode (No Letta Server Required)**

The system works out-of-the-box with file-based state persistence. No Letta server needed for MVP functionality.

**Option 2: With Letta Cloud/Server**

Set environment variables:

```bash
export LETTA_API_KEY="your-api-key-here"
# Or for self-hosted:
export LETTA_BASE_URL="http://localhost:8283"
```

---

## 📖 Usage

### Single Query

```bash
node main.js "How do I build a web scraper?"
```

### Interactive Mode

```bash
node main.js --interactive
```

### View Statistics

```bash
node main.js --stats
```

### Help

```bash
node main.js --help
```

---

## 📁 Project Structure

```
letta-sdk-version/
├── agents/
│   ├── RouterAgent.js      # System 1 - Fast heuristic routing
│   ├── PlannerAgent.js     # System 2 - Deliberate planning
│   ├── SpecialistAgent.js  # Domain-specific execution
│   └── WranglerAgent.js    # Supervisor + evolution engine
├── schemas/
│   ├── router.json         # Router state (semantic memory, threshold)
│   ├── planner.json        # Planner state (plans, strategies)
│   ├── specialist.json     # Specialist state (domain knowledge)
│   └── wrangler.json       # Wrangler state (performance log, mutations)
├── main.js                 # Main orchestrator
├── package.json
└── README.md
```

---

## 🧩 Agents

### 1. RouterAgent (System 1 - Fast Thinking)

**File:** `agents/RouterAgent.js`

**Purpose:** Fast pattern-based decision making

**State Schema:**
```json
{
  "semantic_memory": [
    {
      "pattern": "regex pattern",
      "response": "answer or 'escalate'",
      "confidence": 0.0-1.0
    }
  ],
  "routing_threshold": 0.8
}
```

**Behavior:**
- Pattern matches user input against semantic memory
- If confidence ≥ threshold → answer directly
- If confidence < threshold → escalate to PlannerAgent
- Threshold evolves based on performance

---

### 2. PlannerAgent (System 2 - Slow Thinking)

**File:** `agents/PlannerAgent.js`

**Purpose:** Multi-step deliberate planning

**State Schema:**
```json
{
  "plans": [
    {
      "plan_id": "unique_id",
      "input": "original query",
      "steps": ["step1", "step2", ...],
      "strategy": "strategy name",
      "success": true/false,
      "quality_score": 0.0-1.0
    }
  ],
  "strategies": [
    {
      "name": "strategy name",
      "description": "what it does",
      "priority": 1-3
    }
  ]
}
```

**Behavior:**
- Decomposes complex tasks into steps
- Selects appropriate strategy
- Stores successful plans for future reference
- Strategy priorities can mutate

---

### 3. SpecialistAgent (Domain Worker)

**File:** `agents/SpecialistAgent.js`

**Purpose:** Execute plan steps with domain knowledge

**State Schema:**
```json
{
  "domain_knowledge": [
    {
      "domain": "domain name",
      "tools": ["tool1", "tool2"],
      "best_practices": ["practice1", "practice2"]
    }
  ]
}
```

**Behavior:**
- Executes each step in the plan
- Estimates quality of execution
- Returns structured results with confidence scores

---

### 4. WranglerAgent (Supervisor + Evolution)

**File:** `agents/WranglerAgent.js`

**Purpose:** Orchestrate pipeline, evaluate quality, trigger evolution

**State Schema:**
```json
{
  "performance_log": [
    {
      "session_id": "unique_id",
      "timestamp": "ISO date",
      "path_taken": "router_direct|planner_specialist",
      "quality": 0.0-1.0,
      "success": true/false
    }
  ],
  "mutation_history": [
    {
      "timestamp": "ISO date",
      "quality_trigger": 0.0-1.0,
      "mutation_type": "type",
      "details": {}
    }
  ]
}
```

**Behavior:**
- Routes requests through the pipeline
- Evaluates output quality
- Stores successful patterns
- Triggers mutations on poor performance

---

## 🔁 Evolution Loop

The system **self-improves** through minimal mutations:

```javascript
if (quality < threshold) {
  // Select mutation (avoid recent duplicates)
  mutationType = selectMutation(quality);

  // Mutate ONE parameter
  if (mutationType === 'router_threshold') {
    adjustRoutingConfidence();  // More/less conservative
  } else if (mutationType === 'planner_strategy') {
    reprioritizeStrategies();   // Reorder strategy priorities
  } else if (mutationType === 'add_semantic_memory') {
    addLearnedPattern();        // Store new pattern
  }
} else {
  // Store successful plan
  storePlanForFutureUse();
}
```

**Mutation Rules:**
- Only **1 mutation per iteration**
- No consecutive identical mutations
- Quality-based selection (worse = more aggressive changes)

---

## 📊 Examples

### Example 1: Simple Query (Fast Path)

```bash
$ node main.js "Hello"

🧠 Initializing Multi-Agent Cognitive System (Letta SDK)...
  ✓ Letta client initialized
  ✓ RouterAgent (System 1) initialized
  ✓ PlannerAgent (System 2) initialized
  ✓ SpecialistAgent initialized
  ✓ WranglerAgent (Supervisor) initialized
  ✓ Agents connected

📥 Input: Hello
============================================================

🎯 Path taken: router_direct
📊 Quality: 0.95

💬 Response:
Hello! How can I help you?
============================================================
```

### Example 2: Complex Query (Slow Path)

```bash
$ node main.js "How do I build a web scraper for product data?"

📥 Input: How do I build a web scraper for product data?
============================================================

🎯 Path taken: planner_specialist
📊 Quality: 0.94

📝 Execution Log:
  • Step 1: Identify target URL or data source -> success
  • Step 2: Validate source accessibility -> success
  • Step 3: Extract relevant data -> success
  • Step 4: Structure and validate output -> success

💬 Response:
Identified requirements for: Identify target URL or data source ->
Validated: Validate source accessibility ->
Gathered data for: Extract relevant data ->
Validated: Structure and validate output
============================================================
```

### Example 3: Evolution in Action

When quality drops below threshold (0.7), the system evolves:

```bash
🎯 Path taken: planner_specialist
📊 Quality: 0.45
🧬 System evolved (mutation applied)
```

Mutation applied: Router threshold adjusted from 0.80 → 0.75 (be less conservative)

---

## 🔧 Development

### Adding New Domain Knowledge

```javascript
specialist.addDomainKnowledge(
  'new_domain',
  ['tool1', 'tool2'],
  ['best practice 1', 'best practice 2']
);
```

### Customizing Strategies

Edit `schemas/planner.json`:

```json
{
  "strategies": [
    {
      "name": "your_custom_strategy",
      "description": "What it does",
      "priority": 1
    }
  ]
}
```

### Adjusting Quality Threshold

```javascript
const wrangler = new WranglerAgent(client, 0.8); // 0.8 instead of 0.7
```

---

## 🎓 Letta SDK Integration

This implementation uses:

- `@letta-ai/letta-client` for Letta SDK
- **Memory blocks** (when connected to Letta server)
- **File-based state** (standalone mode)
- **Hybrid approach**: Works with or without Letta server

### With Letta Server

Agents can use Letta's advanced memory management:

```javascript
// Create agent with memory blocks
const agentState = await client.agents.create({
  memoryBlocks: [
    { label: "semantic_memory", value: JSON.stringify(state.semantic_memory) },
    { label: "routing_threshold", value: state.routing_threshold.toString() }
  ]
});

// Update memory
await client.agents.blocks.modify(agentId, "routing_threshold", {
  value: newThreshold.toString()
});
```

### Standalone Mode

Falls back to JSON file persistence (no server required).

---

## 📈 Performance Tracking

View cumulative statistics:

```bash
$ node main.js --stats

📈 Performance Statistics
============================================================
Total sessions: 42
Success rate: 85.7%
Average quality: 0.78
Mutations applied: 6
============================================================
```

---

## 🔮 Future Enhancements

1. **Full Letta Integration**
   - Use Letta memory blocks for all state
   - Leverage Letta's vector similarity search
   - Multi-agent shared memory

2. **LLM Integration**
   - Replace pattern matching with LLM reasoning
   - Use Claude/GPT for actual planning

3. **Advanced Evolution**
   - Multi-parameter optimization
   - A/B testing mutations
   - Fitness scoring

4. **More Specialists**
   - Web scraping specialist
   - Data analysis specialist
   - Code generation specialist

---

## 📄 License

MIT License

---

## 🙏 Acknowledgments

- **Letta team** (@letta-ai) for the stateful agent platform
- **MemGPT paper** for the memory management concepts
- **Daniel Kahneman** for dual-process theory

---

**Built with Letta SDK • Node.js 18+ • TypeScript-ready • Minimal Dependencies**
