import json
import anthropic
from visualizer_web import start_visualizer, update_state
from dotenv import load_dotenv
import os
load_dotenv()
from world import agent, GRID, reset_world
from observation import get_observation
from actions import execute_action

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

GOAL = "Find the key and unlock the door." 
""

SYSTEM_PROMPT = """You are an agent navigating a grid world. At each step you receive an observation and must choose one action.

You must respond with valid JSON only, no other text. No explanation and no reasoning. 
Format:
{"action": "move", "args": {"direction": "north/south/east/west"}}
{"action": "pick_up", "args": {"item": "iron_key"}}
{"action": "use", "args": {"item": "iron_key", "target": "door"}}
{"action": "done", "args": {"reason": "explanation of why goal is complete"}}

When you have completed the goal, output the done action with a reason.

Rules:
- You can only move to adjacent cells
- Pick up items when you are next to them
- Use the iron_key when standing next to a locked door
- Explore to find items you cannot yet see
- Always move toward your goal
"""

def run_agent(max_steps=100):
    history = []
    # before the loop
    start_visualizer()
    print("Open http://localhost:5050 in your browser")
    import time; time.sleep(1)  # give server a second to start
    update_state(GRID, agent["pos"], agent["inventory"], 0, "Agent starting...", GOAL)
    for step in range(max_steps):

        obs = get_observation(agent["pos"], agent["inventory"], GOAL)
        print(f"\n--- Step {step+1} ---")
        print(f"Room: {obs['current_room']}")
        print(f"Visible: {obs['visible']}")
        print(f"Exits: {obs['exits']}")
        print(f"Inventory: {obs['inventory']}")

        history.append({
            "role": "user",
            "content": json.dumps(obs)
        })
        response = client.messages.create(
            model="claude-opus-4-5",
            max_tokens=200,
            system=SYSTEM_PROMPT,
            messages=history
        ) 

        raw = response.content[0].text.strip()
        print(f"Agent action: {raw}")

        try:
            action = json.loads(raw)
        except json.JSONDecodeError:
            print("Invalid JSON from agent, skipping.")
            continue

        history.append({
            "role": "assistant",
            "content": raw
        })

        agent_state, result = execute_action(agent, action)
        print(f"Result: {result}")

        update_state(GRID, agent["pos"], agent["inventory"], step+1, result, GOAL)


        if result.startswith("DONE:"):
            print(f"\nGoal ACHIEVED - {result}")
            update_state(GRID, agent["pos"], agent["inventory"], step+1, result, GOAL, done=True)
            break

        if step == max_steps - 1:
            print("\nMax steps reached.")
        
if __name__ == "__main__":
    reset_world()
    run_agent()