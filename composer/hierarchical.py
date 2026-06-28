# ============================================================
# hierarchical.py
#
# Main Composer Engine
#
# 這個檔案負責把所有 Layer 串起來：
#
# 1. Structure Layer
# 2. Harmony Layer
# 3. Markov Melody Layer
# 4. Variation Layer
# 5. Dynamics Section Label
# 6. Score Builder / Export
#
# 外部 main.py 或 Streamlit app.py
# 只需要呼叫 generate_piece()
# ============================================================

import copy

from composer.config import (
    FORM,
    SECTION_HARMONY,
    VARIATION_STYLES,
    ACCOMPANIMENT_STYLES,
    DEFAULT_TEMPO,
)

from composer.markov import (
    build_markov_resources,
    generate_measure_markov,
)

from composer.variation import vary_theme

from composer.score_builder import build_and_export_score


# ============================================================
# 檢查使用者選項是否合法
# ============================================================

def validate_options(
    variation_style,
    accompaniment_style,
):
    """
    確認使用者輸入的 variation_style / accompaniment_style
    是系統支援的選項。

    如果輸入錯字，例如：
    "neighbour"

    就會丟出錯誤。
    """

    if variation_style not in VARIATION_STYLES:
        raise ValueError(
            f"Unknown variation_style: {variation_style}. "
            f"Allowed: {VARIATION_STYLES}"
        )

    if accompaniment_style not in ACCOMPANIMENT_STYLES:
        raise ValueError(
            f"Unknown accompaniment_style: {accompaniment_style}. "
            f"Allowed: {ACCOMPANIMENT_STYLES}"
        )


# ============================================================
# 判斷段落 label
# ============================================================
# FORM = ["A", "A2", "B", "A"]
#
# 第一個 A：
#   label = "A"
#
# 第二個 A：
#   label = "A_RETURN"
#
# A2：
#   label = "A2"
#
# B：
#   label = "B"
#
# 這個 label 主要給 Dynamics Layer 使用。
# ============================================================

def resolve_section_label(
    section_name,
    section_counter,
):
    """
    根據 section_name 與出現次數，
    轉換成 dynamics 用的 section_label。
    """

    if section_name == "A":
        section_counter["A"] += 1

        if section_counter["A"] == 1:
            return "A"

        return "A_RETURN"

    return section_name


# ============================================================
# 產生一個新 section
# ============================================================
# 例如 section_name = "A"
#
# SECTION_HARMONY["A"]:
# ["F#m", "D", "A", "E"]
#
# 對每個和弦產生一小節。
# ============================================================

def build_section(
    section_name,
    current_state,
    markov_table,
):
    """
    建立一個段落。

    回傳：
    section:
        旋律事件 list

    section_harmony:
        每小節和弦 list

    current_state:
        更新後的 Markov state
    """

    harmony = SECTION_HARMONY[section_name]

    section = []
    section_harmony = []

    print()
    print(f"Building section {section_name}")

    for chord_name in harmony:
        measure, current_state = generate_measure_markov(
            chord_name=chord_name,
            current_state=current_state,
            markov_table=markov_table,
        )

        print(
            f"{chord_name} -> "
            f"{[(e['pitch'], e['duration']) for e in measure]}"
        )

        section.extend(measure)
        section_harmony.append(chord_name)

    return section, section_harmony, current_state


# ============================================================
# 套用 Cadence Control
# ============================================================
# 目前簡單做法：
# 最後一個音強制回 F#4
#
# 因為 Bach bwv66.6 分析是 f# minor。
# ============================================================

def apply_cadence_control(full_song):
    """
    修改 full_song 最後一音，讓它回到 F#4。
    """

    if full_song:
        full_song[-1]["pitch"] = "F#4"

    return full_song


# ============================================================
# 核心：生成音樂資料
# ============================================================
# 這個函式只負責生成資料，不負責輸出檔案。
#
# 回傳：
# {
#   "full_song": [...],
#   "full_harmony": [...],
#   "full_sections": [...],
#   "bach_score": bach
# }
# ============================================================

def compose_data(
    variation_style="neighbor",
    corpus_id="bach/bwv66.6",
):
    """
    依照 FORM 生成完整音樂資料。
    """

    resources = build_markov_resources(
        corpus_id=corpus_id
    )

    bach_score = resources["bach"]
    markov_table = resources["markov_table"]
    current_state = resources["start_state"]

    theme_cache = {}
    harmony_cache = {}

    full_song = []
    full_harmony = []
    full_sections = []

    section_counter = {
        "A": 0
    }

    for section_name in FORM:

        section_label = resolve_section_label(
            section_name,
            section_counter
        )

        # --------------------------------------------
        # A2 = A'
        #
        # 不重新生成。
        # 從 A 主題做變奏。
        # --------------------------------------------

        if section_name == "A2":
            print()
            print(
                f"Creating variation A' using {variation_style}"
            )

            if "A" not in theme_cache:
                raise ValueError(
                    "A theme must exist before A2."
                )

            section = vary_theme(
                theme_cache["A"],
                style=variation_style
            )

            section_harmony = copy.deepcopy(
                harmony_cache["A"]
            )

            if len(section) >= 2:
                current_state = (
                    section[-2]["pitch"],
                    section[-1]["pitch"]
                )

        # --------------------------------------------
        # 已經生成過的段落
        #
        # 例如最後的 A：
        # 直接重用第一個 A。
        # --------------------------------------------

        elif section_name in theme_cache:
            print()
            print(f"Reuse section {section_name}")

            section = copy.deepcopy(
                theme_cache[section_name]
            )

            section_harmony = copy.deepcopy(
                harmony_cache[section_name]
            )

            if len(section) >= 2:
                current_state = (
                    section[-2]["pitch"],
                    section[-1]["pitch"]
                )

        # --------------------------------------------
        # 第一次出現的段落
        #
        # 例如 A 第一次出現、B 第一次出現。
        # --------------------------------------------

        else:
            section, section_harmony, current_state = build_section(
                section_name=section_name,
                current_state=current_state,
                markov_table=markov_table,
            )

            theme_cache[section_name] = copy.deepcopy(section)
            harmony_cache[section_name] = copy.deepcopy(section_harmony)

        full_song.extend(section)
        full_harmony.extend(section_harmony)

        for _ in section_harmony:
            full_sections.append(section_label)

    full_song = apply_cadence_control(full_song)

    return {
        "full_song": full_song,
        "full_harmony": full_harmony,
        "full_sections": full_sections,
        "bach_score": bach_score,
    }


# ============================================================
# 最終入口：生成並輸出
# ============================================================
# 這是 main.py / app.py 會呼叫的主要函式。
# ============================================================

def generate_piece(
    variation_style="neighbor",
    accompaniment_style="alberti",
    tempo=DEFAULT_TEMPO,
    output_basename="output/generated",
    corpus_id="bach/bwv66.6",
):
    """
    生成音樂並輸出 MIDI / MusicXML。

    回傳：
    midi_path, musicxml_path
    """

    validate_options(
        variation_style=variation_style,
        accompaniment_style=accompaniment_style,
    )

    data = compose_data(
        variation_style=variation_style,
        corpus_id=corpus_id,
    )

    title = (
        f"Hierarchical Composer "
        f"{variation_style} + {accompaniment_style}"
    )

    midi_path, musicxml_path = build_and_export_score(
        full_song=data["full_song"],
        full_harmony=data["full_harmony"],
        full_sections=data["full_sections"],
        bach_score=data["bach_score"],
        tempo=tempo,
        accompaniment_style=accompaniment_style,
        output_basename=output_basename,
        title=title,
    )

    return midi_path, musicxml_path


# ============================================================
# Debug / 測試用
# ============================================================

def print_composition_summary(data):
    """
    印出 compose_data() 的摘要。
    """

    print()
    print("=" * 50)
    print("Composition Summary")
    print("=" * 50)

    print()
    print("Harmony timeline:")
    print(data["full_harmony"])

    print()
    print("Section timeline:")
    print(data["full_sections"])

    print()
    print("Total melody events:")
    print(len(data["full_song"]))

    