# Formal Assumptions, Limitations, and Causality Framework

## 1. Core Methodological Assumptions
* **Data Fidelity Baseline:** We assume that historical spot pricing data accurately reflects finalized international transactional benchmarks without systemic tracking errors or post-close settlements.
* **Prior Parameter Scope:** In our upcoming Bayesian infrastructure, change-point parameters ($\tau$) rely on a discrete uniform distribution baseline assumption, implying equal initial likelihood across all business days.

## 2. Definitive Analytical Limitations
* **Univariate Factor Omission:** The model isolates price behavior natively. It excludes continuous covariate features like the US Dollar Strength Index (DXY), global inventory shifts, or industrial capital expenditures.
* **Temporal Lag Delay:** Market pricing adjustments can lead or lag real-world dates depending on strategic reserves deployment or speculative pricing expectations before an event occurs.

## 3. The Causality Guardrail (Correlation vs. Causation)
> **Critical Analytical Caveat:** Isolating a statistical structural change point ($\tau$) that maps to the timeline of a geopolitical event signifies **correlation in time**, not definitive **causal proof**. 

In global economics, proving direct *causal impact* requires controlling for all concurrent global confounders. A sharp price drop during an event might be exacerbated by simultaneous shipping container shortages or currency valuations. Our methodology tags temporal alignment as an **empirical, structural hypothesis**, not an isolated causal proof.