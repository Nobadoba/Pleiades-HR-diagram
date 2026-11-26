import matplotlib.pyplot as plt
import csv
from matplotlib.colors import LinearSegmentedColormap

plt.style.use('dark_background')

fig, ax = plt.subplots()  # Create a figure containing a single Axes.

x = []
y = []

# relevant rows in csv document appended to empty lists
with open('pleides.csv', 'r') as csvfile:
    plots = csv.reader(csvfile, delimiter=',')
    next(plots)
    for row in plots:
        if row[9] == '':
            pass
        else:
            x.append(float(row[9]))
            y.append(float(row[8]))


data = (x, y)

# Axis set-up
ax.set_title('Pleiades Hertzsprung-Russell Diagram')
ax.set_ylabel("Apparent G-band magnitude")
ax.set_xlabel("$G_{bp}-G_{rp}$")

# Creates colour map
star_colors = ['#003799', '#88F6FF', '#C4FCFF', '#DAFFFE', '#FFFDC3', '#FFFD2E', '#FFA800', '#F9712F', '#C20000']
hr_cmap = LinearSegmentedColormap.from_list('stellar_blackbody', star_colors)

# Create scatter plot
ax.scatter(data[0], data[1], c = data[0], cmap=hr_cmap, s=10)  # Plot some data on the Axes.
ax.yaxis.set_inverted(True)
plt.show()
