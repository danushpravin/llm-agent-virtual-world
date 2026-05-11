from world import GRID, doors

def move(agent, direction):
    row, col = agent["pos"]
    deltas = {
        "north": (-1, 0),
        "south": (1, 0),
        "east": (0, 1),
        "west": (0, -1)
    }

    if direction not in deltas:
        return agent, f"Unknown direction: {direction}"
    
    dr, dc = deltas[direction]
    new_row, new_col = row + dr, col + dc

    # check bounds
    if not (0 <= new_row < len(GRID) and 0 <= new_col < len(GRID[0])):
        return agent, "Can't move that way, out of bounds."
    
    target = GRID[new_row][new_col]

    # check wall
    if target == 'W':
        return agent, "There's a wall in the way."
    
    # check locked door
    door = doors.get((new_row, new_col))
    if door and door["locked"]:
        return agent, "The door is locked. You need the iron_key."
    
    # move is valid
    agent["pos"] = [new_row, new_col]
    return agent, f"Moved {direction}."

def pick_up(agent, target):
    row, col = agent["pos"]
    item_map ={
        "iron_key": "K"

    }

    grid_symbol = item_map.get(target)
    if not grid_symbol:
        return agent, f"Don't know what {target} is."

    for dr, dc in [(0,0),(-1,0), (1,0), (0,1), (0,-1)]:
        r, c = row +dr, col + dc
        if 0 <= r < len(GRID) and 0 <= c < len(GRID[0]):
            if GRID[r][c] == grid_symbol:
                GRID[r][c] = '.' # remove key from grid
                agent["inventory"].append(target)
                return agent, f"Picked up the {target}"
            
    return agent, f"Can't find {target} nearby."

def use_item(agent, item, target):
    if item not in agent["inventory"]:
        return agent, f"You don't have {item}."
    
    if item == "iron_key" and target == "door":
        row, col = agent["pos"]
        for dr, dc in [(-1,0),(1,0),(0,1),(0,-1)]:
            r, c = row + dr, col + dc
            door = doors.get((r, c))
            if door and door["locked"]:
                doors[(r, c)]["locked"] = False
                return agent, "Used iron_key on the door. It unlocks with a click."

        return agent, "No locked door nearby to use key on."
    
    return agent, f"Can't use {item} on {target}."

def execute_action(agent, action):
    act = action.get("action")
    args = action.get("args", {})

    if act == "move":
        return move(agent, args.get("direction", ""))
    elif act == "pick_up":
        return pick_up(agent, args.get("item", ""))
    elif act == "use":
        return use_item(agent, args.get("item", ""), args.get("target", ""))
    elif act == "done":
        return agent, f"DONE: {args.get('reason', 'goal complete')}"
    else:
        return agent, f"Unknown action: {act}"


if __name__ == "__main__":
    from world import agent
    agent, result = execute_action(agent, {"action": "move", "args": {"direction": "south"}})
    print(result, agent["pos"])
