# Chapter 16

# Hidden Markov Models

---

## Learning Objectives

After completing this chapter, readers should be able to:

* Understand the limitations of Markov Chains
* Explain hidden states
* Understand the role of HMMs in music generation
* Describe how HMMs may extend MusicAIGen

---

## Beyond Observable Notes

Markov Chains model observable events.

For example:

```text
F# → A → C#
```

The model only learns transitions between notes.

However:

music contains information that is not directly observable.

Examples include:

* tension
* stability
* phrase development
* cadence preparation

These concepts are musical functions rather than notes.

---

## Hidden States

A Hidden Markov Model introduces:

```text
Hidden State
```

between observations.

Example:

```text
Development
    ↓
    A4

Cadence
    ↓
    A4
```

The same note may serve different musical purposes.

---

## HMM Structure

An HMM contains:

```text
Hidden States

↓

Observed Notes
```

Example:

```text
State A = Theme

State B = Transition

State C = Cadence
```

Each state generates notes with different probabilities.

---

## Why This Matters

Markov Chains answer:

"What note comes next?"

HMMs answer:

"What musical role is currently active?"

This adds an additional layer of musical understanding.

---

## Phrase-Level Modeling

Future MusicAIGen versions may use HMMs to model:

* phrase openings
* phrase development
* phrase endings

rather than individual notes alone.

---

## Comparison

Markov:

```text
Note

↓

Next Note
```

HMM:

```text
Hidden Function

↓

Note
```

This allows the model to reason about structure.

---

## Future Integration

Possible module:

```python
hmm.py
```

Responsibilities:

* hidden state training
* state transition estimation
* phrase generation

---

## Summary

HMMs extend Markov Chains by introducing hidden musical states.

They represent an important step toward higher-level musical understanding.
