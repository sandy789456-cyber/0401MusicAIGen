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


