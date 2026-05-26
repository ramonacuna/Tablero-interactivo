"""
Sistema Inteligente de Comunicación Funcional (AAC App)
Main Entry Point.

This module initializes window configurations, checks/seeds database content,
runs the procedural icon generator, creates the root layout (Phrase Bar + Screen Manager),
and handles the transitions between the main category board and item sub-menus.
"""
import os
import sys

# Configure Kivy Window properties before other Kivy imports
from kivy.config import Config
Config.set('graphics', 'width', '1100')
Config.set('graphics', 'height', '750')
Config.set('graphics', 'resizable', '1')
# To start in fullscreen, uncomment the following line:
# Config.set('graphics', 'fullscreen', 'auto')

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.screenmanager import ScreenManager, SlideTransition
from kivy.core.window import Window

# Resolve path hierarchy
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from database.db_manager import DatabaseManager
from assets.icon_generator import generate_all_icons
from config.settings import IMAGES_DIR
from widgets.phrase_bar import PhraseBar
from screens.main_screen import MainScreen
from screens.category_screen import CategoryScreen

class ComunicadorApp(App):
    def build(self):
        self.title = "Sistema Inteligente de Comunicación Funcional"
        
        # 1. Initialize Database
        self.db_manager = DatabaseManager()
        
        # 2. Check and generate graphic assets (AAC pictograms)
        self._ensure_assets_exist()

        # 3. Create Root Layout (Phrase Bar on top, ScreenManager below)
        self.root_layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        # Static Phrase Bar at the top (Maintains state across screens)
        self.phrase_bar = PhraseBar()
        
        # Screen Manager below the Phrase Bar
        self.screen_manager = ScreenManager(transition=SlideTransition(duration=0.3))
        
        # Instantiate Screens
        self.main_screen = MainScreen()
        self.category_screen = CategoryScreen()
        
        # Register screens in Manager
        self.screen_manager.add_widget(self.main_screen)
        self.screen_manager.add_widget(self.category_screen)
        
        # Assemble Root Layout
        self.root_layout.add_widget(self.phrase_bar)
        self.root_layout.add_widget(self.screen_manager)
        
        # 4. Load initial categories into main board
        self._load_main_categories()
        
        return self.root_layout

    def _ensure_assets_exist(self):
        """Ensures that premium emoji assets exist, falling back to procedural generation if offline."""
        marker_file = os.path.join(IMAGES_DIR, ".premium_emojis_v1")
        if not os.path.exists(marker_file):
            print("[INFO] Upgrading assets to premium WhatsApp-style emojis...")
            try:
                from assets.emoji_downloader import download_emojis
                success = download_emojis(IMAGES_DIR)
                if success:
                    # Write marker file so we don't repeat download on every launch
                    with open(marker_file, "w") as f:
                        f.write("loaded")
                    print("[INFO] Premium emoji assets successfully installed.")
                    return
                else:
                    print("[WARNING] Emoji download failed. Falling back to local procedural icons.")
            except Exception as e:
                print(f"[WARNING] Failed to load downloader ({e}). Falling back to local icons.")
        
        # Secondary fallback: if folder empty or incomplete, generate procedural icons
        if not os.path.exists(IMAGES_DIR) or len(os.listdir(IMAGES_DIR)) < 30:
            print("[INFO] Generating local high-contrast pictograms...")
            generate_all_icons()
        else:
            print("[INFO] Graphic assets verified.")

    def _load_main_categories(self):
        """Fetches categories from SQLite and populates the main screen grid."""
        categories = self.db_manager.get_all_categories()
        self.main_screen.load_categories(categories)

    # --- Screen Navigation and Shared State Actions ---

    def switch_to_category(self, category_id, category_name):
        """Fetches items for the selected category and transitions to the category screen."""
        items = self.db_manager.get_items_by_category(category_id)
        
        # Load elements into category screen layout
        self.category_screen.load_category_items(category_id, category_name, items)
        
        # Transition with slide animation
        self.screen_manager.transition.direction = 'left'
        self.screen_manager.current = "category_screen"

    def go_back_to_main(self):
        """Transitions back to the main categories dashboard."""
        self.screen_manager.transition.direction = 'right'
        self.screen_manager.current = "main_screen"

    def update_phrase_bar(self, phrase):
        """Appends/sets text to the phrase bar when a card is selected."""
        # Simple implementation: replace active text with the item's phrase.
        # Future enhancement could append words for full phrase construction.
        self.phrase_bar.phrase_text = phrase

if __name__ == "__main__":
    ComunicadorApp().run()
