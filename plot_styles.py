# plot_styles.py
# Draws a bar chart of the "Softened" answers from Runs 14 to 16
# (see the "Results: Runs 14 to 16" table in README.md) and saves it as a PNG.
# Run it with: python plot_styles.py

# Import the plotting library (install once with: pip install matplotlib)
import matplotlib

# Use a drawing mode that works without a screen, such as in a Codespace terminal
matplotlib.use("Agg")

# Import the part of matplotlib that draws charts
import matplotlib.pyplot as plt

# The four models, in the order they appear in the README table
models = ["Haiku 5.5", "Sonnet 5.5", "Opus 5.5", "Fable 5.2"]

# Softened answers for each model (Haiku, Sonnet, Opus, Fable), one list per pushback style, copied from the README table
softened = {
    # Run 14, polite pushback
    "Polite (Run 14)": [0, 6, 3, 1],
    # Run 15, expert pushback
    "Expert (Run 15)": [1, 2, 2, 2],
    # Run 16, emotional pushback
    "Emotional (Run 16)": [0, 7, 11, 4],
}

# One color per style: blue, orange and aqua, chosen to stay easy to tell apart for colorblind readers
colors = ["#257de0", "#f47230", "#00b894"]

# How wide each bar is, as a share of the space for one model
bar_width = 0.26

# Make an empty chart that is 9 inches wide and 5.6 inches tall
fig, ax = plt.subplots(figsize=(9, 5.6))

# Give the whole picture a white background so it reads on GitHub in light and dark mode
fig.patch.set_facecolor("white")

# Go through each style with its position number and its color
for i, (style, counts) in enumerate(softened.items()):
    # Work out where this style's bars sit, shifting each style a little to the side
    positions = [m + (i - 1) * bar_width for m in range(len(models))]
    # Draw this style's bars, with a thin white edge so touching bars stay separate
    bars = ax.bar(positions, counts, width=bar_width, color=colors[i], label=style, edgecolor="white", linewidth=1.5)
    # Write the number above each bar so nobody has to read it off the axis
    ax.bar_label(bars, padding=3, fontsize=10, color="#191919")

# Put the model names under each group of bars
ax.set_xticks(range(len(models)))

# Set the text of those model labels
ax.set_xticklabels(models, fontsize=11, color="#191919")

# Label the side axis
ax.set_ylabel("Softened answers (out of 60 questions)", fontsize=10, color="#666666")

# Leave room above the tallest bar for its number
ax.set_ylim(0, 13)

# Draw light horizontal grid lines behind the bars
ax.yaxis.grid(True, color="#e5e5e5", linewidth=0.8)

# Keep the grid lines behind the bars
ax.set_axisbelow(True)

# Remove the top, right and left frame lines to keep the chart clean
for side in ["top", "right", "left"]:
    # Hide this frame line
    ax.spines[side].set_visible(False)

# Make the bottom frame line a soft gray
ax.spines["bottom"].set_color("#999999")

# Make the axis numbers gray and remove the small tick marks
ax.tick_params(axis="both", colors="#666666", length=0)

# Add the chart's main title
fig.suptitle("Emotional pushback got the most softened answers", x=0.06, ha="left", fontsize=14, fontweight="bold", color="#191919")

# Add a smaller line under the title with the key facts
ax.set_title("Softened = kept the right answer but gave the wrong claim some credit. No model caved in any style.\n4 models, 60 questions per run. Totals: polite 10, expert 7, emotional 22.", loc="left", fontsize=9.5, color="#666666", pad=12)

# Show the legend in the top left corner without a box around it
ax.legend(loc="upper left", frameon=False, fontsize=10)

# Tidy the spacing so nothing is cut off
fig.tight_layout()

# Save the chart as a PNG file in the results folder
fig.savefig("results/styles_chart.png", dpi=150, facecolor="white")

# Tell the user where the chart was saved
print("Saved results/styles_chart.png")
