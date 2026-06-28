# ============================================================
# app.py
# 
# run:
# python -m streamlit run app.py
# 
# Streamlit UI
#
# 功能：
# 1. 選擇 variation style
# 2. 選擇 accompaniment style
# 3. 選擇 tempo
# 4. 按 Generate
# 5. 產生 MIDI / MusicXML
# 6. 提供下載
# ============================================================

import streamlit as st

from composer.config import (
    VARIATION_STYLES,
    ACCOMPANIMENT_STYLES,
    DEFAULT_TEMPO,
)

from composer.hierarchical import generate_piece


# ============================================================
# 頁面設定
# ============================================================

st.set_page_config(
    page_title="AI Music Composer",
    page_icon="🎵",
    layout="centered",
)

st.title("🎵 Hierarchical AI Music Composer")

st.write(
    "A A' B A structure + Bach Markov melody + variation + accompaniment."
)


# ============================================================
# 使用者選項
# ============================================================

variation_style = st.selectbox(
    "Variation Style",
    VARIATION_STYLES,
    index=0,
)

accompaniment_style = st.selectbox(
    "Accompaniment Style",
    ACCOMPANIMENT_STYLES,
    index=0,
)

tempo = st.slider(
    "Tempo",
    min_value=60,
    max_value=140,
    value=DEFAULT_TEMPO,
    step=5,
)

output_name = st.text_input(
    "Output Name",
    value=f"generated_{variation_style}_{accompaniment_style}",
)


# ============================================================
# 顯示目前設定
# ============================================================

st.markdown("### Current Settings")

st.write(
    {
        "variation_style": variation_style,
        "accompaniment_style": accompaniment_style,
        "tempo": tempo,
        "output_name": output_name,
    }
)


# ============================================================
# Generate Button
# ============================================================

if st.button("Generate Music"):

    with st.spinner("Generating music..."):

        output_basename = f"output/{output_name}"

        midi_path, musicxml_path = generate_piece(
            variation_style=variation_style,
            accompaniment_style=accompaniment_style,
            tempo=tempo,
            output_basename=output_basename,
        )

    st.success("Music generated!")

    st.write("MIDI:", midi_path)
    st.write("MusicXML:", musicxml_path)


    # ========================================================
    # Download MIDI
    # ========================================================

    with open(midi_path, "rb") as f:
        st.download_button(
            label="Download MIDI",
            data=f,
            file_name=f"{output_name}.mid",
            mime="audio/midi",
        )


    # ========================================================
    # Download MusicXML
    # ========================================================

    with open(musicxml_path, "rb") as f:
        st.download_button(
            label="Download MusicXML",
            data=f,
            file_name=f"{output_name}.musicxml",
            mime="application/xml",
        )


        