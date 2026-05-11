from world import GRID, agent, doors

ROOM_NAMES = {
    'L': 'Library',
    'H': 'Hallway',
    'A': 'Hallway', # Agent start is still hallway
    'V': 'Vault',
    'G': 'Garden',
    'C': 'Cellar',
    'K': 'Cellar',
    'T': 'Vault',
    '.': 'Floor'    # The cell becomes floor if it had an item and was picked up
}

def get_current_room(pos):
    cell = GRID[pos[0]][pos[1]]
    return ROOM_NAMES.get(cell, 'Unknown')

def get_visible_objects(pos):
    objects = []
    row, col = pos

    for dr, dc, direction in [(-1,0,'north'),(1,0,'south'),(0,1,'east'),(0,-1,'west')]:
        r, c = row + dr, col + dc
        if 0 <= r < len(GRID) and 0 <= c < len(GRID[0]):
            cell = GRID[r][c]
            if cell == 'K':
                objects.append(f"iron_key to the {direction}")
            elif cell == 'D':
                door = doors.get((r, c))
                if door:
                    state = "locked" if door["locked"] else "unlocked"
                    objects.append(f"{state} door to the {direction}")
            elif cell in ROOM_NAMES:
                objects.append(f"{ROOM_NAMES[cell]} to the {direction}")
            elif cell == "W":
                objects.append(f"wall to the {direction}")
    
    return objects if objects else ["nothing nearby"]

def get_available_exits(pos):
    exits = []
    row, col, = pos

    for dr, dc, direction in [(-1,0,'north'),(1,0,'south'),(0,1,'east'),(0,-1,'west')]:
        r, c = row + dr, col + dc
        if 0 <= r < len(GRID) and 0 <= c < len(GRID[0]):
            cell = GRID[r][c]
            if cell not in ['W', 'K']:
                door = doors.get((r,c))
                if door and door["locked"]:
                    exits.append(f"{direction} (blocked - locked door)")
                else:
                    exits.append(direction)
    return exits

def get_observation(pos, inventory, goal):
    return {
        "current_room": get_current_room(pos),
        "position":pos,
        "visible": get_visible_objects(pos),
        "exits": get_available_exits(pos),
        "inventory": inventory if inventory else ["empty"],
        "goal": goal
    }

if __name__ == "__main__":
    import json
    obs = get_observation(agent["pos"], agent["inventory"], "Find the iron key and unlock the vault door")
    print(json.dumps(obs, indent=2))