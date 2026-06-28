# Appendix B

# Module Reference

---

## composer/config.py

Purpose:

Global configuration.

Examples:

* tempo
* default key
* generation parameters

---

## composer/markov.py

Purpose:

Melody generation.

Responsibilities:

* training data extraction
* transition table creation
* Markov sampling

Key Functions:

```python
build_second_order_table()

generate_markov_melody()
```

---

## composer/variation.py

Purpose:

Theme variation.

Responsibilities:

* neighbor variation
* rhythm variation
* ornament variation
* sequence variation

---

## composer/accompaniment.py

Purpose:

Accompaniment generation.

Responsibilities:

* Alberti bass
* block chords
* broken chords
* waltz patterns

---

## composer/dynamics.py

Purpose:

Musical expression.

Responsibilities:

* velocity assignment
* dynamic markings

---

## composer/score_builder.py

Purpose:

music21 score construction.

Responsibilities:

* note creation
* chord creation
* score assembly
* export preparation

---

## composer/hierarchical.py

Purpose:

High-level composition control.

Responsibilities:

* section planning
* harmony assignment
* melody generation coordination

---

## Future Modules

Planned:

```python
hmm.py

tokenizer.py

transformer.py
```

These modules will support future AI music generation workflows.

---

## Summary

Each module is designed around a single primary responsibility.
