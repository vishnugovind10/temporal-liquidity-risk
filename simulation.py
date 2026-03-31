from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from config import (
    COLLATERAL,
    LIQUIDITY,
    N_AGENTS,
    N_BUCKETS,
    N_RUNS,
    RESULTS_DIR,
    REUSE_MAX,
    REUSE_MIN,
    REUSE_POINTS,
    SEED,
    SHOCK,
    SYNC_POINTS,
    TIME_REUSE,
)


def required_liquidity(reuse_depth):
    return COLLATERAL * reuse_depth * SHOCK


def threshold_reuse():
    return LIQUIDITY / (COLLATERAL * SHOCK)


def simulate_peak_demand(sync, total_demand, rng):
    weights = rng.dirichlet(np.ones(N_AGENTS)) * total_demand
    random_times = rng.uniform(0, N_BUCKETS - 1, size=N_AGENTS)
    center_time = 0.5 * (N_BUCKETS - 1)
    times = np.rint((1.0 - sync) * random_times + sync * center_time).astype(int)
    profile = np.zeros(N_BUCKETS)
    np.add.at(profile, times, weights)
    return profile.max()


def sync_curve(sync_grid, total_demand):
    rng = np.random.default_rng(SEED)
    peaks = []
    for sync in sync_grid:
        samples = [simulate_peak_demand(sync, total_demand, rng) for _ in range(N_RUNS)]
        peaks.append(np.mean(samples))
    return np.array(peaks)


def style_axes(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(alpha=0.2)


def make_threshold_plot(reuse_grid, required, out_path):
    r_star = threshold_reuse()
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(reuse_grid, required, color="#1f77b4", linewidth=2.5, label="Required liquidity")
    ax.axhline(LIQUIDITY, color="#111111", linestyle="--", linewidth=1.5, label="Available liquidity")
    ax.axvline(r_star, color="#d62728", linestyle=":", linewidth=1.5)
    ax.fill_between(
        reuse_grid,
        LIQUIDITY,
        required,
        where=required > LIQUIDITY,
        color="#d62728",
        alpha=0.15,
    )
    ax.set_xlabel("Collateral reuse depth (R)")
    ax.set_ylabel("Liquidity")
    ax.set_title("Reuse pushes required liquidity through a hard threshold")
    ax.text(r_star + 0.08, LIQUIDITY + 1.5, f"threshold R = {r_star:.2f}", color="#d62728")
    ax.legend(frameon=False)
    style_axes(ax)
    fig.tight_layout()
    fig.savefig(out_path, dpi=180)
    plt.close(fig)


def make_sync_plot(sync_grid, peaks, out_path):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(sync_grid, peaks, color="#2a9d8f", linewidth=2.5, label="Peak demand")
    ax.axhline(LIQUIDITY, color="#111111", linestyle="--", linewidth=1.5, label="Available liquidity")
    ax.fill_between(sync_grid, LIQUIDITY, peaks, where=peaks > LIQUIDITY, color="#d62728", alpha=0.15)
    ax.set_xlabel("Synchronisation factor")
    ax.set_ylabel("Peak liquidity demand")
    ax.set_title(f"Clustering turns the same demand into a settlement failure (R = {TIME_REUSE:.1f})")
    ax.legend(frameon=False)
    style_axes(ax)
    fig.tight_layout()
    fig.savefig(out_path, dpi=180)
    plt.close(fig)


def main():
    RESULTS_DIR.mkdir(exist_ok=True)
    reuse_grid = np.linspace(REUSE_MIN, REUSE_MAX, REUSE_POINTS)
    required = required_liquidity(reuse_grid)
    sync_grid = np.linspace(0.0, 1.0, SYNC_POINTS)
    total_demand = required_liquidity(TIME_REUSE)
    peaks = sync_curve(sync_grid, total_demand)

    make_threshold_plot(reuse_grid, required, RESULTS_DIR / "threshold_plot.png")
    make_sync_plot(sync_grid, peaks, RESULTS_DIR / "sync_plot.png")

    status = "FAIL" if total_demand > LIQUIDITY else "OK"
    print(f"threshold reuse depth: {threshold_reuse():.2f}")
    print(f"time-model total demand at R={TIME_REUSE:.1f}: {total_demand:.2f} -> {status}")
    print(f"plots saved to {Path(RESULTS_DIR).resolve()}")


if __name__ == "__main__":
    main()
