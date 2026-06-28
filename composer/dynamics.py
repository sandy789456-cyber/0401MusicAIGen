# ============================================================
# dynamics.py
#
# Dynamics Layer
#
# 這個檔案只負責：
# 1. 根據 section label 取得樂譜力度記號
# 2. 根據 section label 取得右手 MIDI velocity
# 3. 根據 section label 取得左手 MIDI velocity
#
# section label 例子：
#
# "A"
# "A2"
# "B"
# "A_RETURN"
#
# 音樂設計：
#
# A        = mf  中強，主題穩定出現
# A2       = mp  稍弱，像主題變奏
# B        = f   較強，形成對比與推進
# A_RETURN = p   較弱，回歸與收束
# ============================================================

from composer.config import (
    DYNAMIC_BY_SECTION,
    RIGHT_VELOCITY_BY_SECTION,
    LEFT_VELOCITY_BY_SECTION,
)


# ============================================================
# 取得 dynamic mark
# ============================================================
# 回傳 MusicXML / 樂譜上的力度符號。
#
# 例如：
# "mf"
# "mp"
# "f"
# "p"
# ============================================================

def get_dynamic_mark(section_label):
    """
    根據段落名稱取得力度記號。

    若找不到 section_label，預設回傳 "mf"。
    """

    return DYNAMIC_BY_SECTION.get(
        section_label,
        "mf"
    )


# ============================================================
# 取得右手 velocity
# ============================================================
# velocity 是 MIDI 播放音量。
#
# 數字越大，聲音越大。
#
# 常見範圍：
# 40 = 較弱
# 80 = 中強
# 100 = 很強
# ============================================================

def get_right_velocity(section_label):
    """
    根據段落名稱取得右手 velocity。

    若找不到 section_label，預設 80。
    """

    return RIGHT_VELOCITY_BY_SECTION.get(
        section_label,
        80
    )


# ============================================================
# 取得左手 velocity
# ============================================================

def get_left_velocity(section_label):
    """
    根據段落名稱取得左手 velocity。

    若找不到 section_label，預設 45。
    """

    return LEFT_VELOCITY_BY_SECTION.get(
        section_label,
        45
    )


# ============================================================
# 套用 velocity 到 music21 事件
# ============================================================
# ev 可能是：
# - m21.note.Note
# - m21.chord.Chord
#
# 這兩種都有 volume.velocity。
# ============================================================

def apply_velocity(event, velocity):
    """
    對 music21 的 note 或 chord 套用 velocity。
    """

    event.volume.velocity = velocity

    return event


# ============================================================
# Debug / 測試用
# ============================================================

def print_dynamics_summary():
    """
    印出所有段落的力度設定。
    """

    labels = [
        "A",
        "A2",
        "B",
        "A_RETURN",
    ]

    print("Dynamics Summary")
    print("----------------")

    for label in labels:
        print(
            label,
            "dynamic =",
            get_dynamic_mark(label),
            "right_velocity =",
            get_right_velocity(label),
            "left_velocity =",
            get_left_velocity(label),
        )


        