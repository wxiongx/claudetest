# Latin Hypercube Sampling

This repository contains a Python implementation of Latin Hypercube Sampling (LHS), a statistical sampling technique used to generate near-random samples from a multidimensional distribution.

## What is Latin Hypercube Sampling?

Latin Hypercube Sampling is an advanced statistical method that ensures better coverage of the parameter space compared to simple random sampling. It divides each dimension into equally probable intervals and ensures that each interval is sampled exactly once, providing a more uniform distribution of samples across the parameter space.

## Features

- **Customizable sample size**: Specify the exact number of samples you need
- **Multi-dimensional support**: Generate samples in any number of dimensions
- **Custom bounds**: Define custom ranges for each dimension
- **Reproducibility**: Option to set random seed for consistent results
- **Interactive mode**: User-friendly prompts for easy usage
- **Export functionality**: Save generated samples to CSV files

## Installation

### Requirements

- Python 3.6+
- NumPy

Install dependencies:

```bash
pip install numpy
```

## Usage

### Interactive Mode

Run the script directly to use the interactive mode:

```bash
python latin_hypercube_sampling.py
```

The script will prompt you for:
1. Number of samples
2. Number of dimensions
3. Custom bounds (optional)
4. Random seed (optional)
5. Option to save results to a file

### As a Module

You can also import and use the function in your own code:

```python
from latin_hypercube_sampling import latin_hypercube_sampling

# Example 1: Generate 10 samples in 3 dimensions with default [0,1] bounds
samples = latin_hypercube_sampling(n_samples=10, n_dimensions=3)

# Example 2: Generate 20 samples with custom bounds
bounds = [(0, 100), (-5, 5), (10, 50)]
samples = latin_hypercube_sampling(n_samples=20, n_dimensions=3, bounds=bounds)

# Example 3: Use a random seed for reproducibility
samples = latin_hypercube_sampling(n_samples=15, n_dimensions=4, seed=42)
```

### Function Parameters

```python
latin_hypercube_sampling(n_samples, n_dimensions, bounds=None, seed=None)
```

**Parameters:**

- `n_samples` (int): Number of samples to generate
- `n_dimensions` (int): Number of dimensions (variables/parameters)
- `bounds` (list of tuples, optional): List of (min, max) tuples for each dimension. If None, uses [0, 1] for all dimensions
- `seed` (int, optional): Random seed for reproducibility

**Returns:**

- `numpy.ndarray`: Array of shape (n_samples, n_dimensions) containing the Latin hypercube sample

## Examples

### Example 1: Basic Usage

```python
# Generate 5 samples in 2 dimensions
samples = latin_hypercube_sampling(5, 2)
print(samples)
```

Output:
```
[[0.87      0.48     ]
 [0.23      0.91     ]
 [0.44      0.12     ]
 [0.61      0.73     ]
 [0.09      0.35     ]]
```

### Example 2: Custom Bounds

```python
# Generate 10 samples with specific ranges
bounds = [
    (0, 10),     # Dimension 0: range [0, 10]
    (-5, 5),     # Dimension 1: range [-5, 5]
    (100, 200)   # Dimension 2: range [100, 200]
]
samples = latin_hypercube_sampling(10, 3, bounds=bounds)
```

### Example 3: Reproducible Results

```python
# Use seed for reproducibility
samples1 = latin_hypercube_sampling(20, 4, seed=42)
samples2 = latin_hypercube_sampling(20, 4, seed=42)
# samples1 and samples2 will be identical
```

## Use Cases

Latin Hypercube Sampling is commonly used in:

- **Design of Experiments (DOE)**: Efficiently exploring parameter spaces
- **Monte Carlo Simulations**: Reducing variance in simulations
- **Sensitivity Analysis**: Testing how model outputs vary with inputs
- **Optimization**: Generating initial populations for optimization algorithms
- **Machine Learning**: Creating training/test datasets with good coverage
- **Risk Assessment**: Sampling uncertain parameters in risk models

## License

This code is provided as-is for educational and research purposes.

## Contributing

Feel free to submit issues or pull requests to improve the implementation.
