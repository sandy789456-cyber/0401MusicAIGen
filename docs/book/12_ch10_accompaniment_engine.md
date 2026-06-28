# Chapter 10

# Accompaniment Engine

---

## Learning Objectives

After completing this chapter, readers should be able to:

* Understand the role of accompaniment
* Explain common accompaniment patterns
* Understand MusicAIGen accompaniment styles
* Describe the separation between melody and accompaniment

---

## Melody Is Only One Voice

Many beginner systems generate only melodies.

However:

Most music contains multiple layers.

For example:

* melody
* harmony
* accompaniment
* bass movement

Without accompaniment,

music often sounds incomplete.

---

## Design Philosophy

MusicAIGen separates:

Melody Layer

and

Accompaniment Layer

This allows:

One melody

↓

Many accompaniment styles

---

## Alberti Bass

The most important accompaniment pattern in Version 1.0.

Pattern:

```text
Low

High

Middle

High
```

Example:

```text
F#
C#
A
C#
```

This pattern was widely used by:

* Mozart
* Haydn
* Classical-era composers

---

## Block Chords

All chord tones occur simultaneously.

Example:

```text
F#
A
C#
```

Advantages:

* stable
* clear
* simple

---

## Broken Chords

Chord tones are played one at a time.

Example:

```text
F#
A
C#
A
```

This creates motion and flow.

---

## Waltz Style

Inspired by:

```text
1 2 3
```

meter.

Pattern:

```text
Bass

Chord

Chord
```

Common in dance music and Romantic piano literature.

---

## Why Separate Accompaniment?

If accompaniment is embedded directly into melody generation:

everything becomes tightly coupled.

Instead:

Melody

↓

Accompaniment

↓

Score Builder

This modular design improves flexibility.

---

## Summary

The Accompaniment Engine enriches generated melodies by providing harmonic support.

Version 1.0 supports:

* Alberti Bass
* Block Chords
* Broken Chords
* Waltz Style

Each style produces a different musical character.
