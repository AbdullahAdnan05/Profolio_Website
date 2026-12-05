---
title: Introduction to Machine Learning
description: What machine learning is, why it matters, and how a typical ML workflow looks.
date: 2026-11-01
order: 1
tags: [basics, overview]
---

## What is Machine Learning?

**Machine learning** (ML) is a field of computer science in which systems *learn patterns from data* instead of being explicitly programmed with rules.

> A computer program is said to learn from experience $E$ with respect to some task $T$ and performance measure $P$, if its performance on $T$, as measured by $P$, improves with experience $E$. — Tom Mitchell

## A Typical Workflow

1. Collect and clean data
2. Choose features
3. Pick a model and train it
4. Evaluate on held-out data
5. Deploy and monitor

## Traditional Programming vs. ML

| Approach | Input | Output |
|---|---|---|
| Traditional programming | Data + Rules | Answers |
| Machine learning | Data + Answers | Rules (a model) |

## A First Example

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = DecisionTreeClassifier().fit(X_train, y_train)
print("Accuracy:", model.score(X_test, y_test))
```
