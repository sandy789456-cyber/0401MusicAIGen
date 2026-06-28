# ============================================================
# score_builder.py
#
# Output Layer
#
# 這個檔案負責：
# 1. 建立 music21 Score
# 2. 建立右手旋律 Part
# 3. 建立左手伴奏 Part
# 4. 加入和弦符號
# 5. 加入力度記號
# 6. 寫入 MIDI / MusicXML
#
# 輸入資料：
#
# full_song:
# [
#     {"pitch": "F#4", "duration": 1.0},
#     {"pitch": "G#4", "duration": 0.5},
# ]
#
# full_harmony:
# [
#     "F#m",
#     "D",
#     "A",
#     "E",
# ]
#
# full_sections:
# [
#     "A",
#     "A",
#     "A",
#     "A",
#     "A2",
#     ...
# ]
# ============================================================

import copy
from pathlib import Path

import music21 as m21

from composer.config import CHORD_NOTES_FOR_OUTPUT
from composer.accompaniment import accompaniment_for_measure
from composer.dynamics import (
    get_dynamic_mark,
    get_right_velocity,
    get_left_velocity,
    apply_velocity,
)


# ============================================================
# 建立基本 Score
# ============================================================

def create_score(title="Hierarchical Composer"):
    """
    建立 music21 Score 物件。
    """

    score = m21.stream.Score()

    score.metadata = m21.metadata.Metadata()
    score.metadata.title = title
    score.metadata.composer = "Generated with music21"

    return score


# ============================================================
# 建立右手 / 左手 Part
# ============================================================

def create_piano_parts():
    """
    建立鋼琴右手與左手 Part。
    """

    right_hand = m21.stream.Part()
    left_hand = m21.stream.Part()

    right_hand.id = "Right Hand Melody"
    left_hand.id = "Left Hand Accompaniment"

    right_hand.append(m21.instrument.Piano())
    left_hand.append(m21.instrument.Piano())

    right_hand.append(m21.clef.TrebleClef())
    left_hand.append(m21.clef.BassClef())

    return right_hand, left_hand


# ============================================================
# 加入調號 / 拍號 / 速度
# ============================================================

def add_global_music_info(
    right_hand,
    left_hand,
    bach_score=None,
    tempo=90,
):
    """
    加入調號、拍號、速度。

    如果有 bach_score：
    使用原 Bach 的調號與拍號。

    如果沒有：
    使用 f# minor 常見 3 個升記號與 4/4。
    """

    key_signature = None
    time_signature = None

    if bach_score is not None:
        key_signature = bach_score.recurse().getElementsByClass(
            m21.key.KeySignature
        ).first()

        time_signature = bach_score.recurse().getElementsByClass(
            m21.meter.TimeSignature
        ).first()

    if key_signature is not None:
        right_hand.append(copy.deepcopy(key_signature))
        left_hand.append(copy.deepcopy(key_signature))
    else:
        right_hand.append(m21.key.KeySignature(3))
        left_hand.append(m21.key.KeySignature(3))

    if time_signature is not None:
        right_hand.append(copy.deepcopy(time_signature))
        left_hand.append(copy.deepcopy(time_signature))
    else:
        right_hand.append(m21.meter.TimeSignature("4/4"))
        left_hand.append(m21.meter.TimeSignature("4/4"))

    right_hand.append(
        m21.tempo.MetronomeMark(number=tempo)
    )


# ============================================================
# 寫入右手旋律
# ============================================================

def write_right_hand(
    right_hand,
    full_song,
    full_harmony,
    full_sections,
):
    """
    寫入右手旋律。

    full_harmony:
        每個元素代表一小節和弦。

    full_sections:
        每個元素代表這一小節屬於哪個段落。

    full_song:
        一連串 note event。
        每個 event 有 pitch / duration。

    寫法：
    每一小節：
    1. 放 dynamic mark
    2. 放 chord symbol
    3. 放滿 4 拍旋律
    """

    event_index = 0

    for measure_index, chord_name in enumerate(full_harmony):
        section_label = full_sections[measure_index]

        dynamic_mark = get_dynamic_mark(section_label)
        right_velocity = get_right_velocity(section_label)

        right_hand.append(
            m21.dynamics.Dynamic(dynamic_mark)
        )

        right_hand.append(
            m21.harmony.ChordSymbol(chord_name)
        )

        measure_beats = 0

        while (
            measure_beats < 4
            and event_index < len(full_song)
        ):
            event = full_song[event_index]

            n = m21.note.Note(event["pitch"])
            n.quarterLength = event["duration"]
            n.volume.velocity = right_velocity

            right_hand.append(n)

            measure_beats += event["duration"]
            event_index += 1


# ============================================================
# 寫入左手伴奏
# ============================================================

def write_left_hand(
    left_hand,
    full_harmony,
    full_sections,
    accompaniment_style="alberti",
):
    """
    根據每小節和弦寫入左手伴奏。
    """

    for measure_index, chord_name in enumerate(full_harmony):
        section_label = full_sections[measure_index]

        left_velocity = get_left_velocity(section_label)

        chord_notes = CHORD_NOTES_FOR_OUTPUT[chord_name]

        events = accompaniment_for_measure(
            chord_notes,
            style=accompaniment_style
        )

        for ev in events:
            apply_velocity(ev, left_velocity)
            left_hand.append(ev)


# ============================================================
# 組裝完整 Score
# ============================================================

def build_score(
    full_song,
    full_harmony,
    full_sections,
    bach_score=None,
    tempo=90,
    accompaniment_style="alberti",
    title="Hierarchical Composer",
):
    """
    組合完整 music21 Score。

    回傳：
    score
    """

    score = create_score(title=title)

    right_hand, left_hand = create_piano_parts()

    add_global_music_info(
        right_hand,
        left_hand,
        bach_score=bach_score,
        tempo=tempo,
    )

    write_right_hand(
        right_hand,
        full_song,
        full_harmony,
        full_sections,
    )

    write_left_hand(
        left_hand,
        full_harmony,
        full_sections,
        accompaniment_style=accompaniment_style,
    )

    score.insert(0, right_hand)
    score.insert(0, left_hand)

    return score


# ============================================================
# 輸出檔案
# ============================================================

def export_score(
    score,
    output_basename="output/generated",
):
    """
    輸出 MIDI 與 MusicXML。

    output_basename:
        不要加副檔名。

    例如：
        output/generated

    會輸出：
        output/generated.mid
        output/generated.musicxml
    """

    output_base = Path(output_basename)

    output_base.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    midi_path = str(output_base.with_suffix(".mid"))
    musicxml_path = str(output_base.with_suffix(".musicxml"))

    score.write(
        "midi",
        fp=midi_path
    )

    score.write(
        "musicxml",
        fp=musicxml_path
    )

    return midi_path, musicxml_path


# ============================================================
# 一次完成 build + export
# ============================================================

def build_and_export_score(
    full_song,
    full_harmony,
    full_sections,
    bach_score=None,
    tempo=90,
    accompaniment_style="alberti",
    output_basename="output/generated",
    title="Hierarchical Composer",
):
    """
    外部最常用的入口。

    輸入 composer 產生的資料，
    直接輸出 midi / musicxml。
    """

    score = build_score(
        full_song=full_song,
        full_harmony=full_harmony,
        full_sections=full_sections,
        bach_score=bach_score,
        tempo=tempo,
        accompaniment_style=accompaniment_style,
        title=title,
    )

    return export_score(
        score,
        output_basename=output_basename,
    )


