# Chapter 7

# Harmony Layer

---

## Learning Objectives

After completing this chapter, readers should be able to:

* Understand the role of harmony
* Explain chord progressions
* Understand harmony constraints
* Describe MusicAIGen's harmony system

---

## Melody Alone Is Not Enough

A melody can sound very different depending on its harmony.

For example:

```text
F# A C#
```

may sound stable over:

```text
F#m
```

but unstable over:

```text
G Major
```

Harmony provides context.

---

## What Is a Chord?

A chord is a collection of notes.

Example:

```text
F#m

F#
A
C#
```

These notes define the harmonic environment.

---

## Harmonic Progressions

MusicAIGen uses predefined progressions.

A Section:

```text
F#m → D → A → E
```

B Section:

```text
Bm → E → A → C#
```

These progressions create movement and direction.

---

## Harmony as a Constraint

MusicAIGen does not use harmony to directly generate melodies.

Instead:

Harmony

↓

Guides Melody

This concept is known as:

Constraint-Based Generation

---

## Why Constraints Matter

Without constraints:

Markov generation may produce notes that sound disconnected from the harmony.

With harmony:

The melody becomes more stable and convincing.

---

## MusicAIGen Implementation

The Harmony Layer provides:

Current Chord

↓

Chord Tones

↓

Weight Adjustments

↓

Melody Generator

This creates a cooperative relationship between harmony and melody.

---

## Summary

Harmony provides context.

MusicAIGen uses harmony as a guiding framework rather than a strict rule system.
