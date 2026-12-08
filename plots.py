

import matplotlib.pyplot as plt
from palette import colors, colors2, colors3

def plot_colors(color_dict, filename):
    """Save a 3D picture of named colors, each dot drawn in its own color."""
    fig = plt.figure()
    ax = fig.add_subplot(projection="3d")
    for name, (r, g, b) in color_dict.items():
        ax.scatter(r, g, b, color=(r / 255, g / 255, b / 255), s=120, edgecolors="black")
        ax.text(r, g, b, f" {name}")
    ax.set_xlabel("Red")
    ax.set_ylabel("Green")
    ax.set_zlabel("Blue")
    plt.savefig(filename, dpi=150)
    plt.close()


plot_colors(colors2, "my_color_plot.png")



