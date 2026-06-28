# Chapter 4

# Bach Chorale Analysis

---

## Learning Objectives

After completing this chapter, readers should be able to:

* Understand why Bach chorales are used
* Extract musical information using music21
* Analyze pitch and interval statistics
* Prepare training data for Markov models

---

## Why Bach Chorales

MusicAIGen uses Bach chorales as its primary learning material.

Reasons include:

* High musical quality
* Consistent style
* Public availability
* Built into music21

This makes them ideal for educational projects.

---

## Accessing the Corpus

music21 includes a symbolic music database.

Example:

```python
from music21 import corpus

score = corpus.parse(
    "bach/bwv66.6"
)
```

This loads a complete Bach chorale.

---

## Parts and Voices

A chorale contains multiple voices:

```text
Soprano

Alto

Tenor

Bass
```

For melody generation,

MusicAIGen initially focuses on:

```text
Soprano
```

because it usually carries the main melodic line.

---

## Extracting Notes

Example:

```python
notes = []

for n in soprano.recurse().notes:

    notes.append(
        n.pitch.name
    )
```

Result:

```python
[
 "F#",
 "G#",
 "A",
 "B",
 ...
]
```

---

## Pitch Statistics

We can count note frequency.

Example:

```python
Counter(
    {
        "F#":9,
        "B":8,
        "C#":7
    }
)
```

This reveals the tonal center.

---

## Interval Statistics

Intervals describe movement between notes.

Examples:

```text
m2

M2

m3

M3
```

These patterns help characterize musical style.

---

## Key Analysis

music21 can estimate key.

Example:

```python
score.analyze("key")
```

Result:

```text
F# Minor
```

This information later helps guide harmony.

---

## Summary

In this chapter we learned:

* Why Bach chorales are valuable training material.
* How music21 loads symbolic music.
* How to extract notes.
* How to analyze pitch, interval, and key statistics.
