# main.py
from medical_data_visualizer import draw_cat_plot, draw_heat_map

# Draw and save categorical plot
cat_fig = draw_cat_plot()
cat_fig.savefig("catplot.png")

# Draw and save heat map
heat_fig = draw_heat_map()
heat_fig.savefig("heatmap.png")
