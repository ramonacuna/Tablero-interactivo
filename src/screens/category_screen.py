"""
CategoryScreen for the AAC Board.
Displays the individual communication cards (pictograms) for a selected category.
Includes a header with an accessible "Volver" navigation button.
Tiles are loaded dynamically from SQLite, sorted by usage frequency.
Tapping a tile displays its phrase, speaks it via TTS, and records database stats.
"""
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.graphics import Color, RoundedRectangle
from kivy.app import App
import os

from screens.base_screen import BaseScreen
from widgets.tile_button import TileButton
from widgets.speech_manager import SpeechManager
from config.settings import GRID_PADDING, GRID_SPACING, get_category_style, IMAGES_DIR

class NavButton(Button):
    """A custom styled back/navigation button to maintain the premium interface aesthetic."""
    def __init__(self, text, bg_color, text_color, **kwargs):
        super().__init__(**kwargs)
        self.text = text
        self.bold = True
        self.font_size = '20sp'
        self.color = text_color
        self.background_color = [0, 0, 0, 0]  # Transparent default Kivy background
        self.background_normal = ""
        self.base_bg = bg_color
        self.current_bg = list(bg_color)
        
        self.bind(pos=self.draw_graphics, size=self.draw_graphics)

    def draw_graphics(self, *args):
        self.canvas.before.clear()
        with self.canvas.before:
            Color(*self.current_bg)
            RoundedRectangle(pos=self.pos, size=self.size, radius=[12])

    def on_press(self):
        # Visual feedback on press (darken)
        self.current_bg = [c * 0.8 for c in self.base_bg[:3]] + [self.base_bg[3]]
        self.draw_graphics()

    def on_release(self):
        # Restore background color
        self.current_bg = list(self.base_bg)
        self.draw_graphics()


class CategoryScreen(BaseScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = "category_screen"
        self.category_id = None
        self.category_name = ""

        # Main Layout
        self.main_layout = BoxLayout(orientation='vertical', padding=10, spacing=10)

        # 1. Header Bar: Navigation button (left) + Title Label (right)
        self.header_bar = BoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=70,
            spacing=15
        )

        style_volver = get_category_style("Volver")
        self.btn_back = NavButton(
            text="← Menú Principal",
            bg_color=style_volver["bg"],
            text_color=style_volver["text"],
            size_hint=(0.3, 1)
        )
        self.btn_back.bind(on_release=self._on_back_pressed)

        self.lbl_title = Label(
            text="Categoría",
            font_size='26sp',
            bold=True,
            color=(0.15, 0.2, 0.25, 1),
            halign='right',
            valign='middle',
            size_hint=(0.7, 1)
        )
        self.lbl_title.bind(size=self._update_label_size)

        self.header_bar.add_widget(self.btn_back)
        self.header_bar.add_widget(self.lbl_title)
        self.main_layout.add_widget(self.header_bar)

        # 2. Grid for the items
        self.grid = GridLayout(
            cols=4,
            spacing=GRID_SPACING,
            padding=GRID_PADDING
        )
        self.main_layout.add_widget(self.grid)
        self.add_widget(self.main_layout)

    def _update_label_size(self, instance, size):
        instance.text_size = size

    def _on_back_pressed(self, instance):
        """Transition back to the main categories list."""
        app = App.get_running_app()
        if hasattr(app, "go_back_to_main"):
            app.go_back_to_main()

    def load_category_items(self, category_id, category_name, items):
        """Fills the grid with communication cards for this category."""
        self.category_id = category_id
        self.category_name = category_name
        self.lbl_title.text = f"Categoría: {category_name}"
        
        self.grid.clear_widgets()

        style = get_category_style(category_name)

        for item in items:
            item_name = item["name"]
            item_phrase = item["phrase"]
            image_filename = item["image_path"]
            image_path = os.path.join(IMAGES_DIR, image_filename)

            # Create the accessible TileButton
            btn = TileButton(
                text=item_name,
                image_source=image_path,
                bg_color=style["bg"],
                border_color=style["border"],
                text_color=style["text"],
                size_hint=(1, 1)
            )

            # Bind release event to trigger speech and update statistics
            btn.bind(on_release=self._make_callback(item["id"], item_phrase))
            self.grid.add_widget(btn)

    def _make_callback(self, item_id, phrase):
        """Returns a callback function for the item tile button."""
        def callback(instance):
            app = App.get_running_app()
            
            # 1. Update visual phrase bar
            if hasattr(app, "update_phrase_bar"):
                app.update_phrase_bar(phrase)
            
            # 2. Text-to-Speech Output
            SpeechManager.get_instance().speak(phrase)
            
            # 3. Log usage frequency in Database
            if hasattr(app, "db_manager"):
                app.db_manager.increment_usage(item_id)
        return callback
