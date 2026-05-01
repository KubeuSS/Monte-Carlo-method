"""
Monte Carlo estimation of π.
"""
import random
import math
from typing import Optional
 
 
def monte_carlo_pi(n_samples: int = 10_000, seed = 11):
    """
    Args:
        n_samples: Number of random points to generate.
                   More points → better accuracy (error ∝ 1/√n).
        seed:      Optional random seed for reproducibility.
 
    Returns:
        Estimated value of π.
 
    Raises:
        ValueError: If n_samples is not a positive integer.
    """
    if n_samples <= 0:
        raise ValueError(f"n_samples must be positive, got {n_samples}")
 
    if seed is not None:
        random.seed(seed)
 
    inside = sum(
        1
        for _ in range(n_samples)
        if random.uniform(-1, 1) ** 2 + random.uniform(-1, 1) ** 2 <= 1
    )
 
    return 4 * inside / n_samples
 
 
def run_convergence_demo(steps: list[int] | None = None):
    """Print a table showing how accuracy improves with more samples."""
    if steps is None:
        steps = [100, 1_000, 10_000, 100_000, 1_000_000]
 
    print(f"{'Samples':>12}  {'Estimated π':>12}  {'Error':>10}")
    print("-" * 43)
    for n in steps:
        estimate = monte_carlo_pi(n)
        error = abs(estimate - math.pi)
        print(f"{n:>12,}  {estimate:>12.6f}  {error:>10.6f}")
 
 
if __name__ == "__main__":
    run_convergence_demo()
 
