# Architecture

Version: 1.0.0

## Overview

MusicAIGen is a learning-oriented AI music generation framework built with Python, music21, and Streamlit.

Current architecture:

User Input
↓
Structure Layer
↓
Harmony Layer
↓
Markov Melody Layer
↓
Variation Layer
↓
Dynamics Layer
↓
Accompaniment Layer
↓
Score Builder
↓
MIDI / MusicXML Output

---

## Structure Layer

Current musical form:

A → A' → B → A

Where:

* A = original theme
* A' = variation
* B = contrasting section

---

## Harmony Layer

Current harmonic progression:

A Section

F#m → D → A → E

B Section

Bm → E → A → C#

---

## Melody Layer

Melody generation is based on:

* Second-order Markov Chain
* Bach-inspired symbolic training material
* Chord-guided note selection

---

## Variation Layer

Supported styles:

* neighbor
* rhythm
* ornament
* sequence

---

## Dynamics Layer

Controls:

* Dynamic markings
* Right-hand velocity
* Left-hand velocity

---

## Accompaniment Layer

Supported styles:

* Alberti Bass
* Block Chord
* Broken Chord
* Waltz Pattern

---

## Output Layer

Supported export formats:

* MIDI
* MusicXML

Generated through music21.
