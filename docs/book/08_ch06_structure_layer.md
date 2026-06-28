# Chapter 6

# Structure Layer

---

## Learning Objectives

After completing this chapter, readers should be able to:

* Understand hierarchical composition
* Explain why structure matters
* Understand the A → A' → B → A form
* Describe the top layer of MusicAIGen

---

## Introduction

Many beginner music generation systems focus entirely on notes.

The process is usually:

Generate Note

↓

Generate Note

↓

Generate Note

While this may create a melody,

it rarely creates a complete musical experience.

Music requires structure.

---

## What is Musical Structure?

Structure describes the organization of musical ideas.

Examples:

```text
A B A

A B A C

Verse Chorus Verse Chorus

Sonata Form
```

Humans naturally recognize repetition and contrast.

A good structure creates both.

---

## Hierarchical Thinking

MusicAIGen adopts a hierarchical design.

Instead of generating notes immediately:

Structure

↓

Harmony

↓

Melody

↓

Dynamics

This allows high-level planning before note generation begins.

---

## The AABA Form

Version 1.0 uses:

```text
A → A' → B → A
```

Where:

A

Original Theme

A'

Variation of Theme

B

Contrasting Section

A

Return of Theme

---

## Why AABA?

This form provides:

Repetition

↓

Recognition

↓

Contrast

↓

Resolution

A listener can remember A,

experience something different in B,

and then enjoy the return of familiar material.

---

## MusicAIGen Implementation

The Structure Layer decides:

* How many sections exist
* Which section comes next
* Which sections are reused
* Which sections are varied

Before any note is generated.

---

## Benefits

The Structure Layer creates:

* coherence
* repetition
* large-scale organization

Without it,

the system would simply generate an endless stream of notes.

---

## Summary

Structure is the highest level of musical organization.

MusicAIGen uses an AABA-inspired form to provide:

* familiarity
* contrast
* long-term coherence
