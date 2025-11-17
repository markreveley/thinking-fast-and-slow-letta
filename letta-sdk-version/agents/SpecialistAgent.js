/**
 * SpecialistAgent - Domain-specific task executor
 *
 * This agent executes plans with domain-specific knowledge.
 * For MVP, implements a basic placeholder with simple task execution.
 */

import { readFileSync, writeFileSync } from 'fs';
import { fileURLToPath } from 'url';
import { dirname, join } from 'path';

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);

export class SpecialistAgent {
  /**
   * Initialize specialist with Letta client and agent state
   */
  constructor(client, agentId = null) {
    this.client = client;
    this.agentId = agentId;
    this.schemaPath = join(__dirname, '../schemas/specialist.json');
    this.state = this._loadState();

    // Initialize with basic domain knowledge
    if (!this.state.domain_knowledge || this.state.domain_knowledge.length === 0) {
      this._initializeDomainKnowledge();
    }
  }

  _loadState() {
    try {
      const data = readFileSync(this.schemaPath, 'utf8');
      return JSON.parse(data);
    } catch (err) {
      console.error('Error loading specialist state:', err);
      return { domain_knowledge: [] };
    }
  }

  _saveState() {
    try {
      writeFileSync(this.schemaPath, JSON.stringify(this.state, null, 2));
    } catch (err) {
      console.error('Error saving specialist state:', err);
    }
  }

  _initializeDomainKnowledge() {
    this.state.domain_knowledge = [
      {
        domain: 'web_scraping',
        tools: ['requests', 'beautifulsoup', 'selenium'],
        best_practices: [
          'Check robots.txt',
          'Rate limiting',
          'User-agent headers'
        ]
      },
      {
        domain: 'data_analysis',
        tools: ['pandas', 'numpy', 'matplotlib'],
        best_practices: [
          'Validate input data',
          'Handle missing values',
          'Normalize before comparison'
        ]
      },
      {
        domain: 'text_processing',
        tools: ['re', 'nltk', 'spacy'],
        best_practices: [
          'Lowercase normalization',
          'Remove special characters',
          'Tokenization'
        ]
      }
    ];
    this._saveState();
  }

  /**
   * Execute a plan and return results
   *
   * @param {Object} plan - Plan object from PlannerAgent with 'steps' field
   * @returns {Object} Execution results with quality estimate
   */
  executePlan(plan) {
    const executionLog = [];
    const results = [];

    try {
      // Execute each step in the plan
      for (let i = 0; i < plan.steps.length; i++) {
        const step = plan.steps[i];
        const stepResult = this._executeStep(step, i);
        executionLog.push(`Step ${i + 1}: ${step} -> ${stepResult.status}`);
        results.push(stepResult);
      }

      // Evaluate overall success
      const success = results.every(r => r.status === 'success');
      const qualityEstimate = this._estimateQuality(results, plan);

      return {
        result: {
          steps_completed: results.length,
          steps_succeeded: results.filter(r => r.status === 'success').length,
          output: this._synthesizeOutput(results)
        },
        quality_estimate: qualityEstimate,
        execution_log: executionLog,
        success,
        timestamp: new Date().toISOString()
      };
    } catch (error) {
      return {
        result: null,
        quality_estimate: 0.0,
        execution_log: executionLog.concat([`Error: ${error.message}`]),
        success: false,
        error: error.message
      };
    }
  }

  /**
   * Execute a single step (simplified placeholder)
   */
  _executeStep(step, stepIndex) {
    const stepLower = step.toLowerCase();

    // Simple pattern matching for demonstration
    if (/\b(identify|define|understand)\b/.test(stepLower)) {
      return {
        status: 'success',
        output: `Identified requirements for: ${step}`,
        confidence: 0.85
      };
    } else if (/\b(validate|verify|check)\b/.test(stepLower)) {
      return {
        status: 'success',
        output: `Validated: ${step}`,
        confidence: 0.90
      };
    } else if (/\b(extract|fetch|gather)\b/.test(stepLower)) {
      return {
        status: 'success',
        output: `Gathered data for: ${step}`,
        confidence: 0.80
      };
    } else if (/\b(process|analyze|execute)\b/.test(stepLower)) {
      return {
        status: 'success',
        output: `Processed: ${step}`,
        confidence: 0.85
      };
    } else {
      return {
        status: 'success',
        output: `Completed: ${step}`,
        confidence: 0.75
      };
    }
  }

  /**
   * Estimate quality of execution (0-1)
   */
  _estimateQuality(results, plan) {
    if (results.length === 0) return 0.0;

    const successRate = results.filter(r => r.status === 'success').length / results.length;
    const avgConfidence = results.reduce((sum, r) => sum + (r.confidence || 0.5), 0) / results.length;

    // Weight: 60% success, 40% confidence
    const quality = (successRate * 0.6) + (avgConfidence * 0.4);

    return Math.round(quality * 100) / 100;
  }

  /**
   * Synthesize final output from step results
   */
  _synthesizeOutput(results) {
    const outputs = results
      .filter(r => r.output)
      .map(r => r.output);
    return outputs.join(' -> ');
  }

  /**
   * Add new domain knowledge to memory
   */
  addDomainKnowledge(domain, tools, bestPractices) {
    this.state.domain_knowledge.push({
      domain,
      tools,
      best_practices: bestPractices,
      added_at: new Date().toISOString()
    });
    this._saveState();
  }

  /**
   * Retrieve domain-specific knowledge
   */
  getDomainKnowledge(domain) {
    return this.state.domain_knowledge.find(k => k.domain === domain) || {};
  }

  /**
   * Get current state
   */
  getState() {
    return this.state;
  }
}
