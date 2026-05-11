# W = wall
# . = floor
# L = library
# H = hallway
# V = vault
# G = garden
# C = cellar
# K = key
# D = locked door
# A = agent start

GRID = [
    ['W','W','W','W','W','W','W','W','W','W','W','W'],
    ['W','L','L','L','W','H','H','H','W','W','W','W'],
    ['W','L','L','L','W','H','H','H','W','V','V','W'],
    ['W','L','L','L','.','H','A','H','D','V','V','W'],
    ['W','L','L','L','W','H','H','H','W','V','V','W'],
    ['W','W','W','W','W','H','H','H','W','W','W','W'],
    ['W','W','W','W','W','G','G','G','W','W','W','W'],
    ['W','W','W','W','W','G','G','G','W','W','W','W'],
    ['W','W','W','W','W','C','C','C','W','W','W','W'],
    ['W','W','W','W','W','C','K','C','W','W','W','W'],
    ['W','W','W','W','W','C','C','C','W','W','W','W'],
    ['W','W','W','W','W','W','W','W','W','W','W','W'],
]

agent = {
    "pos": [3, 6],
    "inventory": [],
}

doors = {
    (3, 8): {"locked": True, "requires": "iron_key"}
}

def reset_world():
    global agent, doors
    agent['pos'] = [3, 6]
    agent['inventory'] = []
    doors[(3, 8)]['locked'] = True
    GRID[9][6] = 'K'
    