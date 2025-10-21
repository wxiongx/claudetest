"""
Latin Hypercube Sampling (LHS) Implementation

This module provides functionality to generate Latin hypercube samples,
which are useful for statistical sampling and design of experiments.
"""

import numpy as np


def latin_hypercube_sampling(n_samples, n_dimensions, bounds=None, seed=None):
    """
    Generate a Latin hypercube sample.

    Latin hypercube sampling is a statistical method for generating a near-random
    sample of parameter values from a multidimensional distribution. It ensures
    that each parameter is sampled uniformly across its range.

    Parameters
    ----------
    n_samples : int
        Number of samples to generate
    n_dimensions : int
        Number of dimensions (variables/parameters)
    bounds : list of tuples, optional
        List of (min, max) tuples for each dimension. If None, uses [0, 1] for all dimensions.
        Example: [(0, 10), (5, 15), (0, 1)] for 3 dimensions
    seed : int, optional
        Random seed for reproducibility

    Returns
    -------
    numpy.ndarray
        Array of shape (n_samples, n_dimensions) containing the Latin hypercube sample

    Examples
    --------
    >>> # Generate 10 samples in 3 dimensions with default [0,1] bounds
    >>> samples = latin_hypercube_sampling(10, 3)
    >>> print(samples.shape)
    (10, 3)

    >>> # Generate 20 samples in 2 dimensions with custom bounds
    >>> bounds = [(0, 100), (-5, 5)]
    >>> samples = latin_hypercube_sampling(20, 2, bounds=bounds)

    >>> # Generate samples with a fixed random seed for reproducibility
    >>> samples = latin_hypercube_sampling(15, 4, seed=42)
    """
    if seed is not None:
        np.random.seed(seed)

    # Initialize bounds if not provided
    if bounds is None:
        bounds = [(0, 1) for _ in range(n_dimensions)]

    # Validate inputs
    if n_samples <= 0:
        raise ValueError("n_samples must be positive")
    if n_dimensions <= 0:
        raise ValueError("n_dimensions must be positive")
    if len(bounds) != n_dimensions:
        raise ValueError(f"bounds must have {n_dimensions} tuples, got {len(bounds)}")

    # Create the Latin hypercube sample
    samples = np.zeros((n_samples, n_dimensions))

    for dim in range(n_dimensions):
        # Divide the range into n_samples equally probable intervals
        intervals = np.arange(n_samples)

        # Randomly permute the intervals
        np.random.shuffle(intervals)

        # Sample randomly within each interval
        random_within_interval = np.random.uniform(0, 1, n_samples)

        # Generate samples in [0, 1] range
        samples[:, dim] = (intervals + random_within_interval) / n_samples

        # Scale to the desired bounds
        lower, upper = bounds[dim]
        samples[:, dim] = lower + samples[:, dim] * (upper - lower)

    return samples


def main():
    """
    Example usage of Latin hypercube sampling.
    """
    print("=" * 60)
    print("Latin Hypercube Sampling Examples")
    print("=" * 60)

    # Example 1: Basic usage with default [0,1] bounds
    print("\nExample 1: 5 samples in 2 dimensions (default [0,1] bounds)")
    print("-" * 60)
    n_samples = 5
    n_dimensions = 2
    samples = latin_hypercube_sampling(n_samples, n_dimensions, seed=42)
    print(f"Shape: {samples.shape}")
    print(f"Samples:\n{samples}")

    # Example 2: Custom bounds
    print("\n\nExample 2: 10 samples in 3 dimensions with custom bounds")
    print("-" * 60)
    n_samples = 10
    n_dimensions = 3
    bounds = [(0, 10), (-5, 5), (100, 200)]
    samples = latin_hypercube_sampling(n_samples, n_dimensions, bounds=bounds, seed=42)
    print(f"Bounds: {bounds}")
    print(f"Shape: {samples.shape}")
    print(f"Samples:\n{samples}")

    # Example 3: Larger sample set
    print("\n\nExample 3: 20 samples in 4 dimensions")
    print("-" * 60)
    n_samples = 20
    n_dimensions = 4
    bounds = [(0, 1), (0, 1), (0, 1), (0, 1)]
    samples = latin_hypercube_sampling(n_samples, n_dimensions, bounds=bounds, seed=123)
    print(f"Shape: {samples.shape}")
    print(f"First 5 samples:\n{samples[:5]}")
    print(f"Statistics per dimension:")
    for dim in range(n_dimensions):
        print(f"  Dimension {dim}: min={samples[:, dim].min():.4f}, "
              f"max={samples[:, dim].max():.4f}, "
              f"mean={samples[:, dim].mean():.4f}")


if __name__ == "__main__":
    # Get user input for sample size
    print("Latin Hypercube Sampling Generator")
    print("=" * 60)

    try:
        n_samples = int(input("Enter the number of samples you need: "))
        n_dimensions = int(input("Enter the number of dimensions: "))

        use_custom_bounds = input("Do you want to specify custom bounds? (y/n): ").lower()

        bounds = None
        if use_custom_bounds == 'y':
            bounds = []
            for i in range(n_dimensions):
                print(f"Dimension {i}:")
                lower = float(input(f"  Enter lower bound: "))
                upper = float(input(f"  Enter upper bound: "))
                bounds.append((lower, upper))

        use_seed = input("Do you want to set a random seed for reproducibility? (y/n): ").lower()
        seed = None
        if use_seed == 'y':
            seed = int(input("Enter random seed: "))

        # Generate samples
        samples = latin_hypercube_sampling(n_samples, n_dimensions, bounds=bounds, seed=seed)

        print("\n" + "=" * 60)
        print("Generated Latin Hypercube Sample")
        print("=" * 60)
        print(f"Shape: {samples.shape}")
        print(f"Samples:\n{samples}")

        # Option to save to file
        save_option = input("\nDo you want to save the samples to a file? (y/n): ").lower()
        if save_option == 'y':
            filename = input("Enter filename (e.g., samples.csv): ")
            np.savetxt(filename, samples, delimiter=',',
                      header=','.join([f'dim_{i}' for i in range(n_dimensions)]),
                      comments='')
            print(f"Samples saved to {filename}")

    except ValueError as e:
        print(f"Error: {e}")
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user.")

    # Also run the examples
    print("\n\n")
    main()
