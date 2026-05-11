# Design Notes — LLM Agent in a Virtual World

## World Design

I chose a 2D grid world for deliberate simplicity. The goal of this project 
is to demonstrate a clean agent harness, not a complex environment. A 2D grid 
is quick to prototype, easy to reason about, and still visually appealing — 
it sits in the sweet spot between a text-based world (no spatial intuition) 
and a 3D scene (unnecessary complexity that shifts focus away from the harness).

The world consists of five named rooms — Hallway, Library, Vault, Garden, 
and Cellar — connected by corridors and one locked door. The agent starts in 
the Hallway. The iron key is hidden in the Cellar, two rooms away in the 
opposite direction from the vault. This forces genuine multi-step planning: 
explore, retrieve, navigate back, unlock.

## Observation Format

The observation is the most important design decision in the system. Rtaher than exposing raw grid coordinates or a 2D array, the agent receives a structured semantic observation:

- current_room: The named room the agent is in
- visible: named objects and room names in each adjacent direction
- exits: available directions, with locked door status noted explicitly
- inventory: items the agent is carrying
- goal: the current task in plain English

This mirrors how a real robot's sensor layer works - raw sensor data is processed into meaningful state before being passed to the controller. The agent never touches the grid directly.

Critically, the agent can only see one cell in each direction. This partial observability - a core property of real-world POMDP systems - means the agent cannot see the whole map at once. It must explore to discover objects and routes.

## Action Space

The agent has four actions:

- move(direction) — move one cell north, south, east, or west
- pick_up(item) — pick up a named item in the current or adjacent cell
- use(item, target) — use an inventory item on a world object
- done(reason) — declare the goal complete with a one-sentence explanation

Actions are verb-object pairs expressed as JSON. This maps naturally to how 
LLMs express intent and keeps the action space minimal. The done action is 
particularly important — rather than hardcoding goal completion checks for 
every possible task, the LLM itself decides when the goal is achieved. This 
makes the harness general: changing the goal string in agent.py is enough to 
give the agent an entirely different task.

## Agent Harness

The harness runs a strict perception-action loop:

1. Generate observation from current world state
2. Append observation to conversation history
3. Send full history to Claude via the Anthropic API
4. Parse the returned JSON action
5. Execute action, update world state
6. Repeat

The LLM never accesses world state directly. It only sees what the observation 
function exposes. The conversation history gives the agent episodic memory — 
it remembers what it has tried and what it has found across all previous steps.

This architecture maps directly to a real robotics perception-action loop: 
observation.py is the sensor layer, actions.py is the motor layer, and the 
LLM is the controller. The harness is the interface between them.

## What Worked

The done action as a general termination condition worked extremely well. 
The agent correctly identified goal completion across different task types 
without any hardcoded success conditions. The same harness handled navigation, 
retrieval, and exploration goals without modification.

Partial observability made the agent's behaviour genuinely interesting. 
Because it cannot see the whole map, every run produces slightly different 
exploration paths — the agent makes real decisions under uncertainty.

## What Didn't

The agent occasionally loops in large open rooms when it has no visible 
objects to orient toward. This is a known limitation of partial observability 
without a visited-cell memory. A lightweight exploration log would fix this 
but was deliberately excluded to keep the system simple.

Haiku produced more invalid JSON and looped more than Opus or Sonnet. 
Smarter models complete the task in fewer steps, which is both faster and 
cheaper despite the higher per-token cost.

## Architecture Overview

world.py        — grid definition, agent state, door state, reset function  
observation.py  — sensor layer, converts world state to semantic observation  
actions.py      — motor layer, executes agent decisions on world state  
agent.py        — harness loop, LLM integration, goal management  
visualizer_web.py — Flask server, live browser visualisation of agent state