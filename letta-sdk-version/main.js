#!/usr/bin/env node
/**
 * Main Orchestrator for Multi-Agent Cognitive System (Letta SDK Version)
 *
 * This is the entry point that initializes the Letta client and all agents,
 * providing a simple interface for running the agentic pipeline.
 *
 * Usage:
 *   node main.js "Your question or task here"
 *   node main.js --interactive  # Interactive mode
 *   node main.js --stats        # Show performance stats
 */

import { LettaClient } from '@letta-ai/letta-client';
import { RouterAgent } from './agents/RouterAgent.js';
import { PlannerAgent } from './agents/PlannerAgent.js';
import { SpecialistAgent } from './agents/SpecialistAgent.js';
import { WranglerAgent } from './agents/WranglerAgent.js';
import readline from 'readline';

/**
 * Main system orchestrator using Letta SDK
 */
class AgenticSystem {
  constructor(config = {}) {
    this.config = config;
    this.client = null;
    this.router = null;
    this.planner = null;
    this.specialist = null;
    this.wrangler = null;
  }

  /**
   * Initialize the Letta client and all agents
   */
  async initialize() {
    console.log('🧠 Initializing Multi-Agent Cognitive System (Letta SDK)...\n');

    // Initialize Letta client
    // For local development, use baseUrl. For production, use token.
    const lettaConfig = this.config.lettaApiKey
      ? { token: this.config.lettaApiKey }
      : { baseUrl: this.config.lettaBaseUrl || 'http://localhost:8283' };

    try {
      this.client = new LettaClient(lettaConfig);
      console.log('  ✓ Letta client initialized');
    } catch (err) {
      console.error('  ✗ Failed to initialize Letta client');
      console.error('  Note: This MVP uses file-based state instead of Letta server');
      console.log('  ✓ Falling back to standalone mode (no Letta server required)\n');
      // Continue without Letta client - agents will use file-based state
    }

    // Initialize all agents
    this.router = new RouterAgent(this.client);
    console.log('  ✓ RouterAgent (System 1) initialized');

    this.planner = new PlannerAgent(this.client);
    console.log('  ✓ PlannerAgent (System 2) initialized');

    this.specialist = new SpecialistAgent(this.client);
    console.log('  ✓ SpecialistAgent initialized');

    this.wrangler = new WranglerAgent(this.client, 0.7);
    console.log('  ✓ WranglerAgent (Supervisor) initialized');

    // Link agents together
    this.wrangler.setAgents(this.router, this.planner, this.specialist);
    console.log('  ✓ Agents connected\n');
  }

  /**
   * Run the agentic pipeline on user input
   */
  run(userInput, verbose = true) {
    if (verbose) {
      console.log(`📥 Input: ${userInput}\n`);
      console.log('='.repeat(60));
    }

    // Run orchestration
    const response = this.wrangler.orchestrate(userInput);

    if (verbose) {
      this._printResponse(response);
    }

    return response;
  }

  /**
   * Pretty print the response
   */
  _printResponse(response) {
    console.log(`\n🎯 Path taken: ${response.path_taken}`);
    console.log(`📊 Quality: ${response.quality.toFixed(2)}`);

    if (response.evolved) {
      console.log('🧬 System evolved (mutation applied)');
    }

    if (response.execution_log && response.execution_log.length > 0) {
      console.log('\n📝 Execution Log:');
      for (const logEntry of response.execution_log) {
        console.log(`  • ${logEntry}`);
      }
    }

    console.log(`\n💬 Response:\n${response.final_response}`);
    console.log('='.repeat(60));
  }

  /**
   * Get performance statistics
   */
  getStats() {
    return this.wrangler.getPerformanceStats();
  }

  /**
   * Print performance statistics
   */
  printStats() {
    const stats = this.getStats();

    console.log('\n📈 Performance Statistics');
    console.log('='.repeat(60));
    console.log(`Total sessions: ${stats.total_sessions}`);
    console.log(`Success rate: ${(stats.success_rate * 100).toFixed(1)}%`);
    console.log(`Average quality: ${stats.avg_quality.toFixed(2)}`);
    console.log(`Mutations applied: ${stats.mutations_applied}`);
    console.log('='.repeat(60));
  }

  /**
   * Run in interactive mode
   */
  async interactiveMode() {
    console.log('\n🤖 Interactive Mode - Multi-Agent Cognitive System');
    console.log('='.repeat(60));
    console.log('Commands:');
    console.log('  - Type your question/task');
    console.log('  - "stats" to see performance statistics');
    console.log('  - "quit" or "exit" to quit');
    console.log('='.repeat(60));

    const rl = readline.createInterface({
      input: process.stdin,
      output: process.stdout,
      prompt: '\n💭 You: '
    });

    rl.prompt();

    rl.on('line', (input) => {
      const userInput = input.trim();

      if (!userInput) {
        rl.prompt();
        return;
      }

      if (['quit', 'exit', 'q'].includes(userInput.toLowerCase())) {
        console.log('\n👋 Goodbye!');
        rl.close();
        return;
      }

      if (userInput.toLowerCase() === 'stats') {
        this.printStats();
        rl.prompt();
        return;
      }

      // Process input
      try {
        this.run(userInput, true);
      } catch (err) {
        console.error(`\n❌ Error: ${err.message}`);
      }

      rl.prompt();
    });

    rl.on('close', () => {
      console.log('\n👋 Goodbye!');
      process.exit(0);
    });
  }
}

/**
 * Main entry point
 */
async function main() {
  const args = process.argv.slice(2);

  // Parse command line arguments
  const config = {
    lettaApiKey: process.env.LETTA_API_KEY,
    lettaBaseUrl: process.env.LETTA_BASE_URL || 'http://localhost:8283'
  };

  let mode = 'single';
  let userInput = '';

  for (let i = 0; i < args.length; i++) {
    const arg = args[i];

    if (arg === '-i' || arg === '--interactive') {
      mode = 'interactive';
    } else if (arg === '-s' || arg === '--stats') {
      mode = 'stats';
    } else if (arg === '-h' || arg === '--help') {
      console.log(`
Multi-Agent Cognitive System (Letta SDK)

Usage:
  node main.js "Your question here"    # Single query
  node main.js --interactive           # Interactive mode
  node main.js --stats                 # Show statistics
  node main.js --help                  # Show this help

Environment Variables:
  LETTA_API_KEY      Your Letta API key (optional)
  LETTA_BASE_URL     Letta server URL (default: http://localhost:8283)

Examples:
  node main.js "How do I build a web scraper?"
  node main.js --interactive
  LETTA_API_KEY=your-key node main.js "Analyze this data"
      `);
      process.exit(0);
    } else {
      userInput += (userInput ? ' ' : '') + arg;
    }
  }

  // Initialize system
  const system = new AgenticSystem(config);
  await system.initialize();

  // Handle different modes
  if (mode === 'stats') {
    system.printStats();
  } else if (mode === 'interactive') {
    await system.interactiveMode();
  } else if (userInput) {
    // Single query mode
    system.run(userInput, true);
  } else {
    // No input - enter interactive mode
    await system.interactiveMode();
  }
}

// Run if executed directly
if (import.meta.url === `file://${process.argv[1]}`) {
  main().catch(err => {
    console.error('Fatal error:', err);
    process.exit(1);
  });
}

export { AgenticSystem };
