"""
Configuration module for the Sistema Inteligente de Comunicación Funcional.
Defines style constants, color palettes, spacing, typography, and path settings.
"""
import os

# Root directory of the source code
SRC_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Database configuration
DB_DIR = os.path.join(SRC_DIR, "database")
DB_PATH = os.path.join(DB_DIR, "communication_board.db")

# Assets configuration
ASSETS_DIR = os.path.join(SRC_DIR, "assets")
IMAGES_DIR = os.path.join(ASSETS_DIR, "images")

# Ensure directories exist
os.makedirs(DB_DIR, exist_ok=True)
os.makedirs(IMAGES_DIR, exist_ok=True)

# ACCESIBILITY & DESIGN CONSTANTS (Apt for Motor & Cognitive difficulties)
FONT_NAME = "Roboto"  # Standard clean sans-serif in Kivy
GRID_SPACING = 16       # Generous spacing to avoid accidental taps
GRID_PADDING = 20       # Frame padding
TILE_RADIUS = [15, 15, 15, 15]  # Rounded corners for cards

# Helper function to convert Hex to RGBA float [0.0, 1.0] for Kivy
def hex_to_rgba(hex_str, alpha=1.0):
    hex_str = hex_str.lstrip('#')
    lv = len(hex_str)
    if lv == 6:
        r, g, b = tuple(int(hex_str[i:i+2], 16) for i in (0, 2, 4))
    elif lv == 3:
        r, g, b = tuple(int(hex_str[i]*2, 16) for i in (0, 1, 2))
    else:
        r, g, b = (255, 255, 255)
    return (r / 255.0, g / 255.0, b / 255.0, alpha)

# Theme Palette (Soft, therapeutic, and high contrast)
COLOR_BACKGROUND = hex_to_rgba("#F3F4F6")  # Light gray background
COLOR_TEXT_PRIMARY = hex_to_rgba("#1F2937")  # Dark charcoal text
COLOR_BORDER = hex_to_rgba("#D1D5DB")  # Neutral border
COLOR_HIGHLIGHT = hex_to_rgba("#2563EB")  # Blue feedback highlight for selected item
COLOR_WHITE = hex_to_rgba("#FFFFFF")
COLOR_PHRASE_BAR_BG = hex_to_rgba("#FFFFFF")

# Soft therapeutic pastel colors for each category to help cognitive association
CATEGORY_COLORS = {
    "Emociones": {
        "bg": hex_to_rgba("#FEF3C7"),       # Soft warm amber
        "border": hex_to_rgba("#F59E0B"),   # Darker amber
        "text": hex_to_rgba("#78350F")      # High contrast brown text
    },
    "Alimentación": {
        "bg": hex_to_rgba("#D1FAE5"),       # Soft mint green
        "border": hex_to_rgba("#10B981"),   # Darker green
        "text": hex_to_rgba("#065F46")      # High contrast dark green text
    },
    "Necesidades": {
        "bg": hex_to_rgba("#DBEAFE"),       # Soft sky blue
        "border": hex_to_rgba("#3B82F6"),   # Darker blue
        "text": hex_to_rgba("#1E3A8A")      # High contrast dark blue text
    },
    "Actividades": {
        "bg": hex_to_rgba("#F3E8FF"),       # Soft lilac/purple
        "border": hex_to_rgba("#A855F7"),   # Darker purple
        "text": hex_to_rgba("#581C87")      # High contrast dark purple text
    },
    "Familia": {
        "bg": hex_to_rgba("#FCE7F3"),       # Soft rose pink
        "border": hex_to_rgba("#EC4899"),   # Darker pink
        "text": hex_to_rgba("#701A75")      # High contrast dark magenta text
    },
    "Dolor": {
        "bg": hex_to_rgba("#FEE2E2"),       # Soft alarm red/pink
        "border": hex_to_rgba("#EF4444"),   # Darker red
        "text": hex_to_rgba("#7F1D1D")      # High contrast dark red text
    },
    "Rutinas": {
        "bg": hex_to_rgba("#E0F2FE"),       # Soft teal
        "border": hex_to_rgba("#0EA5E9"),   # Darker teal
        "text": hex_to_rgba("#0369A1")      # High contrast dark teal text
    },
    "Volver": { # For navigation buttons
        "bg": hex_to_rgba("#E5E7EB"),       # Neutral gray
        "border": hex_to_rgba("#9CA3AF"),   # Darker gray
        "text": hex_to_rgba("#374151")      # Dark gray text
    }
}

# Default styling for undefined categories
DEFAULT_CATEGORY_STYLE = {
    "bg": hex_to_rgba("#FFFFFF"),
    "border": hex_to_rgba("#9CA3AF"),
    "text": hex_to_rgba("#1F2937")
}

def get_category_style(category_name):
    """Returns the color dictionary for the given category."""
    return CATEGORY_COLORS.get(category_name, DEFAULT_CATEGORY_STYLE)
