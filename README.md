# LLM Agent in a Virtual World

A system that places a Claude-powered agent into a 2D grid world where it 
perceives its environment, reasons about its goal, and takes actions to 
complete tasks — autonomously.

## Demo

[![Watch the demo](https://img.youtube.com/vi/A5N_OcC1gnc/0.jpg)](https://youtube.com/shorts/A5N_OcC1gnc)

## How it works

The agent runs a perception-action loop:
1. Observes its current state — room, visible objects, exits, inventory
2. Sends the observation to Claude via the Anthropic API
3. Claude reasons and returns a JSON action
4. The action is executed on the world
5. Repeat until the goal is achieved

The world is a 2D grid with five rooms — Hallway, Library, Vault, Garden, 
and Cellar. The agent starts in the Hallway. An iron key is hidden in the 
Cellar. The vault door is locked. The agent must explore, find the key, 
and unlock the door.

## Setup

1. Clone the repo

2. Install dependencies
   pip install anthropic flask python-dotenv

3. Create a .env file in the root directory
   ANTHROPIC_API_KEY=your-key-here

4. Run the agent
   python agent.py

5. Open http://localhost:5050 in your browser and watch the agent play

## Example Input

The agent receives a goal in plain English in the agent.py file:
GOAL = "Find the iron key and unlock the vault door"

The full observation log from a successful run is in `example_output.txt`.

## Trying different goals

Change the GOAL variable at the top of agent.py:

   "Find the iron key and unlock the vault door"
   "Go to the Library and describe what you find"
   "Explore every room and map the world"

The harness works for any goal — the agent decides when it's done.

## Project structure

world.py          — grid definition and world state  
observation.py    — converts world state into agent observations  
actions.py        — executes agent actions on the world  
agent.py          — main harness loop and LLM integration  
visualizer_web.py — live browser visualisation via Flask  
example_output.txt — terminal log from a successful run  
DESIGN.md         — design decisions and architecture notes
