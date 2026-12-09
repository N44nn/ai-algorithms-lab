# AI Algorithms Lab

Python implementations of classic search, game-playing, planning, logic and fuzzy-reasoning algorithms, written for the *Principles of Artificial Intelligence* lab (B.Tech AI & Data Science, Rajalakshmi Engineering College).

Each file runs on its own with a small built-in example.

| File | Algorithm | Example it solves |
|---|---|---|
| `a_star.py` | A* search (Manhattan heuristic) | Shortest path on a grid with obstacles |
| `dfs.py` | Depth-first search | Route between two points in a warehouse graph |
| `eight_queens.py` | Backtracking | All 92 solutions of the 8-Queens puzzle |
| `minimax.py` | Minimax | Best next move in tic-tac-toe |
| `blocks_world.py` | Goal-stack style planning | Restacking blocks so that only clear blocks are moved |
| `forward_chaining.py` | Forward chaining | Inferring a diagnosis from symptoms |
| `backward_chaining.py` | Backward chaining | Checking a diagnosis goal against known facts |
| `unification_resolution.py` | Unification + resolution | Proving *Mortal(John)* from *Human(x) → Mortal(x)* |
| `fuzzy_logic.py` | Fuzzy inference (scikit-fuzzy) | Rating performance from experience and success rate |

## Run

```bash
python a_star.py
python eight_queens.py
# ...any file
```

Only `fuzzy_logic.py` needs extra packages:
```bash
pip install -r requirements.txt
```
