## Intro
Hello! My name is Kevan and this is my repository for the coding parts of my research conducted over the summer of 2026. This research was sponsored by the NSA and conducted through the University of Alabama at Huntsville, and primarily focuses on the Threshold Protocol Game (TPG), a game in graph theory that simulates social behaviors through undirected graphs.

## TPG Simulator
Linked below is a demonstration on how the game works!

**[Try a live demo](https://KevanWang05.github.io/GraphTheory-Summer26/tpg_demo_app/docs/)** — no install needed. The simulation (`tpg.py`) runs in your browser.

## Rules for TPG

The TPG operates on a network of nodes. Every node is in state **A** or state **B**. All nodes update simultaneously at the end of each turn. 

- A node looks at its neighbours. It becomes (or stays) **B** if the fraction of its neighbours in B is **at least q**. Otherwise, it becomes (or stays) **A**.
- Equivalently, it is **A** when the fraction of A-neighbours is strictly greater than `p = 1 − q`.
- A node with no neighbours never changes.

I like to think of the nodes as college students making up a university, and edges representing connections between the people. Then in this analogy, states **A** and **B** could represent some kinds of social behavior, such as whether or not the person drinks. Then as time goes on, people influence their friends and eventually there's some end-state behavior. 

# Details on the simulator
 - The comparison uses exact rational arithmetic (`fractions.Fraction`), so thresholds like `1/3` are handled without floating-point error. 
 - The simulator stops automatically when it reaches a **fixed point** (nothing changes) or a **2-period cycle** (the system flips between two configurations).
 - It is conjectured by Dr. Fedrigo and Dr. Zhang (my project mentor) in their paper, *End Behavior of the Threshold Protocol Game on Complete and Bipartite Graphs (2024)* that no other end behavior than **fixed point** (1-period cycle) or a **2-period cycle** exist

## How to use it
In the demo, the left panel is the graph builder and the right panel runs the simulation.

1. **Build a graph** with the tools on the left:
   - **Cursor** – drag nodes around; click a node to add or remove its neighbours by ID
   - **Node** – click the canvas to place nodes
   - **Edge** – click two nodes to connect them
   - **Path** – click repeatedly to lay down a chain of connected nodes (Esc to finish)
   - **Set Initial B** – click nodes to toggle them between A (white) and B (black); you can also click the chips in the right panel
2. **Set q** as a decimal (`0.5`) or a fraction (`1/3`).
3. Click **Run simulation**, then **Step →** one turn at a time or **Play** to animate. The speed slider controls the interval (100 ms – 2 s).
4. Click **← Back to builder** to edit the graph and try again.

White nodes are in state A; black nodes are in state B.
