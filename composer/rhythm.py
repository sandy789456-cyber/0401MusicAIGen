# ============================================================
# rhythm.py
#
# Rhythm Layer
#
# 這個檔案只負責「節奏」。
#
# 目前功能：
# 1. 從 config.py 讀取 RHYTHM_PATTERNS
# 2. 隨機選一個 rhythm pattern
# 3. 檢查 rhythm pattern 是否剛好等於 4 拍
#
# 之後如果要做：
# - 節奏變奏
# - 依段落選不同節奏
# - 學習 Bach 節奏
#
# 都可以從這個檔案擴充。
# ============================================================

import random

from composer.config import RHYTHM_PATTERNS


# ============================================================
# 檢查節奏型是否正確
# ============================================================
# 每一個 rhythm pattern 應該加總為 4 拍。
#
# 例如：
#
# [1, 1, 1, 1]
# = 4 拍
#
# [0.5, 0.5, 1, 1, 1]
# = 4 拍
#
# 如果加總不是 4，MusicXML 可能會小節不整齊。
# ============================================================

def validate_rhythm_pattern(pattern, beats_per_measure=4):
    total = sum(pattern)

    return abs(total - beats_per_measure) < 0.0001


# ============================================================
# 檢查所有 rhythm patterns
# ============================================================

def validate_all_rhythm_patterns():
    invalid_patterns = []

    for pattern in RHYTHM_PATTERNS:
        if not validate_rhythm_pattern(pattern):
            invalid_patterns.append(pattern)

    return invalid_patterns


# ============================================================
# 選擇一組節奏
# ============================================================
# 這就是 Rhythm Layer 的主要函式。
#
# 回傳例子：
#
# [1, 1, 1, 1]
#
# 或
#
# [0.5, 0.5, 1, 1, 1]
# ============================================================

def choose_rhythm_pattern():
    invalid_patterns = validate_all_rhythm_patterns()

    if invalid_patterns:
        raise ValueError(
            f"Invalid rhythm patterns found: {invalid_patterns}"
        )

    return random.choice(RHYTHM_PATTERNS)


# ============================================================
# Debug / 測試用
# ============================================================
# 這個函式不是主程式必要功能。
# 只是方便你確認 rhythm.py 是否正常。
# ============================================================

def print_rhythm_patterns():
    print("Rhythm Patterns")
    print("---------------")

    for pattern in RHYTHM_PATTERNS:
        print(pattern, "sum =", sum(pattern))


        