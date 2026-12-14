
import math



red = (255, 0, 0)
green = (0, 255, 0)
blue = (0, 0, 255)
yellow = (255, 255, 0)
orange = (255, 165, 0)
purple = (128, 0, 128)
teal = (0, 128, 128)

for channel in red:
    print(channel)

for channel in green:
    print(channel)


total = 0
for channel in teal:
    total = total +  (channel**2)

print(math.sqrt(total))


def distance_2d(p, q):
    """Return the straight-line distance between two 2D points."""
    dx = q[0] - p[0]
    dy = q[1] - p[1]
    return math.sqrt(dx**2 + dy**2)

print(distance_2d((0, 0) ,(3, 4)))




def distance(c1,c2):
    total = 0
    for color1, color2 in zip(c1, c2):
        diff = color1 - color2
        sqrd = diff**2
        total = total + sqrd
        result = math.sqrt(total)
    return result

print(distance(red,green))
print(distance(red,yellow))
print(distance(red,red))
print(distance(orange,yellow))






point1 = [1, 1]
point2 = [5, 4]


def distance_2d(point1, point2):
    dx = point1[0] - point2[0]  # distance on x axis  ex: 1-5  = (-4) sq = 16
    dy = point1[1] - point2[1]  # distance on y axis  ex: 1-4  = (-3) sq = 9 

    result = math.sqrt(dx**2 + dy**2)
    return result

print(distance_2d(point1,point2))

print("yellow vs orange")
print(distance_2d((255,255), (255,165) ))


print("green vs orange")
print(distance_2d((0,255), (255,165) ))

print("red vs orange")
print(distance_2d((255,0), (255,165) ))





colors = {
    "red": (255, 0, 0),
    "green": (0, 255, 0),
    "blue": (0, 0, 255),
    "yellow": (255, 255, 0),
    "orange": (255, 165, 0),
    "purple": (128, 0, 128),
    "teal": (0, 128, 128),
    "coral": (255, 127, 80),
}


teal  = (0, 128, 128),
coral = (255, 127, 80),

def distance_3d(p, q):
    """Return the straight-line distance between two 3D points."""
    dx = q[0] - p[0]
    dy = q[1] - p[1]
    dz = q[2] - p[2]
    # add the third step, dz, and put its square under the square root too
    return math.sqrt( dx**2 + dy**2 + dz**2)

print(distance_3d(colors["red"], colors["red"]))
print(distance_3d(colors["red"], colors["green"]))
print(distance_3d(colors["red"], colors["blue"]))
print(distance_3d(colors["red"], colors["yellow"]))
print(distance_3d(colors["red"], colors["orange"]))
print(distance_3d(colors["red"], colors["purple"]))
print(distance_3d(colors["red"], colors["teal"]))
print(distance_3d(colors["red"], colors["coral"]))
print(distance_3d(colors["red"], colors["green"]))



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


print ("#### Every Distance from Red ###########")
red = colors["red"]
for name, color in colors.items():
    d = distance_3d(red, color)
    print(f"{name}: {d:.1f}")



print("######## function returns distance list ########## ")
def distances_from(target, color_dict):
    """Return the distance from target to every color, rounded to one decimal."""
    distances = []
    for name, color in color_dict.items():
        d = distance_3d(target, color)
        distances.append(round(d, 1))
    return distances

print(distances_from(red , colors))



limit = 200
red_value = colors["red"]
close_to_red = []
for color_name , color_value in colors.items():
    dist = distance_3d(red_value, color_value)
    if dist < limit and dist !=0:
        close_to_red.append(color_name)


print("****These colors are close to red****")
for c in close_to_red:
    print(c)


print("****These colors are close to blue****")
limit = 200
blue_value = colors["blue"]
close_to_blue = []
for color_name , color_value in colors.items():
    dist = distance_3d(blue_value, color_value)
    if dist < limit and dist !=0:
        close_to_blue.append(color_name)

for c in close_to_blue:
    print(c)