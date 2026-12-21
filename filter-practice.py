def high_green(color_dict):
    """Return the names of the colors whose green channel is at least 128."""
    names = []
    for name, color in color_dict.items():
        if color[1] >= 128:
            names.append(name)
    return names


colors = {
    "red": (255, 0, 0),
    "green": (0, 255, 0),
    "blue": (0, 0, 255),
    "yellow": (255, 255, 0),
    "orange": (255, 165, 0),
    "teal": (0, 128, 128),
}

colors2 = {
    "yellow": (255, 255, 0),
    "green": (0,  255, 0),
    "cyan": (0, 255, 255)
}

colors3 = {
    "tea_green":   (193, 215, 174),
    "willow_green": (140, 192, 132),
    "pearl beige":  (236, 142, 176),
    "grey olive":   (150, 142, 133),
    "oxford navy": (13, 44, 84),
}

assert high_green(colors) == ["green", "yellow", "orange", "teal"]
assert high_green(colors2) == [ "yellow", "green", "cyan"]
assert high_green(colors3) == ["tea_green", "willow_green", "pearl beige","grey olive"]
print("All tests passed.")