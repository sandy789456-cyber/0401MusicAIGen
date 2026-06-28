# Chapter 1

# Music as Data

---

## Learning Objectives

After completing this chapter, readers should be able to:

* Understand how computers represent music
* Distinguish between musical concepts and data structures
* Understand symbolic music representation
* Prepare for algorithmic music generation

---

## Introduction

Humans experience music emotionally.

Computers experience music mathematically.

When listening to a melody, a musician may hear:

* tension
* release
* phrasing
* expression

A computer hears none of these things.

Instead, it receives information.

For a computer, music is data.

---

## The Simplest Musical Event

Consider a single note:

C4

To a musician:

* Pitch = C4
* Duration = Quarter Note

To a computer:

```python
{
    "pitch": "C4",
    "duration": 1.0
}
```

Music becomes a collection of events.

---

## Pitch

Pitch describes how high or low a note sounds.

Examples:

```text
C4
D4
E4
F4
G4
```

In music21:

```python
note.pitch.nameWithOctave
```

might return:

```python
"C4"
```

---

## Duration

Duration describes how long a note lasts.

Examples:

```text
Whole Note
Half Note
Quarter Note
Eighth Note
```

In music21:

```python
note.quarterLength
```

Examples:

```python
1.0
0.5
2.0
```

---

## Melody as a Sequence

A melody can be represented as:

```text
C4 D4 E4 F4
```

or:

```python
[
    "C4",
    "D4",
    "E4",
    "F4"
]
```

This representation allows algorithms to learn patterns.

---

## Rhythm as Data

Rhythm can also be represented numerically.

Example:

```python
[
    1.0,
    1.0,
    0.5,
    0.5,
    2.0
]
```

This sequence describes note durations.

---

## Symbolic Music

MusicAIGen uses symbolic music.

Examples:

* MIDI
* MusicXML
* music21 Score Objects

Symbolic music describes what notes are played.

It does not contain actual audio.

---

## Why Symbolic Music Matters

Audio files are difficult to analyze.

Symbolic music directly exposes:

* Pitch
* Duration
* Chords
* Measures
* Parts

This makes symbolic music ideal for learning AI music generation.

---

## Summary

In this chapter we learned:

* Music can be represented as data.
* Notes contain pitch and duration.
* Melodies are sequences of musical events.
* Symbolic music is the foundation of MusicAIGen.

In the next chapter we will explore how music can be generated algorithmically.
