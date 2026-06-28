# Music AI Generate

![MusicAIGen Architecture](docs/current_architecture_infographic_v1.png)

A learning-oriented AI music generation project built with Python, music21, and Streamlit.

This repository documents my journey from classical algorithmic composition toward modern AI music generation.

Current version focuses on:

* Hierarchical composition
* Markov melody generation
* Theme variation
* Accompaniment generation
* Dynamics control
* MIDI / MusicXML export

Future goals include:

* Hidden Markov Models (HMM)
* Music Tokenization
* Transformer-based music generation
* User-provided training datasets
* Interactive music generation UI


---

## Features

### Structure Layer

A simple hierarchical musical form:

A → A' → B → A

where:

* A = original theme
* A' = variation of A
* B = contrasting section

---

### Melody Generation

Current melody generation uses:

* Second-order Markov Chains
* Bach chorale-inspired training data
* Chord-guided note selection

---

### Variation Engine

Available variation styles:

* neighbor
* rhythm
* ornament
* sequence

---

### Accompaniment Engine

Available accompaniment styles:

* alberti
* block
* broken
* waltz

---

### Export

Generated music can be exported as:

* MIDI
* MusicXML

---

## Project Structure

music_ai_generate/

app.py
main.py

composer/
config.py
rhythm.py
variation.py
accompaniment.py
markov.py
dynamics.py
score_builder.py
hierarchical.py

output/

---

## Installation

Install dependencies:

pip install -r requirements.txt

---

## Run Streamlit UI

python -m streamlit run app.py

---

## Example

from composer.hierarchical import generate_piece

generate_piece(
variation_style="neighbor",
accompaniment_style="alberti",
tempo=90,
output_basename="output/generated"
)

---

## Roadmap


### Version 1.0

* Hierarchical Composer
* Markov Melody
* Variation Engine
* Streamlit UI

### Version 2.0

* HMM Composer
* Better Cadence Control
* Improved Harmony Engine

### Version 3.0

* Music Tokenization
* Token Vocabulary Builder

### Version 4.0

* Transformer-based Music Generation


---

## Acknowledgements

This project was built with the help of:

* Python
* music21
* Streamlit
* OpenAI ChatGPT

Special thanks to the creators and maintainers of music21 for making computational music research accessible to learners and independent developers.

---

## License

MIT License
