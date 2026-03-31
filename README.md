# Temporal Liquidity Risk in Tokenised Settlement Systems

This repository demonstrates a simple failure mode in tokenised settlement systems: settlement can fail even when collateral is sufficient because liquidity demand arrives at the same time.
It is a minimal, reusable model for illustrating structure, not a realistic market simulator.

## Key Insight

**This is a time-driven failure, not a balance-driven failure.**

Enough collateral does not guarantee smooth settlement. If obligations are stacked on the same collateral and the resulting liquidity calls arrive together, the system can hit a hard settlement constraint.

## Minimal Model

```text
required_liquidity = C x R x shock
```

Where:

- `C` is total collateral
- `R` is collateral reuse depth
- `shock` is the size of the price move
- `L` is available central bank liquidity

If `required_liquidity > L`, settlement fails.

In plain terms: deeper collateral reuse makes the system look more efficient, but it also increases the liquidity that must be mobilised when prices move.

## What This Repo Shows

- Increasing reuse raises required liquidity
- Synchronisation concentrates demand into the same settlement window
- Beyond a threshold, settlement shifts from stable to failed very quickly

The second point matters because the same liquidity buffer can be reused across time if demand is staggered. When demand is synchronised, that reuse disappears.

## Visual Results

### 1. Reuse Threshold

![Reuse threshold](results/threshold_plot.png)

### 2. Synchronisation and Peak Demand

![Synchronisation and peak demand](results/sync_plot.png)

## Why It Matters

This framing is useful for thinking about:

- atomic settlement, where cash and assets must settle together
- collateral reuse, where the same collateral supports multiple obligations
- wholesale DLT systems, where efficiency gains can increase timing sensitivity

The point is not that tokenised systems are uniquely fragile. The point is that faster and tighter settlement architectures can convert a manageable funding need into a concentrated liquidity event.

## How to Run

```bash
pip install numpy matplotlib
python simulation.py
```

This will regenerate the plots in `results/`.

## Extension Ideas

- add stochastic shocks instead of a single fixed shock size
- simulate multiple settlement networks with overlapping collateral chains
- replace toy parameters with real settlement timing or margin data
