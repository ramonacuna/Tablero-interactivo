"""
BaseScreen for the AAC Application.
Provides common styling and drawing hooks (such as background canvas setup)
for all screens in the application.
"""
from kivy.uix.screenmanager import Screen
from kivy.graphics import Color, Rectangle
from config.settings import COLOR_BACKGROUND

class BaseScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Add background instructions once to canvas.before without clearing it
        with self.canvas.before:
            Color(*COLOR_BACKGROUND)
            self.bg_rect = Rectangle(pos=self.pos, size=self.size)
            
        # Bind pos and size to update the rectangle dimensions dynamically
        self.bind(pos=self.update_background, size=self.update_background)

    def update_background(self, *args):
        """Updates the uniform background rectangle dimensions when screen size/pos changes."""
        self.bg_rect.pos = self.pos
        self.bg_rect.size = self.size
