# Chapter 2

# Algorithmic Composition

---

## Learning Objectives

After completing this chapter, readers should be able to:

* Understand algorithmic composition
* Compare different generation methods
* Recognize the role of probability in music generation
* Understand why MusicAIGen begins with Markov models

---

## Introduction

Before AI-generated music existed, composers were already experimenting with algorithmic methods.

Algorithmic composition refers to:

Using rules, procedures, or mathematical systems to create music.

The idea is centuries older than computers.

---

## Rule-Based Composition

The simplest method uses explicit rules.

Example:

```text
V → I
```

A dominant chord resolves to a tonic chord.

A program can follow these rules automatically.

Advantages:

* Predictable
* Musically stable

Disadvantages:

* Limited creativity
* Difficult to scale

---

## Random Composition

Another approach uses randomness.

Example:

```python
random.choice(notes)
```

Each note is selected randomly.

Advantages:

* High variety

Disadvantages:

* Often sounds chaotic
* Lacks direction

---

## Probability-Based Composition

A middle ground exists.

Instead of fixed rules or complete randomness:

Use probabilities.

Example:

```text
After C
80% → D
20% → G
```

This approach allows systems to learn from examples.

---

## Learning From Music

Suppose we analyze hundreds of melodies.

We count:

```text
C → D
C → E
C → G
```

The frequencies become probabilities.

The computer can then generate new melodies using the same statistical patterns.

---

## The Birth of Markov Models

Markov models became one of the earliest successful sequence generation techniques.

They answer:

"What note is likely to come next?"

This idea forms the foundation of MusicAIGen Version 1.0.

---

## Why Not Start With Transformers?

Modern AI music systems often use:

* Transformers
* Attention
* Large datasets

However:

These systems hide many important concepts.

By starting with Markov Chains we learn:

* States
* Transitions
* Probabilities
* Sequence generation

These ideas later reappear in modern AI systems.

---

## MusicAIGen Philosophy

The goal of MusicAIGen is not:

"Generate perfect music."

The goal is:

"Understand how music generation works."

Therefore:

Music Theory

↓

Algorithmic Composition

↓

Markov Chains

↓

Transformer Models

is the learning path adopted throughout this handbook.

---

## Summary

In this chapter we learned:

* Algorithmic composition predates modern AI.
* Rule-based systems use explicit musical rules.
* Random systems maximize variation.
* Probability-based systems learn from examples.
* Markov Chains provide the foundation for MusicAIGen.

Next we begin exploring Markov Chains in detail.
