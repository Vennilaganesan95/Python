# List of pixels represented as (R, G, B) tuples
pixels = [
    (255, 0, 0),   # Red
    (0, 255, 0),   # Green
    (0, 0, 255),   # Blue
    (255, 0, 0),   # Red
    (255, 255, 0), # Yellow
    (0, 255, 0),   # Green
    (255, 0, 0),   # Red
    (0, 0, 255),   # Blue
]

# 1. Count how many pixels match a specific color (e.g., red)
red = (255, 0, 0)
red_count = pixels.count(red)
print(f"Number of red pixels: {red_count}")

# 2. Slice the pixel list to analyze a subregion (e.g., first 5 pixels)
subregion = pixels[:5]
print("\nSubregion pixels:", subregion)

# 3. Return dominant colors using frequency count
from collections import Counter

color_counts = Counter(pixels)
dominant_colors = color_counts.most_common()  # list of (color, count) tuples

print("\nDominant colors and their counts:")
for color, count in dominant_colors:
    print(f"Color {color}: {count} times")
