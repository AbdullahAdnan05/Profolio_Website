---
title: Linear Regression
description: The simplest regression model, its loss function, and a from-scratch implementation.
date: 2026-11-03
order: 3
tags: [supervised, regression]
---

## The Model

Linear regression predicts a continuous target as a weighted sum of the inputs:

$$
\hat{y} = w_0 + w_1 x_1 + \dots + w_n x_n = \mathbf{w}^\top \mathbf{x}
$$

## Loss Function

We minimise the **mean squared error**:

$$
J(\mathbf{w}) = \frac{1}{m} \sum_{i=1}^{m} \left( \hat{y}_i - y_i \right)^2
$$

### Closed-form Solution

The normal equation gives the optimum directly: $\mathbf{w} = (X^\top X)^{-1} X^\top \mathbf{y}$.

## Implementation with NumPy

```python
import numpy as np

def fit(X, y, lr=0.01, epochs=1000):
    X = np.c_[np.ones(len(X)), X]          # add bias column
    w = np.zeros(X.shape[1])
    for _ in range(epochs):
        grad = 2 / len(X) * X.T @ (X @ w - y)
        w -= lr * grad
    return w
```

## When to Use It

- The relationship between features and target is roughly linear
- You need an interpretable baseline
