# Chapter 8

# Chord-Guided Markov Generation

---

## Learning Objectives

After completing this chapter, readers should be able to:

* Understand the limitations of pure Markov models
* Explain harmony-guided generation
* Understand weighted note selection
* Describe MusicAIGen's core innovation

---

## The Problem With Pure Markov

A Markov model only considers statistical transitions.

Example:

```text
(F#, G#)

↓

A
B
C#
```

All three notes may be valid candidates.

However:

The current harmony may favor some notes more than others.

---

## Harmony-Aware Generation

Suppose the current chord is:

```text
F#m
```

Chord tones:

```text
F#
A
C#
```

Candidate notes:

```text
A
B
C#
```

Now:

A and C#

receive additional weight.

---

## Weighted Selection

Instead of choosing purely from Markov probabilities:

Final Weight

=

Markov Probability

*

Harmony Bonus

This creates a more musical result.

---

## Generation Pipeline

Markov Table

↓

Candidate Notes

↓

Harmony Layer

↓

Weight Adjustment

↓

Final Selection

---

## Why This Works

Pure Markov learns style.

Harmony provides context.

Together they produce:

* stylistic consistency
* harmonic stability
* melodic direction

---

## MusicAIGen Philosophy

This design illustrates an important principle:

Multiple simple systems can often outperform one complicated system.

Rather than replacing Markov,

MusicAIGen augments it.

---

## Summary

Chord-Guided Markov combines:

Statistical Learning

*

Harmony Constraints

to produce more convincing melodies.
