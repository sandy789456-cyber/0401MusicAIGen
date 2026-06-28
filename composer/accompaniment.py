# ============================================================
# accompaniment.py
#
# Accompaniment Layer
#
# 這個檔案只負責：
# 根據和弦產生左手伴奏。
#
# 支援四種伴奏型：
#
# 1. block
#    整小節一個和弦
#
# 2. broken
#    分解和弦：Root -> Third -> Fifth -> Third
#
# 3. alberti
#    Alberti Bass：Root -> Fifth -> Third -> Fifth
#
# 4. waltz
#    華爾滋型：低音 + 和弦 + 和弦
#
# 回傳內容：
# 一個 music21 物件列表。
#
# 可能是：
# - m21.note.Note
# - m21.chord.Chord
# ============================================================

import music21 as m21


# ============================================================
# 伴奏型：Block Chord
# ============================================================
# 整小節一個和弦。
#
# 例如 C major:
# C E G 同時彈 4 拍
# ============================================================

def make_block_accompaniment(chord_notes):
    events = []

    c = m21.chord.Chord(chord_notes)
    c.quarterLength = 4

    events.append(c)

    return events


# ============================================================
# 伴奏型：Broken Chord
# ============================================================
# 分解和弦。
#
# 例如 C major:
# C E G E
#
# 每個音 1 拍。
# ============================================================

def make_broken_accompaniment(chord_notes):
    events = []

    root = chord_notes[0]
    third = chord_notes[1]
    fifth = chord_notes[2]

    pattern = [
        root,
        third,
        fifth,
        third
    ]

    for pitch in pattern:
        n = m21.note.Note(pitch)
        n.quarterLength = 1
        events.append(n)

    return events


# ============================================================
# 伴奏型：Alberti Bass
# ============================================================
# 古典常見伴奏型。
#
# 例如 C major:
# C G E G
#
# 也就是：
# Root -> Fifth -> Third -> Fifth
# ============================================================

def make_alberti_accompaniment(chord_notes):
    events = []

    root = chord_notes[0]
    third = chord_notes[1]
    fifth = chord_notes[2]

    pattern = [
        root,
        fifth,
        third,
        fifth
    ]

    for pitch in pattern:
        n = m21.note.Note(pitch)
        n.quarterLength = 1
        events.append(n)

    return events


# ============================================================
# 伴奏型：Waltz
# ============================================================
# 華爾滋感。
#
# 這裡雖然仍放在 4/4 小節內，
# 但效果是：
#
# 低音 1 拍
# 和弦 1.5 拍
# 和弦 1.5 拍
#
# 總長：
# 1 + 1.5 + 1.5 = 4 拍
# ============================================================

def make_waltz_accompaniment(chord_notes):
    events = []

    root = chord_notes[0]
    third = chord_notes[1]
    fifth = chord_notes[2]

    bass = m21.note.Note(root)
    bass.quarterLength = 1
    events.append(bass)

    chord1 = m21.chord.Chord([
        third,
        fifth
    ])
    chord1.quarterLength = 1.5
    events.append(chord1)

    chord2 = m21.chord.Chord([
        third,
        fifth
    ])
    chord2.quarterLength = 1.5
    events.append(chord2)

    return events


# ============================================================
# 統一入口
# ============================================================
# 外部只需要呼叫：
#
# accompaniment_for_measure(
#     ["C3", "E3", "G3"],
#     style="alberti"
# )
#
# 不需要知道內部是哪個函式。
# ============================================================

def accompaniment_for_measure(
    chord_notes,
    style="alberti"
):
    if style == "block":
        return make_block_accompaniment(chord_notes)

    if style == "broken":
        return make_broken_accompaniment(chord_notes)

    if style == "alberti":
        return make_alberti_accompaniment(chord_notes)

    if style == "waltz":
        return make_waltz_accompaniment(chord_notes)

    raise ValueError(
        f"Unknown accompaniment style: {style}"
    )


# ============================================================
# Debug / 測試用
# ============================================================

def describe_accompaniment(events):
    """
    把 accompaniment events 印成容易讀的文字。
    """

    descriptions = []

    for ev in events:
        if isinstance(ev, m21.note.Note):
            descriptions.append(
                f"Note({ev.nameWithOctave}, {ev.quarterLength})"
            )

        elif isinstance(ev, m21.chord.Chord):
            descriptions.append(
                f"Chord({ev.pitchNames}, {ev.quarterLength})"
            )

        else:
            descriptions.append(str(ev))

    return descriptions

