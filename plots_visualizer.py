import matplotlib.pyplot as plt
from palette import colors, colors2, colors3


def plot_color_bars(color_dict, filename):
    """Save a bar chart with each bar in its actual RGB color."""

    names = list(color_dict.keys())

    brightness = [
        sum(color) for color in color_dict.values()
    ]

    
    bar_colors = []
    for color in color_dict.values():
        normalized = (
            color[0] / 255,
            color[1] / 255,
            color[2] / 255,
        )

        bar_colors.append(normalized)

    plt.figure(figsize=(10, 6))
    plt.bar(names, brightness, color=bar_colors, edgecolor="black")

    plt.title("RGB Color Channel Totals")
    plt.xlabel("Color Names")
    plt.ylabel("Total RGB Values")

    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig(filename, dpi=150)
    plt.close()

    print(f"Chart saved successfully: {filename}")


plot_color_bars(colors, "my_color_bar.png")
plot_color_bars(colors3, "Tertiary_palette_bar.png")