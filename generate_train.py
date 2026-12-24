
from PIL import Image

# Load the 3x3 train storyboard
image = Image.open("train-spritesheet.png.gif").convert("RGB")

width, height = image.size
cols, rows = 3, 3

frame_width = width // cols
frame_height = height // rows

frames = []

# Extract the nine animation frames in sequence
for row in range(rows):
    for col in range(cols):
        left = col * frame_width
        top = row * frame_height

        frame = image.crop((
            left + 2,
            top + 2,
            left + frame_width - 2,
            top + frame_height - 2
        ))

        frames.append(frame)

# Save as a looping animated GIF
frames[0].save(
    "contribution-train.gif",
    save_all=True,
    append_images=frames[1:],
    duration=180,
    loop=0,
    optimize=True,
    disposal=2
)

print("Animated train GIF created successfully!")
