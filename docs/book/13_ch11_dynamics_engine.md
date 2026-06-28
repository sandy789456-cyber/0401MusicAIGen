# Chapter 11

# Dynamics Engine

---

## Learning Objectives

After completing this chapter, readers should be able to:

* Understand musical dynamics
* Explain MIDI velocity
* Understand section-level expression
* Describe the Dynamics Engine in MusicAIGen

---

## Beyond Notes

Two performances may contain exactly the same notes.

Yet sound completely different.

Why?

Because music is more than pitch and rhythm.

Expression matters.

---

## Dynamics

Dynamics describe relative loudness.

Common markings include:

```text
pp

p

mp

mf

f

ff
```

These markings shape musical expression.

---

## MIDI Velocity

In symbolic music systems,

dynamics are often represented using:

Velocity

Typical range:

```text
0 - 127
```

Examples:

```text
40
=
soft

80
=
medium

110
=
strong
```

---

## Section-Level Dynamics

MusicAIGen controls expression at the section level.

Structure:

```text
A

A'

B

A Return
```

can receive different dynamic profiles.

Example:

```text
A        mf

A'       mp

B        f

A Return p
```

This creates contrast across sections.

---

## Why Not Random Velocity?

Random velocity often produces unrealistic results.

Instead:

MusicAIGen applies dynamics according to musical structure.

This creates:

* consistency
* phrase contrast
* formal clarity

---

## Hierarchical Expression

Notice how dynamics occur after:

Structure

↓

Harmony

↓

Melody

This reflects the hierarchical philosophy of MusicAIGen.

Each layer contributes something different.

---

## Future Extensions

Future versions may introduce:

* phrase-level crescendos
* automatic articulation
* expressive timing
* performance modeling

These additions would move the system closer to human performance.

---

## Summary

The Dynamics Engine provides expression and contrast.

Rather than treating all notes equally,

MusicAIGen shapes dynamics according to musical structure.

This helps transform generated notes into a more convincing musical experience.
