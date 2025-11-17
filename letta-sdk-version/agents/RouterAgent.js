/**
 * RouterAgent (System 1) - Fast-path decision maker
 *
 * This agent quickly decides whether input requires:
 * - Reflexive answer (high confidence)
 * - Escalation to PlannerAgent (low confidence/complex)
 */

import { readFileSync, writeFileSync } from 'fs';
import { fileURLToPath } from 'url';
import { dirname, join } from 'path';

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);

export class RouterAgent {
  /**
   * Initialize router with Letta client and agent state
   */
  constructor(client, agentId = null) {
    this.client = client;
    this.agentId = agentId;
    this.schemaPath = join(__dirname, '../schemas/router.json');
    this.state = this._loadState();

    // Initialize with basic routing heuristics
    if (!this.state.semantic_memory || this.state.semantic_memory.length === 0) {
      this._initializeHeuristics();
    }
  }

  _loadState() {
    try {
      const data = readFileSync(this.schemaPath, 'utf8');
      return JSON.parse(data);
    } catch (err) {
      console.error('Error loading router state:', err);
      return { semantic_memory: [], routing_threshold: 0.8 };
    }
  }

  _saveState() {
    try {
      writeFileSync(this.schemaPath, JSON.stringify(this.state, null, 2));
    } catch (err) {
      console.error('Error saving router state:', err);
    }
  }

  _initializeHeuristics() {
    this.state.semantic_memory = [
      {
        pattern: "\\b(hello|hi|hey)\\b",
        response: "Hello! How can I help you?",
        confidence: 0.95
      },
      {
        pattern: "\\b(what is|define)\\b.*\\b(simple|basic)\\b",
        response: "simple_definition",
        confidence: 0.85
      },
      {
        pattern: "\\b(how to|explain)\\b",
        response: "escalate",
        confidence: 0.6
      }
    ];
    this._saveState();
  }

  /**
   * Process input and decide routing
   *
   * @param {string} userInput - User's question or task
   * @returns {Object} Decision object with action, response, and confidence
   */
  process(userInput) {
    const userInputLower = userInput.toLowerCase();

    // Check against semantic memory patterns
    let bestMatch = null;
    let highestConfidence = 0.0;

    for (const memory of this.state.semantic_memory) {
      const regex = new RegExp(memory.pattern, 'i');
      if (regex.test(userInputLower)) {
        if (memory.confidence > highestConfidence) {
          highestConfidence = memory.confidence;
          bestMatch = memory;
        }
      }
    }

    // Decision logic
    const threshold = this.state.routing_threshold;

    if (bestMatch && highestConfidence >= threshold) {
      // High confidence - answer directly
      if (bestMatch.response === 'escalate') {
        return {
          action: 'escalate',
          confidence: highestConfidence,
          reason: 'Pattern matched but requires deep thinking'
        };
      } else {
        return {
          action: 'answer',
          response: bestMatch.response,
          confidence: highestConfidence
        };
      }
    } else {
      // Low confidence - escalate to planner
      return {
        action: 'escalate',
        confidence: bestMatch ? highestConfidence : 0.0,
        reason: 'Low confidence or no pattern match'
      };
    }
  }

  /**
   * Update routing threshold (for evolution)
   */
  updateThreshold(newThreshold) {
    this.state.routing_threshold = Math.max(0.0, Math.min(1.0, newThreshold));
    this._saveState();
  }

  /**
   * Add new pattern to semantic memory
   */
  addMemory(pattern, response, confidence) {
    this.state.semantic_memory.push({
      pattern,
      response,
      confidence
    });
    this._saveState();
  }

  /**
   * Get current state
   */
  getState() {
    return this.state;
  }
}
