# 0/1 Knapsack Problem — Algorithm Analysis

Pure-Python implementation and experimental comparison of four algorithmic paradigms for the **0/1 Knapsack Problem**, evaluated on uncorrelated and strongly correlated ($v_i = w_i + 10$) datasets as well as a real-world cabin baggage selection scenario.

## Implemented Approaches

All five solvers are implemented from scratch in `knapsack.py` without external optimization libraries:

- **Brute Force** (`brute_force`) — Exhaustive subset search, $\Theta(2^n)$ time, $\Theta(n)$ space, optimal ($n \le 25$).
- **Greedy** (`greedy`) — Sorts by value-to-weight ratio ($v_i / w_i$), $\Theta(n \log n)$ time, $\Theta(n)$ space, heuristic (not guaranteed optimal).
- **Backtracking with Pruning** (`backtracking`) — Branch-and-bound using the fractional knapsack upper bound, $O(2^n)$ worst-case time, $\Theta(n)$ space, optimal ($n \le 50$).
- **Dynamic Programming — Top-Down** (`dp_memoization`) — Recursive memoization, $O(nW)$ time, $\Theta(nW)$ space, optimal.
- **Dynamic Programming — Bottom-Up** (`dp_tabulation`) — Iterative 2D table with solution reconstruction, $\Theta(nW)$ time, $\Theta(nW)$ space, optimal.

## Project Structure

```text
knapsack-analysis/
├── knapsack.py       # Item model, dataset generator, and 5 solvers
├── testler.py        # Greedy counterexample + 100 randomized tests (n <= 20)
├── uygulama.py       # 32-item Cabin Baggage problem (8.0 kg): DP vs. Greedy
├── deneyler.py       # 5-repeat benchmarks, complexity ratios, and time–n plots
└── results/          # Generated CSV, Markdown, HTML tables, and PNG charts
```

## Usage

Requires Python 3.10+ (`matplotlib` is only needed for plotting in `deneyler.py`):

```bash
pip install matplotlib

python testler.py     # Run automated correctness tests
python uygulama.py    # Run the 32-item cabin baggage comparison
python deneyler.py    # Run full benchmarks and regenerate tables & plots
```

## Key Findings

- **Correctness:** Backtracking and both DP variants matched brute force on **100/100** randomized instances ($n \le 20$) across both uncorrelated and strongly correlated inputs.
- **Runtime & Data Sensitivity:** Brute force becomes impractical beyond $n \approx 27\text{–}30$ (~4.3 s at $n = 25$). On $n = 1000, W = 10000$, bottom-up DP (~0.64 s) ran ~4.3× faster than top-down memoization (~2.75 s). Backtracking slowed down ~140× on strongly correlated inputs at $n = 50$ due to weaker fractional upper bounds.
- **Real-World Application (32 items, 8.0 kg):** Optimal DP achieved **3820** utility (`8.0/8.0 kg`), outperforming Greedy at **3735** (`7.8/8.0 kg`, `2.23%` deviation).
