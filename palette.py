from PIL import Image

def get_image_data(image_path):
    img = Image.open(image_path)
    img = img.resize((100, 100))
    img = img.convert('RGB')
    return list(img.get_flattened_data())

def rgb_to_hex(rgb_tuple):
    return '#{:02x}{:02x}{:02x}'.format(*rgb_tuple)

def extract_simple_palette(pixels, num_colors=8):
    sorted_pixels = sorted(pixels, key=lambda p: sum(p))
    palette = []
    step = len(sorted_pixels) // num_colors

    for i in range(0, len(sorted_pixels), step):
        palette.append(sorted_pixels[i])
        if len(palette) >= num_colors:
            break
    return palette

path = "/home/vm/Downloads/test.png"
pixel_list = get_image_data(path)
colors = extract_simple_palette(pixel_list, num_colors=16)

for c in colors:
    print(rgb_to_hex(c).upper())
