
# ==================================
# 測試config的讀取
# ==================================

# from composer.config import *

# print(FORM)

# print()

# print(SECTION_HARMONY)

# print()

# print(RHYTHM_PATTERNS)


# ==================================
# 測試rhythm的讀取
# ==================================

# from composer.rhythm import (
#     choose_rhythm_pattern,
#     print_rhythm_patterns,
#     validate_all_rhythm_patterns,
# )

# print_rhythm_patterns()

# print()
# print("Invalid patterns:")
# print(validate_all_rhythm_patterns())

# print()
# print("Random rhythm pattern:")
# print(choose_rhythm_pattern())



# ==================================
# 測試rhythm的讀取
# ==================================

# from composer.variation import vary_theme

# theme = [
#     {"pitch": "F#4", "duration": 1.0},
#     {"pitch": "G#4", "duration": 1.0},
#     {"pitch": "A4", "duration": 1.0},
#     {"pitch": "C#5", "duration": 1.0},
# ]

# print("Original Theme:")
# print(theme)

# print()
# print("Neighbor Variation:")
# print(
#     vary_theme(
#         theme,
#         style="neighbor"
#     )
# )

# print()
# print("Rhythm Variation:")
# print(
#     vary_theme(
#         theme,
#         style="rhythm"
#     )
# )

# print()
# print("Ornament Variation:")
# print(
#     vary_theme(
#         theme,
#         style="ornament"
#     )
# )

# print()
# print("Sequence Variation:")
# print(
#     vary_theme(
#         theme,
#         style="sequence"
#     )
# )


# ==================================
# 測試accompaniment的讀取
# ==================================

# from composer.accompaniment import (
#     accompaniment_for_measure,
#     describe_accompaniment,
# )

# chord_notes = ["C3", "E3", "G3"]

# styles = [
#     "block",
#     "broken",
#     "alberti",
#     "waltz",
# ]

# for style in styles:
#     print()
#     print("=" * 40)
#     print(style)

#     events = accompaniment_for_measure(
#         chord_notes,
#         style=style
#     )

#     descriptions = describe_accompaniment(events)

#     for d in descriptions:
#         print(d)



# ==================================
# 測試markov的讀取
# ==================================


# from composer.markov import (
#     build_markov_resources,
#     print_markov_summary,
#     generate_measure_markov,
# )

# resources = build_markov_resources()

# print_markov_summary(resources)

# current_state = resources["start_state"]
# markov_table = resources["markov_table"]

# print()
# print("Generate one measure with F#m:")
# measure, current_state = generate_measure_markov(
#     chord_name="F#m",
#     current_state=current_state,
#     markov_table=markov_table
# )

# print(measure)

# print()
# print("New state:")
# print(current_state)


# ==================================
# 測試dynamics的讀取
# ==================================

# from composer.dynamics import (
#     get_dynamic_mark,
#     get_right_velocity,
#     get_left_velocity,
#     print_dynamics_summary,
# )

# print_dynamics_summary()

# print()
# print("Single test:")
# print("A:", get_dynamic_mark("A"))
# print("B right velocity:", get_right_velocity("B"))
# print("A_RETURN left velocity:", get_left_velocity("A_RETURN"))



# ==================================
# 測試score_builder的讀取
# ==================================

# from composer.score_builder import build_and_export_score

# # 假資料：兩小節旋律
# full_song = [
#     {"pitch": "F#4", "duration": 1.0},
#     {"pitch": "G#4", "duration": 1.0},
#     {"pitch": "A4", "duration": 1.0},
#     {"pitch": "C#5", "duration": 1.0},

#     {"pitch": "D4", "duration": 1.0},
#     {"pitch": "F#4", "duration": 1.0},
#     {"pitch": "A4", "duration": 1.0},
#     {"pitch": "F#4", "duration": 1.0},
# ]

# full_harmony = [
#     "F#m",
#     "D",
# ]

# full_sections = [
#     "A",
#     "A",
# ]

# midi_path, musicxml_path = build_and_export_score(
#     full_song=full_song,
#     full_harmony=full_harmony,
#     full_sections=full_sections,
#     tempo=90,
#     accompaniment_style="alberti",
#     output_basename="output/test_score",
#     title="Score Builder Test",
# )

# print("Output complete:")
# print(midi_path)
# print(musicxml_path)


# ==================================
# 測試hierarchical的讀取
# ==================================

from composer.hierarchical import generate_piece

midi_path, musicxml_path = generate_piece(
    variation_style="neighbor",
    accompaniment_style="alberti",
    tempo=90,
    output_basename="output/generated_neighbor_alberti",
)

print()
print("Output complete:")
print(midi_path)
print(musicxml_path)


