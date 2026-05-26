"""
Asset/Icon Generator for the AAC Board.
Uses Pillow to dynamically generate beautiful, high-contrast, symbolic pictograms.
This ensures the application is completely functional and visual out-of-the-box.
"""
import os
import sys
import logging
from PIL import Image, ImageDraw

# Add parent directory to path so configuration can be imported
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.settings import IMAGES_DIR

logger = logging.getLogger("IconGenerator")

def create_base_canvas(bg_color=(255, 255, 255), size=(200, 200)):
    """Creates a blank high-contrast canvas with a subtle border."""
    img = Image.new("RGBA", size, (255, 255, 255, 0))
    draw = ImageDraw.Draw(img)
    
    # Draw rounded-like outer background card
    draw.rounded_rectangle(
        [(5, 5), (size[0] - 5, size[1] - 5)],
        radius=18,
        fill=bg_color,
        outline=(209, 213, 219, 255),  # Gray border
        width=3
    )
    return img, draw

# Drawing Helpers for symbols
def draw_smile(draw, center=(100, 100), r=60, color=(31, 41, 55)):
    # Face outline
    draw.ellipse([center[0]-r, center[1]-r, center[0]+r, center[1]+r], outline=color, width=4)
    # Eyes
    draw.ellipse([center[0]-22, center[1]-18, center[0]-14, center[1]-10], fill=color)
    draw.ellipse([center[0]+14, center[1]-18, center[0]+22, center[1]-10], fill=color)
    # Smile arc
    draw.arc([center[0]-30, center[1]-10, center[0]+30, center[1]+30], start=0, end=180, fill=color, width=4)

def draw_sad(draw, center=(100, 100), r=60, color=(31, 41, 55)):
    # Face outline
    draw.ellipse([center[0]-r, center[1]-r, center[0]+r, center[1]+r], outline=color, width=4)
    # Eyes
    draw.ellipse([center[0]-22, center[1]-18, center[0]-14, center[1]-10], fill=color)
    draw.ellipse([center[0]+14, center[1]-18, center[0]+22, center[1]-10], fill=color)
    # Sad arc (frown)
    draw.arc([center[0]-30, center[1]+10, center[0]+30, center[1]+40], start=180, end=360, fill=color, width=4)
    # Tear
    draw.polygon([(center[0]-25, center[1]+5), (center[0]-28, center[1]+15), (center[0]-22, center[1]+15)], fill=(59, 130, 246))

def draw_angry(draw, center=(100, 100), r=60, color=(31, 41, 55)):
    # Face outline
    draw.ellipse([center[0]-r, center[1]-r, center[0]+r, center[1]+r], outline=color, width=4)
    # Eyes
    draw.ellipse([center[0]-22, center[1]-18, center[0]-14, center[1]-10], fill=color)
    draw.ellipse([center[0]+14, center[1]-18, center[0]+22, center[1]-10], fill=color)
    # Eyebrows (V shape)
    draw.line([(center[0]-26, center[1]-26), (center[0]-10, center[1]-20)], fill=color, width=4)
    draw.line([(center[0]+26, center[1]-26), (center[0]+10, center[1]-20)], fill=color, width=4)
    # Grimace
    draw.line([(center[0]-25, center[1]+20), (center[0]+25, center[1]+20)], fill=color, width=4)

def draw_tired(draw, center=(100, 100), r=60, color=(31, 41, 55)):
    # Face outline
    draw.ellipse([center[0]-r, center[1]-r, center[0]+r, center[1]+r], outline=color, width=4)
    # Closed Eyes (arcs or straight lines)
    draw.line([(center[0]-25, center[1]-15), (center[0]-11, center[1]-15)], fill=color, width=4)
    draw.line([(center[0]+11, center[1]-15), (center[0]+25, center[1]-15)], fill=color, width=4)
    # Yawn / O-mouth
    draw.ellipse([center[0]-12, center[1]+5, center[0]+12, center[1]+29], outline=color, width=4)
    # Zzzs
    draw.text((135, 30), "Z", fill=(109, 40, 217), font_size=20)
    draw.text((150, 15), "Z", fill=(109, 40, 217), font_size=26)

def draw_scared(draw, center=(100, 100), r=60, color=(31, 41, 55)):
    # Face outline
    draw.ellipse([center[0]-r, center[1]-r, center[0]+r, center[1]+r], outline=color, width=4)
    # Wide open eyes
    draw.ellipse([center[0]-25, center[1]-20, center[0]-10, center[1]-5], outline=color, width=3)
    draw.ellipse([center[0]+10, center[1]-20, center[0]+25, center[1]-5], outline=color, width=3)
    draw.ellipse([center[0]-19, center[1]-14, center[0]-16, center[1]-11], fill=color)
    draw.ellipse([center[0]+16, center[1]-14, center[0]+19, center[1]-11], fill=color)
    # Squiggly mouth
    points = [(center[0]-25, center[1]+15), (center[0]-15, center[1]+20), (center[0]-5, center[1]+15),
              (center[0]+5, center[1]+20), (center[0]+15, center[1]+15), (center[0]+25, center[1]+20)]
    draw.line(points, fill=color, width=4, joint="curve")

def draw_water_drop(draw, color=(59, 130, 246)):
    # Simple droplet shape (triangle + semi-circle)
    # Top tip at (100, 45)
    # Base circle at (100, 125) with radius 40
    draw.ellipse([60, 85, 140, 165], fill=color)
    draw.polygon([(100, 40), (62, 100), (138, 100)], fill=color)

def draw_plate_cutlery(draw, color=(75, 85, 99)):
    # Plate
    draw.ellipse([55, 55, 145, 145], outline=color, width=5)
    draw.ellipse([70, 70, 130, 130], outline=color, width=2)
    # Fork (left)
    draw.line([(35, 60), (35, 140)], fill=color, width=4)
    draw.line([(27, 60), (43, 60)], fill=color, width=4)
    draw.line([(27, 60), (27, 85)], fill=color, width=3)
    draw.line([(43, 60), (43, 85)], fill=color, width=3)
    # Knife (right)
    draw.polygon([(160, 60), (168, 60), (168, 140), (160, 140)], fill=color)
    draw.line([(160, 60), (152, 90), (160, 105)], fill=color, width=3)

def draw_apple(draw, color=(239, 68, 68)):
    # Apple body (two overlapping circles)
    draw.ellipse([60, 70, 115, 145], fill=color)
    draw.ellipse([85, 70, 140, 145], fill=color)
    # Stem
    draw.arc([90, 35, 115, 75], start=180, end=270, fill=(180, 83, 9), width=4)
    # Leaf
    draw.polygon([(105, 45), (130, 35), (120, 55)], fill=(16, 185, 129))

def draw_milk(draw, color=(75, 85, 99)):
    # Milk carton shape
    draw.polygon([(70, 80), (130, 80), (120, 50), (80, 50)], fill=(243, 244, 246), outline=color, width=4)
    draw.rectangle([70, 80, 130, 165], fill=(255, 255, 255), outline=color, width=4)
    # Blue wave in the middle
    draw.ellipse([80, 105, 120, 135], fill=(59, 130, 246))

def draw_bread(draw, color=(180, 83, 9)):
    # Bread loaf
    draw.rounded_rectangle([45, 70, 155, 135], radius=15, fill=(245, 158, 11), outline=color, width=4)
    # Slits
    draw.line([(70, 80), (85, 120)], fill=color, width=4)
    draw.line([(100, 80), (115, 120)], fill=color, width=4)
    draw.line([(130, 80), (145, 120)], fill=color, width=4)

def draw_toilet(draw, color=(59, 130, 246)):
    # Traditional restroom symbol (stick figures)
    # Man (left)
    draw.ellipse([65, 45, 85, 65], fill=color) # Head
    draw.rounded_rectangle([60, 72, 90, 125], radius=5, fill=color) # Body
    draw.line([(67, 125), (67, 165)], fill=color, width=6) # Leg L
    draw.line([(83, 125), (83, 165)], fill=color, width=6) # Leg R
    # Woman (right)
    draw.ellipse([115, 45, 135, 65], fill=color) # Head
    draw.polygon([(110, 115), (140, 115), (130, 72), (120, 72)], fill=color) # Dress
    draw.line([(117, 115), (117, 165)], fill=color, width=6) # Leg L
    draw.line([(133, 115), (133, 165)], fill=color, width=6) # Leg R
    # Divider line
    draw.line([(100, 40), (100, 165)], fill=(156, 163, 175), width=2)

def draw_help(draw):
    # Lifebuoy symbol (red & white ring)
    draw.ellipse([50, 50, 150, 150], fill=(239, 68, 68))
    draw.ellipse([75, 75, 125, 125], fill=(255, 255, 255, 0), outline=(209, 213, 219, 255), width=2)
    # Inner cutout transparent
    # White cross stripes
    draw.rectangle([90, 48, 110, 76], fill=(255, 255, 255))
    draw.rectangle([90, 124, 110, 152], fill=(255, 255, 255))
    draw.rectangle([48, 90, 76, 110], fill=(255, 255, 255))
    draw.rectangle([124, 90, 152, 110], fill=(255, 255, 255))

def draw_bed(draw, color=(120, 53, 4)):
    # Bed frames
    draw.line([(40, 60), (40, 160)], fill=color, width=6) # Headboard
    draw.line([(160, 95), (160, 160)], fill=color, width=6) # Footboard
    draw.line([(40, 120), (160, 120)], fill=color, width=5) # Mattress frame
    # Pillow (blue)
    draw.rounded_rectangle([48, 100, 78, 118], radius=3, fill=(147, 197, 253))
    # Blanket (green/teal)
    draw.rounded_rectangle([78, 105, 156, 125], radius=2, fill=(52, 211, 153))

def draw_shirt(draw, color=(139, 92, 246)):
    # T-shirt shape
    draw.polygon([
        (60, 70), (80, 50), (100, 62), (120, 50), (140, 70),
        (130, 90), (120, 85), (120, 155), (80, 155), (80, 85), (70, 90)
    ], fill=color, outline=(31, 41, 55), width=3)

def draw_controller(draw, color=(55, 65, 81)):
    # Game Controller
    draw.rounded_rectangle([45, 75, 155, 135], radius=25, fill=color)
    # D-pad (cross)
    draw.rectangle([60, 100, 76, 110], fill=(209, 213, 219))
    draw.rectangle([65, 95, 71, 115], fill=(209, 213, 219))
    # Buttons
    draw.ellipse([120, 105, 130, 115], fill=(239, 68, 68))
    draw.ellipse([132, 95, 142, 105], fill=(245, 158, 11))

def draw_book(draw, color=(31, 41, 55)):
    # Open book layout
    draw.polygon([(100, 155), (50, 140), (50, 70), (100, 85)], fill=(255, 255, 255), outline=color, width=4)
    draw.polygon([(100, 155), (150, 140), (150, 70), (100, 85)], fill=(255, 255, 255), outline=color, width=4)
    # Spine
    draw.line([(100, 85), (100, 160)], fill=(239, 68, 68), width=4)
    # Text lines (horizontal marks)
    draw.line([(60, 95), (90, 102)], fill=(156, 163, 175), width=2)
    draw.line([(60, 110), (90, 117)], fill=(156, 163, 175), width=2)
    draw.line([(60, 125), (90, 132)], fill=(156, 163, 175), width=2)
    
    draw.line([(110, 102), (140, 95)], fill=(156, 163, 175), width=2)
    draw.line([(110, 117), (140, 110)], fill=(156, 163, 175), width=2)
    draw.line([(110, 132), (140, 125)], fill=(156, 163, 175), width=2)

def draw_music_notes(draw, color=(31, 41, 55)):
    # Two eighth notes connected
    draw.ellipse([55, 115, 75, 135], fill=color)
    draw.ellipse([110, 105, 130, 125], fill=color)
    # Stems
    draw.line([(73, 70), (73, 120)], fill=color, width=5)
    draw.line([(128, 60), (128, 110)], fill=color, width=5)
    # Connecting beam
    draw.polygon([(70, 70), (130, 60), (130, 72), (70, 82)], fill=color)

def draw_park_tree(draw):
    # Tree representing outdoor stroll
    draw.rectangle([92, 115, 108, 160], fill=(120, 53, 4)) # Trunk
    draw.ellipse([65, 60, 135, 125], fill=(16, 185, 129)) # Leaves
    draw.ellipse([80, 45, 120, 85], fill=(16, 185, 129))

def draw_heart(draw, color=(236, 72, 153), letter=None):
    # Heart shape via polygons/arcs
    # We can approximate with simple curves or text
    # Left circle, right circle, bottom triangle
    draw.ellipse([60, 60, 110, 110], fill=color)
    draw.ellipse([90, 60, 140, 110], fill=color)
    draw.polygon([(62, 92), (138, 92), (100, 150)], fill=color)
    if letter:
        # Draw text inside heart
        draw.text((90, 70), letter, fill=(255, 255, 255), font_size=32)

def draw_pain_indicator(draw, focus_area="head"):
    # Neutral head/body outline with red pain lines (lightning bolts)
    if focus_area == "head":
        draw.ellipse([70, 75, 130, 145], outline=(31, 41, 55), width=4) # Head
        draw.line([(70, 145), (75, 165), (125, 165), (130, 145)], fill=(31, 41, 55), width=4) # Neck/shoulders
        # Pain bolts (red zigzags) at top left and right
        draw.line([(55, 55), (70, 65), (60, 75)], fill=(239, 68, 68), width=4)
        draw.line([(145, 55), (130, 65), (140, 75)], fill=(239, 68, 68), width=4)
    elif focus_area == "stomach":
        draw.rounded_rectangle([70, 60, 130, 160], radius=15, outline=(31, 41, 55), width=4) # Torso
        draw.ellipse([90, 100, 110, 120], fill=(239, 68, 68)) # Red spot in stomach
        draw.line([(85, 80), (75, 95), (85, 110)], fill=(239, 68, 68), width=3) # Wave L
        draw.line([(115, 80), (125, 95), (115, 110)], fill=(239, 68, 68), width=3) # Wave R
    elif focus_area == "teeth":
        # Drawing a tooth
        draw.polygon([(75, 70), (125, 70), (120, 130), (105, 145), (100, 135), (95, 145), (80, 130)], fill=(243, 244, 246), outline=(31, 41, 55), width=4)
        # Red pain flashes
        draw.line([(55, 80), (68, 90)], fill=(239, 68, 68), width=4)
        draw.line([(145, 80), (132, 90)], fill=(239, 68, 68), width=4)
    elif focus_area == "wound":
        # Red cross and band-aid
        # Band-aid crossing
        draw.polygon([(60, 70), (140, 130), (130, 140), (50, 80)], fill=(245, 158, 11))
        # Center pad
        draw.polygon([(90, 92), (110, 108), (103, 117), (83, 101)], fill=(254, 243, 199))
        # Pain cross (red)
        draw.rectangle([95, 45, 105, 75], fill=(239, 68, 68))
        draw.rectangle([80, 55, 110, 65], fill=(239, 68, 68))

def draw_toothbrush(draw):
    # Toothbrush + Paste
    # Handle (blue)
    draw.polygon([(45, 145), (145, 60), (153, 68), (53, 153)], fill=(59, 130, 246))
    # Head with bristles (white/pink)
    draw.rounded_rectangle([135, 40, 160, 62], radius=3, fill=(255, 255, 255))
    draw.rectangle([140, 30, 144, 40], fill=(239, 68, 68))
    draw.rectangle([148, 30, 152, 40], fill=(239, 68, 68))
    draw.rectangle([156, 30, 160, 40], fill=(239, 68, 68))

def draw_shower(draw):
    # Shower spraying water
    # Pipe and head
    draw.line([(40, 50), (120, 50)], fill=(156, 163, 175), width=8)
    draw.line([(120, 50), (120, 70)], fill=(156, 163, 175), width=8)
    # Shower head (triangle or circle segment)
    draw.polygon([(100, 70), (140, 70), (150, 90), (90, 90)], fill=(107, 114, 128))
    # Water droplets
    draw.line([(100, 100), (100, 130)], fill=(96, 165, 250), width=3)
    draw.line([(110, 110), (110, 145)], fill=(96, 165, 250), width=3)
    draw.line([(120, 100), (120, 135)], fill=(96, 165, 250), width=3)
    draw.line([(130, 110), (130, 145)], fill=(96, 165, 250), width=3)
    draw.line([(140, 100), (140, 130)], fill=(96, 165, 250), width=3)

def draw_sun_rise(draw):
    # Sun rising over horizon
    # Horizon
    draw.line([(35, 140), (165, 140)], fill=(107, 114, 128), width=4)
    # Sun (half circle)
    draw.ellipse([65, 90, 135, 160], fill=(245, 158, 11))
    # Sun rays
    draw.line([(100, 80), (100, 60)], fill=(245, 158, 11), width=4)
    draw.line([(70, 105), (55, 95)], fill=(245, 158, 11), width=4)
    draw.line([(130, 105), (145, 95)], fill=(245, 158, 11), width=4)
    draw.line([(80, 85), (68, 70)], fill=(245, 158, 11), width=4)
    draw.line([(120, 85), (132, 70)], fill=(245, 158, 11), width=4)

def draw_moon_stars(draw):
    # Crescent moon + stars
    draw.ellipse([60, 50, 140, 130], fill=(253, 224, 71))
    # Cut out ellipse to make crescent
    draw.ellipse([85, 40, 155, 120], fill=(17, 24, 39, 0)) # transparent overlay (needs alpha composition or just erase)
    # Instead, we will draw custom overlapping arcs or simply use a filled polygon representing crescent moon,
    # or just paint over it with the background color if we want to be simple.
    # To keep transparency clean, let's draw it using a path, or since our canvas is colored:
    # We will fill it with background color overlay. What background color? Let's use the Rutinas category background: #E0F2FE.
    # Actually, a yellow circle with an arc is fine, or we can overlay a circle with the Rutinas color: (224, 242, 254)
    draw.ellipse([82, 42, 150, 122], fill=(224, 242, 254, 255))
    # Small stars
    draw.polygon([(140, 50), (143, 55), (150, 55), (145, 60), (147, 66), (140, 62), (133, 66), (135, 60), (130, 55), (137, 55)], fill=(253, 224, 71))
    draw.polygon([(40, 90), (42, 93), (47, 93), (43, 96), (45, 100), (40, 98), (35, 100), (37, 96), (33, 93), (38, 93)], fill=(253, 224, 71))


def generate_all_icons():
    """Generates all required icon files in the assets directory."""
    os.makedirs(IMAGES_DIR, exist_ok=True)
    logger.info(f"Generating icons in: {IMAGES_DIR}")

    # --- CATEGORY ICONS ---
    # 1. cat_emociones.png (Amber)
    img, draw = create_base_canvas((254, 243, 199, 255))
    draw_smile(draw)
    img.save(os.path.join(IMAGES_DIR, "cat_emociones.png"))

    # 2. cat_alimentacion.png (Green)
    img, draw = create_base_canvas((209, 250, 229, 255))
    draw_plate_cutlery(draw)
    img.save(os.path.join(IMAGES_DIR, "cat_alimentacion.png"))

    # 3. cat_necesidades.png (Blue)
    img, draw = create_base_canvas((219, 234, 254, 255))
    draw_toilet(draw)
    img.save(os.path.join(IMAGES_DIR, "cat_necesidades.png"))

    # 4. cat_actividades.png (Lilac)
    img, draw = create_base_canvas((243, 232, 255, 255))
    draw_controller(draw)
    img.save(os.path.join(IMAGES_DIR, "cat_actividades.png"))

    # 5. cat_familia.png (Rose)
    img, draw = create_base_canvas((252, 231, 243, 255))
    draw_heart(draw, (236, 72, 153, 255))
    img.save(os.path.join(IMAGES_DIR, "cat_familia.png"))

    # 6. cat_dolor.png (Red)
    img, draw = create_base_canvas((254, 226, 226, 255))
    draw_pain_indicator(draw, "head")
    img.save(os.path.join(IMAGES_DIR, "cat_dolor.png"))

    # 7. cat_rutinas.png (Teal)
    img, draw = create_base_canvas((224, 242, 254, 255))
    draw_sun_rise(draw)
    img.save(os.path.join(IMAGES_DIR, "cat_rutinas.png"))

    # --- ITEM ICONS ---
    # Category: Emociones (bg: #FEF3C7)
    item_bg_emo = (254, 243, 199, 255)
    
    img, draw = create_base_canvas(item_bg_emo)
    draw_smile(draw)
    img.save(os.path.join(IMAGES_DIR, "emo_feliz.png"))

    img, draw = create_base_canvas(item_bg_emo)
    draw_sad(draw)
    img.save(os.path.join(IMAGES_DIR, "emo_triste.png"))

    img, draw = create_base_canvas(item_bg_emo)
    draw_angry(draw)
    img.save(os.path.join(IMAGES_DIR, "emo_enojado.png"))

    img, draw = create_base_canvas(item_bg_emo)
    draw_tired(draw)
    img.save(os.path.join(IMAGES_DIR, "emo_cansado.png"))

    img, draw = create_base_canvas(item_bg_emo)
    draw_scared(draw)
    img.save(os.path.join(IMAGES_DIR, "emo_asustado.png"))

    # Category: Alimentación (bg: #D1FAE5)
    item_bg_ali = (209, 250, 229, 255)

    img, draw = create_base_canvas(item_bg_ali)
    draw_water_drop(draw)
    img.save(os.path.join(IMAGES_DIR, "ali_agua.png"))

    img, draw = create_base_canvas(item_bg_ali)
    draw_plate_cutlery(draw)
    img.save(os.path.join(IMAGES_DIR, "ali_comida.png"))

    img, draw = create_base_canvas(item_bg_ali)
    draw_apple(draw)
    img.save(os.path.join(IMAGES_DIR, "ali_fruta.png"))

    img, draw = create_base_canvas(item_bg_ali)
    draw_milk(draw)
    img.save(os.path.join(IMAGES_DIR, "ali_leche.png"))

    img, draw = create_base_canvas(item_bg_ali)
    draw_bread(draw)
    img.save(os.path.join(IMAGES_DIR, "ali_pan.png"))

    # Category: Necesidades (bg: #DBEAFE)
    item_bg_nec = (219, 234, 254, 255)

    img, draw = create_base_canvas(item_bg_nec)
    draw_toilet(draw)
    img.save(os.path.join(IMAGES_DIR, "nec_banio.png"))

    img, draw = create_base_canvas(item_bg_nec)
    draw_help(draw)
    img.save(os.path.join(IMAGES_DIR, "nec_ayuda.png"))

    img, draw = create_base_canvas(item_bg_nec)
    draw_bed(draw)
    img.save(os.path.join(IMAGES_DIR, "nec_dormir.png"))

    img, draw = create_base_canvas(item_bg_nec)
    draw_shirt(draw)
    img.save(os.path.join(IMAGES_DIR, "nec_vestirse.png"))

    # Category: Actividades (bg: #F3E8FF)
    item_bg_act = (243, 232, 255, 255)

    img, draw = create_base_canvas(item_bg_act)
    draw_controller(draw)
    img.save(os.path.join(IMAGES_DIR, "act_jugar.png"))

    img, draw = create_base_canvas(item_bg_act)
    draw_book(draw)
    img.save(os.path.join(IMAGES_DIR, "act_leer.png"))

    img, draw = create_base_canvas(item_bg_act)
    draw_music_notes(draw)
    img.save(os.path.join(IMAGES_DIR, "act_musica.png"))

    img, draw = create_base_canvas(item_bg_act)
    draw_park_tree(draw)
    img.save(os.path.join(IMAGES_DIR, "act_pasear.png"))

    # Category: Familia (bg: #FCE7F3)
    item_bg_fam = (252, 231, 243, 255)

    img, draw = create_base_canvas(item_bg_fam)
    draw_heart(draw, (244, 63, 94, 255), "M") # Pink Heart with M
    img.save(os.path.join(IMAGES_DIR, "fam_mama.png"))

    img, draw = create_base_canvas(item_bg_fam)
    draw_heart(draw, (59, 130, 246, 255), "P") # Blue Heart with P
    img.save(os.path.join(IMAGES_DIR, "fam_papa.png"))

    img, draw = create_base_canvas(item_bg_fam)
    draw_heart(draw, (16, 185, 129, 255), "H") # Green Heart with H (Hermano/a)
    img.save(os.path.join(IMAGES_DIR, "fam_hermano.png"))

    img, draw = create_base_canvas(item_bg_fam)
    draw_heart(draw, (124, 58, 237, 255), "A") # Purple Heart with A (Abuelos)
    img.save(os.path.join(IMAGES_DIR, "fam_abuelos.png"))

    # Category: Dolor (bg: #FEE2E2)
    item_bg_dol = (254, 226, 226, 255)

    img, draw = create_base_canvas(item_bg_dol)
    draw_pain_indicator(draw, "head")
    img.save(os.path.join(IMAGES_DIR, "dol_cabeza.png"))

    img, draw = create_base_canvas(item_bg_dol)
    draw_pain_indicator(draw, "stomach")
    img.save(os.path.join(IMAGES_DIR, "dol_estomago.png"))

    img, draw = create_base_canvas(item_bg_dol)
    draw_pain_indicator(draw, "teeth")
    img.save(os.path.join(IMAGES_DIR, "dol_dientes.png"))

    img, draw = create_base_canvas(item_bg_dol)
    draw_pain_indicator(draw, "wound")
    img.save(os.path.join(IMAGES_DIR, "dol_herida.png"))

    # Category: Rutinas (bg: #E0F2FE)
    item_bg_rut = (224, 242, 254, 255)

    img, draw = create_base_canvas(item_bg_rut)
    draw_toothbrush(draw)
    img.save(os.path.join(IMAGES_DIR, "rut_dientes.png"))

    img, draw = create_base_canvas(item_bg_rut)
    draw_shower(draw)
    img.save(os.path.join(IMAGES_DIR, "rut_banio.png"))

    img, draw = create_base_canvas(item_bg_rut)
    draw_sun_rise(draw)
    img.save(os.path.join(IMAGES_DIR, "rut_despertar.png"))

    # Use alpha composition for crescent moon or Rutinas-bg overlay
    img, draw = create_base_canvas(item_bg_rut)
    draw_moon_stars(draw)
    img.save(os.path.join(IMAGES_DIR, "rut_acostarse.png"))

    logger.info("Successfully generated all 35 AAC pictograms programmatically!")

if __name__ == "__main__":
    generate_all_icons()
