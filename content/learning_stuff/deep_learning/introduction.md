---
title: Introduction to Deep Learning
description: Neurons, layers and why depth helps.
date: 2026-10-25
order: 1
tags: [basics, neural-networks]
---

## The Artificial Neuron

A neuron computes a weighted sum followed by a non-linearity:

$$
a = \sigma\left(\sum_i w_i x_i + b\right)
$$

## A Tiny Network in PyTorch

```python
import torch.nn as nn

model = nn.Sequential(
    nn.Linear(784, 128),
    nn.ReLU(),
    nn.Linear(128, 10),
)
```

## Why Depth?

Stacking layers lets networks learn **hierarchical features** — edges, then shapes, then objects.
