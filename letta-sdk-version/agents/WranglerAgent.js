/**
 * WranglerAgent - Supervisor and Evolution Engine
 *
 * This agent:
 * - Orchestrates the entire multi-agent pipeline
 * - Evaluates output quality
 * - Manages memory persistence
 * - Runs the evolutionary mutation loop
 */

import { readFileSync, writeFileSync } from 'fs';
import { fileURLToPath } from 'url';
import { dirname, join } from 'path';

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);

export class WranglerAgent {
  /**
   * Initialize wrangler with Letta client and agent state
   */
  constructor(client, qualityThreshold = 0.7) {
    this.client = client;
    this.schemaPath = join(__dirname, '../schemas/wrangler.json');
    this.state = this._loadState();
    this.qualityThreshold = qualityThreshold;

    this.router = null;
    this.planner = null;
    this.specialist = null;
  }

  _loadState() {
    try {
      const data = readFileSync(this.schemaPath, 'utf8');
      return JSON.parse(data);
    } catch (err) {
      console.error('Error loading wrangler state:', err);
      return { performance_log: [], mutation_history: [] };
    }
  }

  _saveState() {
    try {
      writeFileSync(this.schemaPath, JSON.stringify(this.state, null, 2));
    } catch (err) {
      console.error('Error saving wrangler state:', err);
    }
  }

  /**
   * Set references to other agents
   */
  setAgents(router, planner, specialist) {
    this.router = router;
    this.planner = planner;
    this.specialist = specialist;
  }

  /**
   * Main orchestration flow
   *
   * Pipeline:
   * 1. RouterAgent decides: answer or escalate
   * 2. If escalate -> PlannerAgent generates plan
   * 3. SpecialistAgent executes plan
   * 4. WranglerAgent evaluates quality
   * 5. Store successful plans or run mutation
   *
   * @param {string} userInput - User's question or task
   * @returns {Object} Response object with final answer and metadata
   */
  orchestrate(userInput) {
    const sessionId = `session_${Date.now()}`;

    try {
      // Step 1: Router decision
      const routerResult = this.router.process(userInput);

      if (routerResult.action === 'answer') {
        // Fast path - direct answer
        const response = {
          final_response: routerResult.response,
          quality: routerResult.confidence,
          path_taken: 'router_direct',
          evolved: false,
          session_id: sessionId
        };

        this._logPerformance(sessionId, 'router_direct', routerResult.confidence, true);
        return response;
      }

      // Step 2: Slow path - escalate to planner
      const plan = this.planner.generatePlan(userInput, {
        router_confidence: routerResult.confidence
      });

      // Step 3: Execute plan with specialist
      const executionResult = this.specialist.executePlan(plan);

      // Step 4: Evaluate quality
      const quality = executionResult.quality_estimate;
      const success = executionResult.success;

      // Step 5: Memory management and evolution
      let evolved = false;

      if (success && quality >= this.qualityThreshold) {
        // Store successful plan
        this.planner.storePlan(plan, true, quality);
        this._logPerformance(sessionId, 'planner_specialist', quality, true);
      } else {
        // Poor quality - trigger evolution
        this._evolveSystem(quality, plan, executionResult);
        evolved = true;
        this._logPerformance(sessionId, 'planner_specialist', quality, false);
      }

      // Build final response
      const response = {
        final_response: executionResult.result.output,
        quality,
        path_taken: 'planner_specialist',
        evolved,
        execution_log: executionResult.execution_log || [],
        session_id: sessionId
      };

      return response;
    } catch (error) {
      // Error handling
      this._logPerformance(sessionId, 'error', 0.0, false, error.message);
      return {
        final_response: `Error in processing: ${error.message}`,
        quality: 0.0,
        path_taken: 'error',
        evolved: false,
        session_id: sessionId
      };
    }
  }

  /**
   * Evolutionary mutation loop
   *
   * Rules:
   * - Only mutate ONE parameter per iteration
   * - Avoid mutating twice in a row (track last mutation)
   * - Choose mutation based on failure analysis
   */
  _evolveSystem(quality, plan, executionResult) {
    // Determine what to mutate based on quality score
    const mutationType = this._selectMutation(quality);

    const mutationRecord = {
      timestamp: new Date().toISOString(),
      quality_trigger: quality,
      mutation_type: mutationType,
      plan_id: plan.plan_id || 'unknown'
    };

    // Execute mutation
    if (mutationType === 'router_threshold') {
      // Adjust router threshold
      const oldThreshold = this.router.state.routing_threshold;
      // If quality is low, increase threshold (be more conservative)
      const adjustment = quality < 0.5 ? -0.05 : -0.02;
      const newThreshold = Math.max(0.5, Math.min(0.95, oldThreshold + adjustment));
      this.router.updateThreshold(newThreshold);

      mutationRecord.details = {
        old_threshold: oldThreshold,
        new_threshold: newThreshold
      };
    } else if (mutationType === 'planner_strategy') {
      // Mutate planner strategies
      this.planner.mutateStrategy('reprioritize');
      mutationRecord.details = { action: 'reprioritized strategies' };
    } else if (mutationType === 'add_semantic_memory') {
      // Add pattern to router's semantic memory based on plan
      const pattern = this._extractPattern(plan.input);
      this.router.addMemory(pattern, 'escalate', 0.7);
      mutationRecord.details = { pattern };
    }

    // Log mutation
    this.state.mutation_history.push(mutationRecord);

    // Keep only last 100 mutations
    if (this.state.mutation_history.length > 100) {
      this.state.mutation_history = this.state.mutation_history.slice(-100);
    }

    this._saveState();
  }

  /**
   * Select which mutation to apply based on quality and recent history
   */
  _selectMutation(quality) {
    // Avoid repeating the same mutation
    const recentMutations = this.state.mutation_history
      .slice(-3)
      .map(m => m.mutation_type);

    const mutations = ['router_threshold', 'planner_strategy', 'add_semantic_memory'];

    // Filter out recently used mutations
    let available = mutations.filter(m => !recentMutations.includes(m));

    if (available.length === 0) {
      available = mutations; // Reset if all were used
    }

    // Select based on quality
    if (quality < 0.4) {
      // Very poor - adjust router threshold
      return available.includes('router_threshold') ? 'router_threshold' : available[0];
    } else if (quality < 0.6) {
      // Poor - adjust planner
      return available.includes('planner_strategy') ? 'planner_strategy' : available[0];
    } else {
      // Moderate - add learning
      return available.includes('add_semantic_memory') ? 'add_semantic_memory' : available[0];
    }
  }

  /**
   * Extract a regex pattern from text (simplified)
   */
  _extractPattern(text) {
    // Simple word extraction for pattern
    const words = text.toLowerCase().split(' ').slice(0, 3); // First 3 words
    return `\\b(${words.join('|')})\\b`;
  }

  /**
   * Log performance metrics
   */
  _logPerformance(sessionId, path, quality, success, error = null) {
    const logEntry = {
      session_id: sessionId,
      timestamp: new Date().toISOString(),
      path_taken: path,
      quality,
      success
    };

    if (error) {
      logEntry.error = error;
    }

    this.state.performance_log.push(logEntry);

    // Keep only last 200 entries
    if (this.state.performance_log.length > 200) {
      this.state.performance_log = this.state.performance_log.slice(-200);
    }

    this._saveState();
  }

  /**
   * Get performance statistics
   */
  getPerformanceStats() {
    if (this.state.performance_log.length === 0) {
      return {
        total_sessions: 0,
        success_rate: 0.0,
        avg_quality: 0.0,
        mutations_applied: 0
      };
    }

    const total = this.state.performance_log.length;
    const successes = this.state.performance_log.filter(log => log.success).length;
    const avgQuality = this.state.performance_log.reduce((sum, log) => sum + log.quality, 0) / total;

    return {
      total_sessions: total,
      success_rate: Math.round((successes / total) * 100) / 100,
      avg_quality: Math.round(avgQuality * 100) / 100,
      mutations_applied: this.state.mutation_history.length
    };
  }

  /**
   * Get current state
   */
  getState() {
    return this.state;
  }
}
