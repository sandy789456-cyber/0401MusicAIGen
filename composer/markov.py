# ============================================================
# markov.py
#
# Melody Layer
#
# 這個檔案負責：
# 1. 讀取 Bach chorale
# 2. 抽取 soprano 旋律
# 3. 建立二階 Markov table
# 4. 根據目前和弦，引導 Markov 產生旋律
#
# 這一層的音樂角色：
#
# Harmony Layer 告訴我們：
#   這一小節是 F#m / D / A / E ...
#
# Markov Layer 告訴我們：
#   Bach 旋律常怎麼接下一個音
#
# Chord-guided Markov 則把兩者結合：
#   既保留 Bach 風格
#   又比較符合當下和弦
# ============================================================

import random
import music21 as m21
from music21 import corpus

from composer.config import CHORD_TONES
from composer.rhythm import choose_rhythm_pattern


# ============================================================
# 1. 讀取 Bach chorale
# ============================================================

def load_bach_chorale(corpus_id="bach/bwv66.6"):
    """
    從 music21 corpus 讀取 Bach chorale。

    預設：
    bach/bwv66.6

    回傳：
    music21.stream.Score
    """

    return corpus.parse(corpus_id)


# ============================================================
# 2. 抽取 Soprano 聲部
# ============================================================

def get_soprano_part(score):
    """
    取得 score 的第一個聲部。

    在 Bach chorale 中，第一個聲部通常是 soprano。

    回傳：
    music21.stream.Part
    """

    return score.parts[0]


# ============================================================
# 3. 抽取音高序列
# ============================================================

def extract_notes(part):
    """
    從 Part 中抽取所有 Note 的音高。

    輸入：
    music21 Part

    輸出：
    [
        "F#4",
        "G#4",
        "A4",
        ...
    ]

    注意：
    目前只抽單音 Note，不抽 Chord。
    """

    notes = []

    for n in part.recurse().notes:
        if isinstance(n, m21.note.Note):
            notes.append(n.pitch.nameWithOctave)

    return notes


# ============================================================
# 4. 建立二階 Markov Table
# ============================================================
# 二階 Markov 的意思：
#
# state = 前兩個音
#
# 例如：
# ("F#4", "G#4")
#
# next_note = 下一個音
#
# table:
# {
#     ("F#4", "G#4"): ["A4", "A4", "B4"],
#     ("G#4", "A4"): ["B4", "C#5"],
# }
# ============================================================

def build_second_order_table(notes):
    """
    建立二階 Markov table。

    輸入：
    notes = ["F#4", "G#4", "A4", ...]

    輸出：
    {
        ("F#4", "G#4"): ["A4", "A4", "B4"],
        ...
    }
    """

    table = {}

    for i in range(len(notes) - 2):
        state = (
            notes[i],
            notes[i + 1]
        )

        next_note = notes[i + 2]

        if state not in table:
            table[state] = []

        table[state].append(next_note)

    return table


# ============================================================
# 5. 工具：取得 pitch class
# ============================================================
# "F#4" -> "F#"
# "C#5" -> "C#"
# ============================================================

def pitch_class(note_name):
    """
    取得不含八度的音名。

    例：
    "F#4" -> "F#"
    """

    return m21.note.Note(note_name).pitch.name


# ============================================================
# 6. Chord-guided choice
# ============================================================
# 原本 Markov：
#
# candidates = ["G#4", "A4", "B4"]
# random.choice(candidates)
#
# 現在：
#
# 如果目前和弦是 F#m = F# A C#
#
# 則 A4 會被加權，因為 A 是 F#m 的和弦音。
# ============================================================

def choose_next_note_chord_guided(candidates, chord_name):
    """
    根據目前和弦加權選下一個音。

    輸入：
    candidates:
        Markov table 給出的候選音

    chord_name:
        目前小節的和弦，例如 "F#m"

    回傳：
        選出的下一個音，例如 "A4"
    """

    chord_tones = CHORD_TONES[chord_name]

    weighted = []

    for note_name in candidates:
        # 每個候選至少出現一次
        weighted.append(note_name)

        # 如果候選音屬於當前和弦，增加權重
        if pitch_class(note_name) in chord_tones:
            weighted.extend([note_name] * 4)

    return random.choice(weighted)


# ============================================================
# 7. 產生一小節旋律
# ============================================================
# v4 / v5 之後：
# 一小節不再固定四個四分音符。
#
# 它會先從 rhythm.py 選節奏：
#
# [1, 1, 1, 1]
# 或
# [0.5, 0.5, 1, 1, 1]
#
# 然後依照這個 pattern 產生音。
# ============================================================

def generate_measure_markov(
    chord_name,
    current_state,
    markov_table
):
    """
    產生一小節旋律。

    輸入：
    chord_name:
        目前和弦，例如 "F#m"

    current_state:
        二階 Markov 的目前狀態，例如
        ("F#4", "G#4")

    markov_table:
        build_second_order_table() 建出的 table

    回傳：
    measure:
        [
            {"pitch": "A4", "duration": 1.0},
            {"pitch": "B4", "duration": 0.5},
            ...
        ]

    current_state:
        更新後的 Markov state
    """

    measure = []

    rhythm_pattern = choose_rhythm_pattern()

    for duration in rhythm_pattern:

        # 如果目前狀態不存在於 table
        # 就隨機找一個 state 重新開始
        if current_state not in markov_table:
            current_state = random.choice(
                list(markov_table.keys())
            )

        candidates = markov_table[current_state]

        next_note = choose_next_note_chord_guided(
            candidates,
            chord_name
        )

        measure.append({
            "pitch": next_note,
            "duration": float(duration),
        })

        current_state = (
            current_state[1],
            next_note
        )

    return measure, current_state


# ============================================================
# 8. 建立完整 Markov 資源
# ============================================================
# 這個函式很重要。
#
# 外部程式只要呼叫：
#
# resources = build_markov_resources()
#
# 就會得到：
#
# {
#     "bach": bach_score,
#     "soprano": soprano_part,
#     "training_melody": [...],
#     "markov_table": {...},
#     "start_state": (...),
# }
# ============================================================

def build_markov_resources(corpus_id="bach/bwv66.6"):
    """
    一次完成：
    1. 讀 Bach
    2. 取 soprano
    3. 抽 notes
    4. 建 Markov table
    5. 建 start_state

    回傳 dict，方便 hierarchical.py 使用。
    """

    bach = load_bach_chorale(corpus_id)

    soprano = get_soprano_part(bach)

    training_melody = extract_notes(soprano)

    if len(training_melody) < 3:
        raise ValueError(
            "Training melody must contain at least 3 notes."
        )

    markov_table = build_second_order_table(
        training_melody
    )

    start_state = (
        training_melody[0],
        training_melody[1]
    )

    return {
        "bach": bach,
        "soprano": soprano,
        "training_melody": training_melody,
        "markov_table": markov_table,
        "start_state": start_state,
    }


# ============================================================
# Debug / 測試用
# ============================================================

def print_markov_summary(resources):
    """
    印出 Markov 資源摘要。
    """

    print("Markov Resources Summary")
    print("------------------------")

    print("Training melody length:")
    print(len(resources["training_melody"]))

    print()
    print("Training melody sample:")
    print(resources["training_melody"][:20])

    print()
    print("Number of Markov states:")
    print(len(resources["markov_table"]))

    print()
    print("Start state:")
    print(resources["start_state"])
    