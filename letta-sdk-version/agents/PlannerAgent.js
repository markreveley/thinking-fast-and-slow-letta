/**
 * PlannerAgent (System 2) - Deliberate, multi-step reasoning
 *
 * This agent handles:
 * - Complex queries requiring multi-step thinking
 * - Generating task plans
 * - Learning from successful strategies
 */

import { readFileSync, writeFileSync } from 'fs';
import { fileURLToPath } from 'url';
import { dirname, join } from 'path';

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);

export class PlannerAgent {
  /**
   * Initialize planner with Letta client and agent state
   */
  constructor(client, agentId = null) {
    this.client = client;
    this.agentId = agentId;
    this.schemaPath = join(__dirname, '../schemas/planner.json');
    this.state = this._loadState();

    // Initialize with basic strategies if empty
    if (!this.state.strategies || this.state.strategies.length === 0) {
      this._initializeStrategies();
    }
  }

  _loadState() {
    try {
      const data = readFileSync(this.schemaPath, 'utf8');
      return JSON.parse(data);
    } catch (err) {
      console.error('Error loading planner state:', err);
      return { plans: [], strategies: [] };
    }
  }

  _saveState() {
    try {
      writeFileSync(this.schemaPath, JSON.stringify(this.state, null, 2));
    } catch (err) {
      console.error('Error saving planner state:', err);
    }
  }

  _initializeStrategies() {
    this.state.strategies = [
      {
        name: 'decompose_and_solve',
        description: 'Break complex problems into smaller steps',
        priority: 1
      },
      {
        name: 'search_then_execute',
        description: 'Gather information before taking action',
        priority: 2
      },
      {
        name: 'validate_then_commit',
        description: 'Verify results before finalizing',
        priority: 3
      }
    ];
    this._saveState();
  }

  /**
   * Generate a multi-step plan for complex input
   *
   * @param {string} userInput - User's question or task
   * @param {Object} context - Additional context
   * @returns {Object} Plan object with steps and strategy
   */
  generatePlan(userInput, context = {}) {
    // Simple rule-based planning (in production, this would use LLM)
    const steps = this._decomposeTask(userInput);
    const timestamp = new Date().toISOString();
    const planId = `plan_${this.state.plans.length}_${Date.now()}`;

    const plan = {
      plan_id: planId,
      input: userInput,
      steps,
      strategy: this._selectStrategy(userInput),
      timestamp,
      context
    };

    return plan;
  }

  _decomposeTask(userInput) {
    const userInputLower = userInput.toLowerCase();

    // Pattern-based decomposition
    if (userInputLower.includes('scrape') || userInputLower.includes('fetch')) {
      return [
        'Identify target URL or data source',
        'Validate source accessibility',
        'Extract relevant data',
        'Structure and validate output'
      ];
    } else if (userInputLower.includes('analyze') || userInputLower.includes('compare')) {
      return [
        'Gather necessary data',
        'Process and normalize data',
        'Perform analysis',
        'Generate insights and summary'
      ];
    } else if (userInputLower.includes('build') || userInputLower.includes('create')) {
      return [
        'Define requirements and constraints',
        'Design solution architecture',
        'Implement core functionality',
        'Test and validate'
      ];
    } else {
      // Generic multi-step approach
      return [
        'Understand the request',
        'Gather required information',
        'Process and execute',
        'Validate and respond'
      ];
    }
  }

  _selectStrategy(userInput) {
    // Simple heuristic - in production would be more sophisticated
    if (userInput.split(' ').length > 20) {
      return 'decompose_and_solve';
    } else if (/\b(search|find|lookup)\b/i.test(userInput)) {
      return 'search_then_execute';
    } else {
      return 'validate_then_commit';
    }
  }

  /**
   * Store a plan for future learning
   *
   * @param {Object} plan - The plan that was executed
   * @param {boolean} success - Whether it succeeded
   * @param {number} qualityScore - Quality rating (0-1)
   */
  storePlan(plan, success, qualityScore) {
    const planRecord = {
      ...plan,
      success,
      quality_score: qualityScore,
      stored_at: new Date().toISOString()
    };

    this.state.plans.push(planRecord);

    // Keep only last 50 plans to avoid bloat
    if (this.state.plans.length > 50) {
      this.state.plans = this.state.plans.slice(-50);
    }

    this._saveState();
  }

  /**
   * Retrieve similar successful plans from memory
   */
  getSimilarPlans(userInput, limit = 3) {
    const inputWords = new Set(userInput.toLowerCase().split(' '));
    const scoredPlans = [];

    for (const plan of this.state.plans) {
      if (!plan.success) continue;

      const planWords = new Set(plan.input.toLowerCase().split(' '));
      const intersection = new Set([...inputWords].filter(x => planWords.has(x)));
      const similarity = intersection.size / Math.max(inputWords.size, planWords.size, 1);

      scoredPlans.push({ similarity, plan });
    }

    // Sort by similarity and return top N
    scoredPlans.sort((a, b) => b.similarity - a.similarity);
    return scoredPlans.slice(0, limit).map(item => item.plan);
  }

  /**
   * Mutate planning strategies (for evolution)
   */
  mutateStrategy(mutationType = 'reprioritize') {
    if (mutationType === 'reprioritize' && this.state.strategies.length > 1) {
      // Swap priorities of two strategies
      const idx1 = Math.floor(Math.random() * this.state.strategies.length);
      let idx2 = Math.floor(Math.random() * this.state.strategies.length);
      while (idx2 === idx1) {
        idx2 = Math.floor(Math.random() * this.state.strategies.length);
      }

      [this.state.strategies[idx1].priority, this.state.strategies[idx2].priority] =
        [this.state.strategies[idx2].priority, this.state.strategies[idx1].priority];

      this._saveState();
    }
  }

  /**
   * Get current state
   */
  getState() {
    return this.state;
  }
}
