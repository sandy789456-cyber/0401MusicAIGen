# Chapter 5

# Second-Order Markov Models

---

## Learning Objectives

After completing this chapter, readers should be able to:

* Understand first-order and second-order Markov models
* Build transition tables
* Explain why second-order models sound more musical
* Understand MusicAIGen's melody generator

---

## First-Order Markov

A first-order model only remembers:

```text
Current Note
```

Example:

```text
C

↓

D
```

This is simple but limited.

---

## The Problem

Consider:

```text
C D E

and

G D E
```

In both cases:

```text
Current Note = D
```

A first-order model cannot distinguish the context.

---

## Second-Order Markov

A second-order model remembers:

```text
Previous Two Notes
```

Example:

```text
(C,D)

↓

E
```

Now context matters.

---

## Building a Transition Table

Suppose:

```text
F# G# A B
```

Transitions become:

```python
{
    ("F#","G#"):
        ["A"],

    ("G#","A"):
        ["B"]
}
```

---

## Generation Process

Choose a starting state:

```python
(
 "F#",
 "G#"
)
```

Look up possible continuations:

```python
markov_table[
 ("F#","G#")
]
```

Select one candidate.

Update state.

Repeat.

---

## Why It Sounds Better

A second-order model preserves:

* local contour
* short melodic patterns
* common note groupings

This produces smoother melodies.

---

## MusicAIGen Implementation

The core generator:

```python
build_second_order_table()

generate_markov_melody()
```

uses exactly this approach.

The result is a melody that reflects the statistical tendencies of Bach-inspired training material.

---

## Summary

In this chapter we learned:

* First-order models remember one note.
* Second-order models remember two notes.
* Context improves melodic continuity.
* MusicAIGen uses second-order Markov generation as its melodic foundation.
