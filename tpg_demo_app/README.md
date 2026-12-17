## Details on the simulator
 - The comparison uses exact rational arithmetic (`fractions.Fraction`), so thresholds like `1/3` are handled without floating-point error. 
 - The simulator stops automatically when it reaches a **fixed point** (nothing changes) or a **2-period cycle** (the system flips between two configurations).
 - It is conjectured by Dr. Fedrigo and Dr. Zhang (my project mentor) in their paper, *End Behavior of the Threshold Protocol Game on Complete and Bipartite Graphs (2024)* that no other end behavior than **fixed point** (1-period cycle) or a **2-period cycle** exist

## Running it locally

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

