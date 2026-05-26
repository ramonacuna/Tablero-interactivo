"""
TileButton Widget for Kivy.
A custom, accessible grid button designed for motor-impaired and cognitive-impaired users.
Features rounded corners, custom borders, large visual card layout (image on top, text on bottom),
automatic text wrapping, and high-contrast color scheme.
"""
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.graphics import Color, RoundedRectangle, Line
from kivy.properties import ListProperty, StringProperty
from config.settings import COLOR_HIGHLIGHT

class TileButton(ButtonBehavior, BoxLayout):
    # Kivy properties to allow dynamic binding and updating
    background_color = ListProperty([1, 1, 1, 1])
    border_color = ListProperty([0.7, 0.7, 0.7, 1])
    text_color = ListProperty([0.1, 0.1, 0.1, 1])
    image_source = StringProperty("")

    def __init__(self, text, image_source, bg_color, border_color, text_color, **kwargs):
        # Store original colors for press/release transitions
        self.base_bg_color = bg_color
        self.base_border_color = border_color
        self.base_text_color = text_color
        
        super().__init__(**kwargs)
        
        self.orientation = 'vertical'
        self.padding = [12, 12, 12, 8]  # L, T, R, B padding
        self.spacing = 8
        
        # Initialize properties
        self.background_color = bg_color
        self.border_color = border_color
        self.text_color = text_color
        self.image_source = image_source
        self.text = text

        # 1. Pictogram Image
        self.img = Image(
            source=self.image_source,
            allow_stretch=True,
            keep_ratio=True,
            size_hint=(1, 0.75)
        )
        
        # 2. Text Label
        self.lbl = Label(
            text=self.text,
            font_size='20sp',
            bold=True,
            color=self.text_color,
            halign='center',
            valign='middle',
            size_hint=(1, 0.25)
        )
        # Bind label size to update text wrapping area
        self.lbl.bind(size=self._update_text_wrap)

        # Add child widgets
        self.add_widget(self.img)
        self.add_widget(self.lbl)

        # Bind pos and size to redraw canvas instructions (borders/backgrounds)
        self.bind(pos=self.draw_graphics, size=self.draw_graphics)
        self.bind(background_color=self.draw_graphics, border_color=self.draw_graphics)

    def _update_text_wrap(self, label, size):
        label.text_size = size

    def draw_graphics(self, *args):
        """Draws the rounded background and border dynamically when sizing or positions change."""
        self.canvas.before.clear()
        # Avoid drawing when widget size is too small
        if self.width < 10 or self.height < 10:
            return
        with self.canvas.before:
            # 1. Draw Border Card (Outer filled rounded rectangle)
            Color(*self.border_color)
            RoundedRectangle(
                pos=self.pos,
                size=self.size,
                radius=[15, 15, 15, 15]
            )
            
            # 2. Draw Background Card (Inner filled rounded rectangle)
            Color(*self.background_color)
            RoundedRectangle(
                pos=(self.x + 3, self.y + 3),
                size=(self.width - 6, self.height - 6),
                radius=[12, 12, 12, 12]
            )

    def on_press(self):
        """Tactile feedback: highlight border and dim background."""
        # Highlight border in a strong blue accent, darken background slightly
        self.border_color = COLOR_HIGHLIGHT
        self.background_color = [c * 0.9 for c in self.base_bg_color[:3]] + [1.0]

    def on_release(self):
        """Reset colors to original styling."""
        self.border_color = self.base_border_color
        self.background_color = self.base_bg_color
