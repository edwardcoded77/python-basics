def at_least_red(color_dict, min_red):
    """Return the names of colors whose red channel is at least min_red."""
    names = []
    for name in color_dict:
        red_channel = color_dict[name][0]
        if red_channel >= min_red:
            names.append(name)
    return names


cutoff = int(input("Minimum red (0-255)? "))
print("Matching colors:", at_least_red(colors, cutoff))


def at_least_blue(color_dict, min_blue):
  names = []
  for name in color_dict:
    blue_channel = color_dict[name][2]
    if blue_channel >= min_blue:
      names.append(name)
  return names


cutoff = int(input("Minimum blue (0-255)? "))
print("Matching colors: ", at_least_blue(colors, cutoff))