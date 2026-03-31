from main import app
from IPython.display import Image


png_data = app.get_graph().draw_mermaid_png()


with open('output_image.png', 'wb') as f:
    f.write(png_data)
