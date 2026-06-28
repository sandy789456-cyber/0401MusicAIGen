# Chapter 13

# Score Builder

---

## Learning Objectives

After completing this chapter, readers should be able to:

* Understand symbolic score construction
* Explain the role of music21
* Understand export workflows
* Describe the Score Builder layer

---

## Notes Are Not Scores

Generating notes is only the beginning.

A list such as:

```python
[
    "F#4",
    "A4",
    "C#5"
]
```

is not yet a musical score.

A score requires:

* measures
* parts
* timing
* structure

---

## music21 as an Intermediate Representation

MusicAIGen uses:

```python
music21
```

as the central music representation system.

music21 provides:

* Note
* Chord
* Measure
* Part
* Score

objects.

---

## Example

```python
note = m21.note.Note("F#4")

note.quarterLength = 1.0
```

This converts raw data into a musical object.

---

## Building a Score

The Score Builder combines:

Structure Layer

↓

Harmony Layer

↓

Melody Layer

↓

Accompaniment Layer

↓

Dynamics Layer

into a complete music21 Score.

---

## Why Use a Score Object?

Advantages:

* easy editing
* export support
* compatibility

A single Score can be exported into multiple formats.

---

## Export Formats

Version 1.0 supports:

MIDI

MusicXML

---

### MIDI

Advantages:

* playback
* DAW compatibility
* small file size

---

### MusicXML

Advantages:

* notation editing
* score visualization
* interoperability

Supported by:

* MuseScore
* Finale
* Dorico

---

## Future Extensions

Potential exports:

* WAV
* MP3
* PDF Scores

---

## Summary

The Score Builder converts generated musical information into structured symbolic music.

Without this layer,

the generated music could not be exported or shared effectively.
