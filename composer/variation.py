# ============================================================
# variation.py
#
# Variation Layer
#
# 這個檔案只負責：
# 把 A 段主題轉成 A' 段變奏。
#
# 支援四種變奏：
#
# 1. neighbor
#    鄰近音變奏
#
# 2. rhythm
#    節奏變奏
#
# 3. ornament
#    裝飾音變奏
#
# 4. sequence
#    模進變奏
#
# theme 的資料格式：
#
# [
#     {
#         "pitch": "F#4",
#         "duration": 1.0,
#     },
#     {
#         "pitch": "G#4",
#         "duration": 0.5,
#     },
# ]
# ============================================================

import random
import copy
import music21 as m21


# ============================================================
# f# minor scale
#
# 我們目前的 Bach 範例是 f# minor。
# 這裡用來找鄰近音。
# ============================================================

SCALE_F_SHARP_MINOR = [
    "F#",
    "G#",
    "A",
    "B",
    "C#",
    "D",
    "E",
]


# ============================================================
# 工具函式：組合音名
# ============================================================

def make_note_name(pitch_class, octave):
    """
    pitch_class = "F#"
    octave = 4

    回傳：
    "F#4"
    """

    return f"{pitch_class}{octave}"


# ============================================================
# 工具函式：找鄰近音
# ============================================================

def nearest_scale_neighbors(note_name):
    """
    找出某個音在 f# minor 裡的上下鄰近音。

    例如：
    A4

    在 f# minor:
    F# G# A B C# D E

    A 的鄰近音是：
    G# 和 B

    所以回傳：
    ["G#4", "B4"]
    """

    n = m21.note.Note(note_name)

    pc = n.pitch.name
    octave = n.pitch.octave

    if pc not in SCALE_F_SHARP_MINOR:
        return [note_name]

    index = SCALE_F_SHARP_MINOR.index(pc)

    neighbors = []

    if index > 0:
        lower_pc = SCALE_F_SHARP_MINOR[index - 1]
        neighbors.append(
            make_note_name(lower_pc, octave)
        )

    if index < len(SCALE_F_SHARP_MINOR) - 1:
        upper_pc = SCALE_F_SHARP_MINOR[index + 1]
        neighbors.append(
            make_note_name(upper_pc, octave)
        )

    if not neighbors:
        return [note_name]

    return neighbors


# ============================================================
# 工具函式：移調
# ============================================================

def transpose_note_safe(note_name, semitones):
    """
    把 note_name 移動 semitones 半音。

    例如：
    "F#4", +2

    可能得到：
    "G#4"

    這裡用 music21 處理升降記號。
    """

    n = m21.note.Note(note_name)

    n.transpose(
        semitones,
        inPlace=True
    )

    return n.pitch.nameWithOctave


# ============================================================
# Variation 1: Neighbor Variation
# ============================================================
# 特色：
# - 最像原本 A 段
# - 只改少量弱拍音
# - 適合做 A'
# ============================================================

def variation_neighbor(theme, change_prob=0.20):
    """
    鄰近音變奏。

    規則：
    1. 不改最後一個音
    2. 只改弱位置，例如 index 1, 3, 5...
    3. 以 change_prob 機率修改
    4. 修改成 f# minor 裡的鄰近音
    """

    varied = copy.deepcopy(theme)

    for i in range(len(varied)):

        is_last_note = i == len(varied) - 1
        is_weak_position = i % 2 == 1

        if is_last_note:
            continue

        if is_weak_position and random.random() < change_prob:

            current_pitch = varied[i]["pitch"]

            neighbors = nearest_scale_neighbors(
                current_pitch
            )

            varied[i]["pitch"] = random.choice(
                neighbors
            )

    return varied


# ============================================================
# Variation 2: Rhythm Variation
# ============================================================
# 特色：
# - 音高大多保留
# - 改節奏
# - 讓 A' 有呼吸變化
# ============================================================

def variation_rhythm(theme, split_prob=0.20):
    """
    節奏變奏。

    做法：
    把部分 1 拍音拆成兩個 0.5 拍。

    原本：
    A4, duration 1.0

    變成：
    A4, duration 0.5
    B4, duration 0.5
    """

    varied = []

    for i, event in enumerate(theme):

        is_last_note = i == len(theme) - 1

        if is_last_note:
            varied.append(
                copy.deepcopy(event)
            )
            continue

        if (
            event["duration"] == 1.0
            and random.random() < split_prob
        ):

            first = copy.deepcopy(event)
            second = copy.deepcopy(event)

            first["duration"] = 0.5
            second["duration"] = 0.5

            neighbors = nearest_scale_neighbors(
                event["pitch"]
            )

            second["pitch"] = random.choice(
                neighbors
            )

            varied.append(first)
            varied.append(second)

        else:
            varied.append(
                copy.deepcopy(event)
            )

    return varied


# ============================================================
# Variation 3: Ornament Variation
# ============================================================
# 特色：
# - 加裝飾音
# - 比 rhythm variation 更華麗
# ============================================================

def variation_ornament(theme, ornament_prob=0.15):
    """
    裝飾音變奏。

    在某些音前面加短鄰近音。

    原本：
    A4, duration 1.0

    變成：
    G#4, duration 0.25
    A4, duration 0.75
    """

    varied = []

    for i, event in enumerate(theme):

        is_first_note = i == 0
        is_last_note = i == len(theme) - 1

        if is_first_note or is_last_note:
            varied.append(
                copy.deepcopy(event)
            )
            continue

        if (
            event["duration"] >= 1.0
            and random.random() < ornament_prob
        ):

            neighbors = nearest_scale_neighbors(
                event["pitch"]
            )

            ornament = {
                "pitch": random.choice(neighbors),
                "duration": 0.25,
            }

            main_note = copy.deepcopy(event)

            main_note["duration"] = (
                event["duration"] - 0.25
            )

            varied.append(ornament)
            varied.append(main_note)

        else:
            varied.append(
                copy.deepcopy(event)
            )

    return varied


# ============================================================
# Variation 4: Sequence Variation
# ============================================================
# 特色：
# - 整段旋律上移或下移
# - 變化最大
# - 有時候會比較像新段落
# ============================================================

def variation_sequence(theme):
    """
    模進變奏。

    將整段旋律移高或移低 2 個半音。
    最後一個音不改，保留終止感。
    """

    varied = copy.deepcopy(theme)

    semitones = random.choice(
        [2, -2]
    )

    for i in range(len(varied)):

        is_last_note = i == len(varied) - 1

        if is_last_note:
            continue

        varied[i]["pitch"] = transpose_note_safe(
            varied[i]["pitch"],
            semitones
        )

    return varied


# ============================================================
# Dispatcher
# ============================================================
# 統一入口。
#
# 外部程式只要呼叫：
#
# vary_theme(theme, style="neighbor")
#
# 不需要知道內部哪個函式在做事。
# ============================================================

def vary_theme(theme, style="neighbor"):

    if style == "neighbor":
        return variation_neighbor(theme)

    if style == "rhythm":
        return variation_rhythm(theme)

    if style == "ornament":
        return variation_ornament(theme)

    if style == "sequence":
        return variation_sequence(theme)

    raise ValueError(
        f"Unknown variation style: {style}"
    )

