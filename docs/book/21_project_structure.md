# Appendix A

# Project Structure

---

## Overview

MusicAIGen Version 1.0 adopts a modular architecture.

The goal is to separate musical concepts into independent components.

This improves:

* readability
* maintainability
* extensibility

---

## Repository Structure

```text
MusicAIGen/

README.md
LICENSE

app.py
main.py

composer/

config.py
markov.py
variation.py
rhythm.py
accompaniment.py
dynamics.py
score_builder.py
hierarchical.py

docs/

architecture.md
roadmap.md
changelog.md
project_story.md

book/

00_cover.md
01_copyright.md
02_preface.md

Part_I/
Part_II/
Part_III/
Part_IV/
Part_V/

Appendix/
```

---

## Core Layers

MusicAIGen follows:

Structure

↓

Harmony

↓

Melody

↓

Variation

↓

Accompaniment

↓

Dynamics

↓

Score Builder

↓

Export

---

## Design Philosophy

Each layer solves a different problem.

Structure:

"What section comes next?"

Harmony:

"What harmonic environment exists?"

Melody:

"What notes should be generated?"

Dynamics:

"How should the music be expressed?"

---

## Future Extensions

Future versions may add:

```text
hmm.py

tokenizer.py

transformer.py
```

without requiring major architectural changes.

---

## Summary

The project structure reflects the hierarchical philosophy used throughout MusicAIGen.
