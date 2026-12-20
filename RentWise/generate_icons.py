
from PIL import Image, ImageDraw
import os

folder = "assets"
os.makedirs(folder, exist_ok=True)

categories = [
    ("electronics.png", "#2878E8", "ELECTRONICS"),
    ("vehicles.png", "#16A36A", "VEHICLES"),
    ("properties.png", "#E99A24", "PROPERTIES"),
    ("events.png", "#9146D8", "EVENTS"),
    ("tools.png", "#E74765", "TOOLS"),
    ("other.png", "#079DBB", "OTHER")
]

for filename, color, title in categories:

    img = Image.new("RGBA", (400, 300), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Background
    draw.rounded_rectangle(
        (20, 20, 380, 280),
        radius=35,
        fill=color
    )

    # Glossy effect
    draw.rounded_rectangle(
        (35, 35, 365, 150),
        radius=25,
        fill="#FFFFFF"
    )

    # Main 3D-style object
    if title == "ELECTRONICS":
        draw.rounded_rectangle(
            (105, 65, 295, 180),
            radius=12,
            fill="#2563EB"
        )
        draw.rectangle(
            (120, 80, 280, 160),
            fill="#93C5FD"
        )
        draw.polygon(
            [(85, 190), (315, 190), (280, 215), (120, 215)],
            fill="#1E3A8A"
        )

    elif title == "VEHICLES":
        draw.rounded_rectangle(
            (75, 110, 325, 185),
            radius=25,
            fill="#EF4444"
        )
        draw.polygon(
            [(125, 110), (165, 70), (250, 70), (290, 110)],
            fill="#FCA5A5"
        )
        for x in [125, 275]:
            draw.ellipse(
                (x-25, 165, x+25, 215),
                fill="#172033"
            )
            draw.ellipse(
                (x-12, 178, x+12, 202),
                fill="#CBD5E1"
            )

    elif title == "PROPERTIES":
        draw.polygon(
            [(75, 135), (200, 55), (325, 135)],
            fill="#92400E"
        )
        draw.rectangle(
            (100, 130, 300, 215),
            fill="#FDE68A"
        )
        draw.rectangle(
            (175, 160, 225, 215),
            fill="#92400E"
        )
        draw.rectangle(
            (120, 145, 160, 180),
            fill="#60A5FA"
        )
        draw.rectangle(
            (240, 145, 280, 180),
            fill="#60A5FA"
        )

    elif title == "EVENTS":
        draw.rectangle(
            (75, 85, 325, 110),
            fill="#7C3AED"
        )
        for x in [100, 200, 300]:
            draw.ellipse(
                (x-15, 110, x+15, 145),
                fill="#FDE047"
            )
        draw.rectangle(
            (110, 165, 290, 185),
            fill="#FFFFFF"
        )
        draw.rectangle(
            (125, 185, 140, 225),
            fill="#E2E8F0"
        )
        draw.rectangle(
            (260, 185, 275, 225),
            fill="#E2E8F0"
        )

    elif title == "TOOLS":
        draw.rounded_rectangle(
            (130, 65, 270, 205),
            radius=20,
            fill="#FACC15"
        )
        draw.rectangle(
            (155, 45, 245, 75),
            fill="#334155"
        )
        draw.rectangle(
            (185, 205, 215, 235),
            fill="#475569"
        )

    else:
        draw.polygon(
            [(100, 110), (200, 65), (300, 110), (200, 155)],
            fill="#60A5FA"
        )
        draw.polygon(
            [(100, 110), (200, 155), (200, 230), (100, 185)],
            fill="#2563EB"
        )
        draw.polygon(
            [(200, 155), (300, 110), (300, 185), (200, 230)],
            fill="#1D4ED8"
        )

    # Save image
    img.save(os.path.join(folder, filename))

print("All 6 RentWise icons created successfully!")
