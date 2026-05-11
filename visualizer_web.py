from flask import Flask, jsonify
from world import GRID, agent
import threading

app = Flask(__name__)

game_state = {
    "grid": [],
    "agent_pos": [0, 0],
    "inventory": [],
    "step": 0,
    "result": "",
    "goal": "",
    "done": False
}

def update_state(grid, agent_pos, inventory, step, result, goal, done=False):
    game_state["grid"] = [row[:] for row in grid]
    game_state["agent_pos"] = agent_pos
    game_state["inventory"] = inventory
    game_state["step"] = step
    game_state["result"] = result
    game_state["goal"] = goal
    game_state["done"] = done

@app.route("/")
def index():
    return """
<!DOCTYPE html>
<html>
<head>
    <title>LLM Agent</title>
    <style>
        body { background: #111; color: #eee; font-family: monospace; padding: 20px; }
        h2 { color: #0dd; margin-bottom: 4px; }
        #grid { display: inline-block; margin: 16px 0; border: 1px solid #333; }
        .row { display: flex; }
        .cell {
            width: 48px; height: 48px;
            display: flex; align-items: center; justify-content: center;
            font-size: 13px; font-weight: bold; border: 1px solid #1a1a1a;
        }
        .W { background: #1a1a1a; }
        .H { background: #2a4a8a; }
        .L { background: #5a2a8a; }
        .V { background: #7a6a1a; }
        .T { background: #997700; color: #000; }
        .G { background: #1a5a1a; }
        .C { background: #5a1a1a; }
        .K { background: #cc9900; color: #000; }
        .D { background: #8a1a1a; color: #ff4444; }
        .dot { background: #2a4a8a; }
        .AGENT { background: #00cccc; color: #000; }
        #status { margin-top: 8px; }
        .label { color: #888; font-size: 12px; }
        .value { color: #eee; font-size: 14px; margin-bottom: 8px; }
        .done { color: #44ff44; font-size: 16px; font-weight: bold; }
        .result { color: #aaa; font-size: 12px; }
    </style>
</head>
<body>
    <h2>LLM Agent — Grid World</h2>
    <div id="grid"></div>
    <div id="status"></div>
<script>
const LABELS = {W:'',H:'H',L:'L',V:'V',G:'G',C:'C',K:'🔑',D:'🚪',T:'💰','.':''};
async function poll() {
    const res = await fetch('/state');
    const s = await res.json();

    const grid = document.getElementById('grid');
    grid.innerHTML = '';
    s.grid.forEach((row, r) => {
        const rowDiv = document.createElement('div');
        rowDiv.className = 'row';
        row.forEach((cell, c) => {
            const div = document.createElement('div');
            const isAgent = s.agent_pos[0] === r && s.agent_pos[1] === c;
            div.className = 'cell ' + (isAgent ? 'AGENT' : (cell === '.' ? 'dot' : cell));
            div.textContent = isAgent ? '🤖' : (LABELS[cell] || '');
            rowDiv.appendChild(div);
        });
        grid.appendChild(rowDiv);
    });

    const status = document.getElementById('status');
    status.innerHTML = `
        <div class="label">Goal</div>
        <div class="value">${s.goal}</div>
        <div class="label">Step</div>
        <div class="value">${s.step}</div>
        <div class="label">Inventory</div>
        <div class="value">${s.inventory.length ? s.inventory.join(', ') : 'empty'}</div>
        <div class="label">Last action</div>
        <div class="result">${s.result}</div>
        ${s.done ? '<div class="done">✅ GOAL ACHIEVED</div>' : ''}
    `;

    
}

setInterval(poll, 800);
poll();
</script>
</body>
</html>
"""

@app.route("/state")
def state():
    return jsonify(game_state)

def run_server():
    app.run(port=5050, debug=False, use_reloader=False)

def start_visualizer():
    t = threading.Thread(target=run_server, daemon=True)
    t.start()