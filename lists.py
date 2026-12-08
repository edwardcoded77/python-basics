
from rich.console import Console

console = Console(highlight=False)


orange = (255, 165, 50)
print(orange)
print("red channel: ", orange [0])
print(orange[0])
print(len(orange))


x = 0 
for c in orange:
    x = x + c 
    print(x)




teal = [0, 128, 128]



def show (name, color):
    """Print a color's name and channels, in that color."""
    r, g, b = color
    style=f"rgb({r}, {g}, {b})"
    console.print(name, style=style)


def brightness(color):
    """Return the channels of one color added together."""
    total = 0
    for channel in color:
        total = total + channel
    return total


print(brightness(orange))
print(sum(orange))
console.print("orange", style="rgb(255,165,0)")
console.print("teal", style="rgb(0,128,128)")
console.print("jade", style="rgb(98,187,193)")

console.print("\nMonochromatic palette (color2):")
for name, color in color2:
    show(name, color)

console.print("\nTertiary palette (color3):")
for name, color in color3:
    show(name, color)




def dim(color):
    """Return the color at half strength, in whole numbers."""
    dimmed = []
    for channel in color:
        dimmed.append(channel // 2)
    return dimmed


console.print("dim orange", dim(orange))
console.print("dim teal", dim(teal))



def lighten(color):
    """Return the color at double strength, in whole numbers."""
    lightened = []
    for channel in color:
        lightened.append(channel * 2)
    return lightened  


console.print("lighten orange", lighten(orange))
console.print("lighten teal", lighten(teal))


def invert(color):
    """ Return the color with each RGB channel reversed."""
    inverted = []
    for channel in color:
        inverted.append(255 - channel)
    return inverted

console.print("invert orange", invert(orange))
console.print("invert teal", invert(teal))


from_ai = [255 - c for c in orange]
print(invert(orange) == from_ai)



def darken (color):
    """Reduce each color channel to a quarter of its value."""
    quarter_color = []
    for channel in color:
        quarter_color.append(channel // 4)
    return quarter_color

console.print("darken orange", darken(orange))
console.print("darken teal", darken(teal))
