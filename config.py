from pathlib import Path

ROOT = Path(__file__).parent
RESULTS_DIR = ROOT / "results"

# Static balance-sheet view.
COLLATERAL = 100.0
LIQUIDITY = 50.0
SHOCK = 0.15
REUSE_MIN = 0.0
REUSE_MAX = 6.0
REUSE_POINTS = 121

# Time-bucketed settlement view.
TIME_REUSE = 6.0
N_AGENTS = 80
N_BUCKETS = 24
SYNC_POINTS = 21
N_RUNS = 400
SEED = 7
