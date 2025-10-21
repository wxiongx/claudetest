"""
Simple example demonstrating Latin Hypercube Sampling usage
"""

from latin_hypercube_sampling import latin_hypercube_sampling
import numpy as np


def example_simple():
    """Example 1: Generate samples with custom size"""
    print("=" * 70)
    print("Example 1: Generate 15 samples in 3 dimensions")
    print("=" * 70)

    # Specify the sample size
    n_samples = 15
    n_dimensions = 3

    # Generate samples with default [0, 1] bounds
    samples = latin_hypercube_sampling(n_samples, n_dimensions, seed=42)

    print(f"\nGenerated {n_samples} samples in {n_dimensions} dimensions")
    print(f"Shape: {samples.shape}")
    print(f"\nFirst 5 samples:")
    print(samples[:5])
    print(f"\nStatistics:")
    print(f"  Mean per dimension: {samples.mean(axis=0)}")
    print(f"  Std per dimension:  {samples.std(axis=0)}")


def example_custom_bounds():
    """Example 2: Generate samples with custom bounds for each dimension"""
    print("\n\n" + "=" * 70)
    print("Example 2: Generate samples with custom parameter ranges")
    print("=" * 70)

    # Define parameters with different ranges
    # e.g., temperature (K), pressure (bar), concentration (mol/L)
    n_samples = 20
    bounds = [
        (273, 373),    # Temperature: 273-373 K
        (1, 10),       # Pressure: 1-10 bar
        (0.1, 5.0)     # Concentration: 0.1-5.0 mol/L
    ]

    samples = latin_hypercube_sampling(n_samples, len(bounds), bounds=bounds, seed=123)

    print(f"\nGenerated {n_samples} samples")
    print("\nParameter ranges:")
    print(f"  Temperature:    {bounds[0][0]}-{bounds[0][1]} K")
    print(f"  Pressure:       {bounds[1][0]}-{bounds[1][1]} bar")
    print(f"  Concentration:  {bounds[2][0]}-{bounds[2][1]} mol/L")

    print(f"\nFirst 10 samples:")
    print("  Temp(K)    Press(bar)  Conc(mol/L)")
    for i in range(10):
        print(f"  {samples[i, 0]:7.2f}    {samples[i, 1]:7.2f}     {samples[i, 2]:7.2f}")


def example_save_to_file():
    """Example 3: Generate samples and save to CSV file"""
    print("\n\n" + "=" * 70)
    print("Example 3: Generate samples and save to file")
    print("=" * 70)

    n_samples = 50
    n_dimensions = 5
    bounds = [(0, 1) for _ in range(n_dimensions)]

    samples = latin_hypercube_sampling(n_samples, n_dimensions, bounds=bounds, seed=999)

    # Save to CSV file
    filename = "lhs_samples.csv"
    header = ','.join([f'variable_{i+1}' for i in range(n_dimensions)])
    np.savetxt(filename, samples, delimiter=',', header=header, comments='')

    print(f"\nGenerated {n_samples} samples in {n_dimensions} dimensions")
    print(f"Saved to '{filename}'")
    print(f"\nFirst 5 rows of saved file:")
    with open(filename, 'r') as f:
        for i, line in enumerate(f):
            if i < 6:  # Header + 5 rows
                print(f"  {line.strip()}")


if __name__ == "__main__":
    # Run all examples
    example_simple()
    example_custom_bounds()
    example_save_to_file()

    print("\n" + "=" * 70)
    print("Examples completed!")
    print("=" * 70)
