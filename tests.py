def clamp(n):
    """Return n kept between 0 and 255."""
    if n < 0:
        return 0
    elif n > 255:
        return 255
    else:
        return n


assert clamp(300) == 255
print("All tests passed.")


def invert(color):
    """Return the opposite color: each channel taken away from 255."""
    inverted = []
    for channel in color:
        inverted.append(255 - channel)
    return inverted

assert clamp(300) == 255
assert clamp(-40) == 0
assert clamp(128) == 128
assert invert([255, 127, 80]) == [0, 128, 175]

print("All tests passed.")



def darken (color):
    """Reduce each color channel to a quarter of its value."""
    quarter_color = []
    for channel in color:
        quarter_color.append(channel // 4)
    return quarter_color



# console.print("darken orange", darken(orange))
# console.print("darken teal", darken(teal))



def darken01(color, amount):
    """Reduce each color channel by the given amount."""
    darkened = []

    for channel in color:
        darkened.append(channel - amount)

    return darkened

assert darken01([200, 100, 50], 50) == [150, 50, 0]
assert darken01([255, 255, 255], 55) == [200, 200, 200]
# assert darken01([20, 100, 50], 50) == [0, 50, 0]

print("All tests passed!")



