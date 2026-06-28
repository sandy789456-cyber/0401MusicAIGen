# Chapter 14

# Streamlit User Interface

---

## Learning Objectives

After completing this chapter, readers should be able to:

* Understand the purpose of a user interface
* Explain Streamlit's role
* Describe the MusicAIGen workflow
* Understand separation between UI and logic

---

## Why Build a UI?

A command-line tool is useful for developers.

However:

many users prefer graphical interfaces.

A UI makes the project:

* easier to use
* easier to demonstrate
* easier to share

---

## Why Streamlit?

Streamlit allows rapid development.

Without requiring:

* HTML
* CSS
* JavaScript

This makes it ideal for Python-based projects.

---

## User Controls

MusicAIGen Version 1.0 includes:

Variation Style

```text
neighbor
rhythm
ornament
sequence
```

---

Accompaniment Style

```text
alberti
block
broken
waltz
```

---

Tempo

```text
60–140 BPM
```

---

## Generation Workflow

User Input

↓

Generate Button

↓

Hierarchical Composer

↓

Score Builder

↓

Export

---

## Separation of Concerns

The UI does not generate music.

Instead:

UI

↓

collects input

↓

calls functions

↓

displays results

This separation simplifies maintenance.

---

## Educational Value

The UI transforms the project from:

a code experiment

into

an interactive learning tool.

---

## Summary

Streamlit provides a lightweight interface that makes MusicAIGen accessible to both developers and learners.
