

from palette import colors
from palette import colors2
from palette import colors3

# colors["gold"] = (255, 215, 0) 
# colors["navy"] = (0, 0, 128)



print("######## Printing colors ########## ")
print(colors["orange"][1])
print(colors["teal"])

print(colors.keys())
print(colors2.values())
print(colors3.items())

for name, color in colors.items():
    print(name, color)


def high_red(color_dict):
    """Return the names of colors whose red channel is above 200."""
    names = []
    for name, color in color_dict.items():
        if color[0] > 200:
            names.append(name)
    return names
print(high_red(colors))
print(f"How many colors high_red keeps: {len(high_red(colors))}")





def high_red_short(color_dict):
    """Return the names of colors whose red channel is above 200."""
    return [name for name, color in color_dict.items() if color[0] > 200]

print(high_red_short(colors) == high_red(colors))







def high_green(color_dict):
    """Return the names of colors whose green channel is above 128."""
    names = []
    for name, color in color_dict.items():
        if color[1] > 128:
            names.append(name)
    return names

print(high_green(colors))
print(f"How many colors high green keep: {len(high_green(colors))}")



def high_green_short(color_dict):
    """ Return the names of colors whose green channel is above 128. """
    return [name for name , color in color_dict.items() if color[1] > 128 ]

print(high_green_short(colors))
print(high_green_short(colors) == high_green(colors))





def dark_colors(color_dict):
    """ Return the names of colors whose the channels add up to less than 300"""
    names = []
    for name, color in color_dict.items():
        if sum(color) < 300:
            names.append(name)
    return names

print(dark_colors(colors))
print(f"How many colors dark colors keep: {len(dark_colors(colors))}")



