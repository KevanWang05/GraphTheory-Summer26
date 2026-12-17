"""
bridge.py -- the browser-side replacement for app.py.

In the Flask version, index.html talks to app.py over HTTP (POST /init, POST /step).
In the GitHub Pages demo there is no server, so index.html loads this module into
Pyodide (Python compiled to WebAssembly) and calls handle() directly.

The logic below mirrors app.py exactly; only the transport changed. tpg.py is used
unmodified.
"""
import json
from fractions import Fraction

import networkx as nx
from tpg import TPG

# Simulation state. In the browser each visitor has their own copy of this module,
# so (unlike the Flask version) visitors can never see each other's games.
_sim = None
_turn = 0
_history = []


def _init(data):
    global _sim, _turn, _history
    q_raw = data.get("q", "0.5")
    nodes = data.get("nodes", [])
    edges = data.get("edges", [])
    initial_b = [int(n) for n in data.get("initial_b", [])]

    try:
        q = Fraction(q_raw).limit_denominator(10**9)
        if not (0 <= q <= 1):
            return {"error": "q must be between 0 and 1"}
    except (ValueError, ZeroDivisionError):
        return {"error": f"Invalid q value: '{q_raw}'. Use a decimal (0.5) or fraction (1/3)."}

    G = nx.Graph()
    G.add_nodes_from(nodes)
    G.add_edges_from(edges)

    _sim = TPG(G, initial_b, q)
    _turn = 0
    _history = [_sim.get_system_snapshot()]

    return {"turn": _turn, "equilibrium": None, "q_display": str(q), **_sim.get_graph_data()}


def _step():
    global _turn
    if _sim is None:
        return {"error": "Simulation not initialized"}

    prev = _sim.get_system_snapshot()
    _sim.play_turn()
    _turn += 1
    current = _sim.get_system_snapshot()

    equilibrium = None
    if current == prev:
        equilibrium = "fixed"
    elif len(_history) >= 2 and current == _history[-2]:
        equilibrium = "cycle"

    _history.append(current)
    return {"turn": _turn, "equilibrium": equilibrium, **_sim.get_graph_data()}


def handle(action, payload_json=""):
    """Entry point called from JavaScript. Takes and returns JSON strings.

    Validation problems come back as {"error": "..."} (the same messages app.py
    returned with HTTP 400); index.html turns those into exceptions.
    """
    data = json.loads(payload_json) if payload_json else {}
    if action == "init":
        result = _init(data)
    elif action == "step":
        result = _step()
    else:
        result = {"error": f"Unknown action: {action}"}
    return json.dumps(result)
