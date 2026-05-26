"""
MainScreen for the AAC Board.
Displays the primary categories (Emociones, Alimentación, etc.) in a large grid.
Loads categories dynamically from the database and styles them according to settings.
"""
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.app import App
import os

from screens.base_screen import BaseScreen
from widgets.tile_button import TileButton
from config.settings import GRID_PADDING, GRID_SPACING, get_category_style, IMAGES_DIR

class MainScreen(BaseScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = "main_screen"
        
        # Main layout container
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        # Title/Header (Accessible, clear label)
        self.header = Label(
            text="¿Qué quieres decir? Selecciona una categoría:",
            font_size='24sp',
            bold=True,
            color=(0.15, 0.2, 0.25, 1),
            size_hint_y=None,
            height=50,
            halign='left',
            valign='middle'
        )
        self.header.bind(size=self._update_header_wrap)
        layout.add_widget(self.header)

        # Dynamic Grid for categories
        # Cols = 4 is ideal for landscape tablets. Spacing avoids mis-clicks.
        self.grid = GridLayout(
            cols=4,
            spacing=GRID_SPACING,
            padding=GRID_PADDING
        )
        layout.add_widget(self.grid)
        self.add_widget(layout)

    def _update_header_wrap(self, instance, size):
        instance.text_size = size

    def load_categories(self, categories):
        """Loads categories dynamically into the grid."""
        self.grid.clear_widgets()
        
        for cat in categories:
            cat_name = cat["name"]
            icon_filename = cat["icon_path"]
            icon_path = os.path.join(IMAGES_DIR, icon_filename)
            
            # Retrieve style configuration for this category
            style = get_category_style(cat_name)
            
            # Create the accessible TileButton
            btn = TileButton(
                text=cat_name,
                image_source=icon_path,
                bg_color=style["bg"],
                border_color=style["border"],
                text_color=style["text"],
                size_hint=(1, 1)
            )
            
            # Bind the button press event
            btn.bind(on_release=self._make_callback(cat["id"], cat_name))
            self.grid.add_widget(btn)

    def _make_callback(self, cat_id, name):
        """Returns a callback function for the button release."""
        def callback(instance):
            app = App.get_running_app()
            if hasattr(app, "switch_to_category"):
                app.switch_to_category(cat_id, name)
        return callback
