# Intro
Hello! My name is Kevan and this is my repository for the coding parts of my research conducted over the summer of 2026. This research was sponsored by the NSA and conducted through the University of Alabama at Huntsville, and primarily focuses on the Threshold Protocol Game (TPG), a game in graph theory that simulates social behaviors through undirected graphs.

# TPG Simulator

Linked below is a demonstration on how the game works!

**[Try a live demo](https://KevanWang05.github.io/GraphTheory-Summer26/tpg_demo_app/docs/)** — no install needed. The simulation (`tpg.py`) runs as Python in your browser.

<!-- Add a screenshot or GIF here, e.g.  ![TPG Simulator](docs/screenshot.png)  -->

## The game

Every node is in state **A** or state **B**. All nodes update at the same time each turn:

- A node looks at its neighbours. It becomes (or stays) **B** if the fraction of its neighbours in B is **at least q**; otherwise it becomes (or stays) **A**.
- Equivalently, it is **A** when the fraction of A-neighbours is strictly greater than `p = 1 − q`.
- A node with no neighbours never changes.

The comparison uses exact rational arithmetic (`fractions.Fraction`), so thresholds like `1/3` are handled without floating-point error. The simulator stops automatically when it reaches a **fixed point** (nothing changes) or a **2-period cycle** (the system flips between two configurations).

## How to use it

In the demo, the left panel is the graph builder and the right panel runs the simulation.

1. **Build a graph** with the tools on the left:
   - **Cursor** – drag nodes around; click a node to add or remove its neighbours by ID
   - **Node** – click the canvas to place nodes
   - **Edge** – click two nodes to connect them
   - **Path** – click repeatedly to lay down a chain of connected nodes (Esc to finish)
   - **Set Initial B** – click nodes to toggle them between A (white) and B (black); you can also click the chips in the right panel
2. **Set q** as a decimal (`0.5`) or a fraction (`1/3`).
3. Click **Run simulation**, then **Step →** one turn at a time or **▶ Play** to animate. The speed slider controls the interval (100 ms – 2 s).
4. Click **← Back to builder** to edit the graph and try again.

White nodes are in state A; black nodes are in state B.

## Run it locally

**Flask version** (original app, Python runs on a local server):

```bash
pip install -r requirements.txt
python app.py
```

Then open **http://127.0.0.1:5000**.

**Static demo version** (what GitHub Pages serves; Python runs in the browser):

```bash
cd docs
python -m http.server 8000
```

Then open **http://localhost:8000**. (Opening `docs/index.html` directly from disk won't work because the page fetches the Python files.)

## How the live demo works

GitHub Pages can only host static files, so the demo replaces the Flask server with [Pyodide](https://pyodide.org) (Python compiled to WebAssembly):

- `docs/index.html` is the same UI as `static/index.html`, except that its two `fetch` calls go to Python in the browser instead of a server.
- `docs/bridge.py` replaces the `/init` and `/step` routes of `app.py`. The logic is identical.
- `docs/tpg.py` is an unmodified copy of `tpg.py`.
- `docs/wheels/` holds the pure-Python `networkx` wheel, bundled so the page doesn't have to download numpy and matplotlib as well.

The first visit downloads up to roughly 12 MB (Pyodide plus networkx, less once compressed); after that the browser caches it. Each visitor gets their own simulation.

**If you change `tpg.py`, copy it into the demo:**

```bash
cp tpg.py docs/tpg.py
```

If you change `app.py`'s logic, mirror the change in `docs/bridge.py`.

## File structure

```
tpg-app/
├── app.py                 # Flask server & API endpoints
├── tpg.py                 # TPG simulation class
├── requirements.txt
├── README.md
├── static/
│   └── index.html         # UI for the Flask version (HTML, CSS and JS in one file)
└── docs/                  # Static demo, served by GitHub Pages
    ├── index.html         # Same UI, wired to Pyodide
    ├── bridge.py          # Browser-side replacement for app.py
    ├── tpg.py             # Copy of ../tpg.py
    └── wheels/
        └── networkx-3.4.2-py3-none-any.whl
```

## API (Flask version)

| Method | Path | Body | Description |
|--------|------|------|-------------|
| POST | `/init` | `nodes`, `edges`, `q`, `initial_b` | Build the graph and start a simulation. `q` may be a decimal or fraction string. |
| POST | `/step` | – | Advance one turn. Returns node states, A/B counts, and `equilibrium` (`null`, `"fixed"` or `"cycle"`). |

