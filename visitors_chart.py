import matplotlib.pyplot as plt
import numpy as np

months = ['07/2019', '08/2019', '09/2019', '10/2019', '11/2019']
searches = [50, 53, 59, 56, 62]
direct = [39, 47, 42, 51, 51]
social_media = [70, 80, 90, 87, 92]

bar_width = 0.25
x = np.arange(len(months))

plt.figure(figsize=(10, 6))

bars1 = plt.bar(x - bar_width, searches, width=bar_width, label='Searches', color='#00bfff')
bars2 = plt.bar(x, direct, width=bar_width, label='Direct', color='#ffd700')
bars3 = plt.bar(x + bar_width, social_media, width=bar_width, label='Social Media', color='#ff1493')

plt.xlabel('months', fontsize=12)
plt.ylabel('visitors\nin thousands', fontsize=12, rotation=0, labelpad=40)
plt.title('Visitors by web traffic sources', fontsize=14)
plt.xticks(x, months, fontsize=10)
plt.legend(fontsize=10)
plt.grid(axis='y', linestyle='--', alpha=0.7)

# Add value labels on top of bars
def add_values(bars):
    for bar in bars:
        height = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width() / 2,  # X position: center of the bar
            height + 1,                         # Y position: a little above the bar
            str(height),                        # Text to display
            ha='center',                       # Horizontal alignment
            va='bottom',                       # Vertical alignment
            fontsize=10
        )

add_values(bars1)
add_values(bars2)
add_values(bars3)

plt.tight_layout()
plt.savefig("visitors_chart.png")
plt.show()
