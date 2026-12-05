---
title: Types of Machine Learning
description: Supervised, unsupervised and reinforcement learning at a glance.
date: 2026-11-02
order: 2
tags: [basics, overview]
---

## Supervised Learning

The model learns from **labelled** examples $(x_i, y_i)$. Typical tasks are *regression* (continuous $y$) and *classification* (discrete $y$).

## Unsupervised Learning

There are no labels; the goal is to discover structure — clusters, low-dimensional representations, or anomalies.

## Reinforcement Learning

An agent interacts with an environment and learns a policy $\pi(a \mid s)$ that maximises expected cumulative reward:

$$
G_t = \sum_{k=0}^{\infty} \gamma^k R_{t+k+1}
$$

## Summary

| Paradigm | Data | Example |
|---|---|---|
| Supervised | Labelled | Spam detection |
| Unsupervised | Unlabelled | Customer segmentation |
| Reinforcement | Rewards | Game playing |
