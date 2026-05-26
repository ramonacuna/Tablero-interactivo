"""
PhraseBar Widget for Kivy.
Displays the current active phrase in large, high-contrast typography.
Includes large buttons to repeat the speech ("Hablar") and clear the active phrase ("Borrar").
"""
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.graphics import Color, RoundedRectangle, Line
from kivy.properties import StringProperty
from config.settings import COLOR_PHRASE_BAR_BG, COLOR_BORDER, COLOR_TEXT_PRIMARY
from widgets.speech_manager import SpeechManager

class ControlButton(Button):
    """A styled button for controls with custom canvas rounded background."""
    def __init__(self, text, bg_color, text_color, **kwargs):
        super().__init__(**kwargs)
        self.text = text
        self.bold = True
        self.font_size = '18sp'
        self.color = text_color
        self.background_color = [0, 0, 0, 0]  # Make default Kivy background transparent
        self.background_normal = ""
        self.base_bg = bg_color
        self.current_bg = list(bg_color)
        
        self.bind(pos=self.draw_graphics, size=self.draw_graphics)

    def draw_graphics(self, *args):
        self.canvas.before.clear()
        with self.canvas.before:
            Color(*self.current_bg)
            RoundedRectangle(pos=self.pos, size=self.size, radius=[10])

    def on_press(self):
        # Darken on press
        self.current_bg = [c * 0.8 for c in self.base_bg[:3]] + [self.base_bg[3]]
        self.draw_graphics()

    def on_release(self):
        # Restore on release
        self.current_bg = list(self.base_bg)
        self.draw_graphics()


class PhraseBar(BoxLayout):
    phrase_text = StringProperty("")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'horizontal'
        self.padding = [12, 10, 12, 10]
        self.spacing = 12
        self.size_hint_y = None
        self.height = 100  # Large bar height

        # 1. Main Phrase Label
        self.lbl_phrase = Label(
            text="Toca un pictograma para hablar",
            font_size='28sp',
            bold=True,
            color=(0.5, 0.5, 0.5, 1),  # Gray placeholder
            halign='left',
            valign='middle',
            size_hint=(0.7, 1)
        )
        self.lbl_phrase.bind(size=self._update_text_wrap)
        
        # 2. Control Buttons Container
        self.buttons_container = BoxLayout(
            orientation='horizontal',
            spacing=8,
            size_hint=(0.3, 1)
        )

        # "Hablar" / Speaker button
        self.btn_speak = ControlButton(
            text="Repetir",
            bg_color=(59/255, 130/255, 246/255, 1),  # Blue
            text_color=(1, 1, 1, 1),
            size_hint=(0.5, 1)
        )
        self.btn_speak.bind(on_release=self._on_speak_pressed)

        # "Borrar" / Clear button
        self.btn_clear = ControlButton(
            text="Borrar",
            bg_color=(239/255, 68/255, 68/255, 1),  # Red
            text_color=(1, 1, 1, 1),
            size_hint=(0.5, 1)
        )
        self.btn_clear.bind(on_release=self._on_clear_pressed)

        self.buttons_container.add_widget(self.btn_speak)
        self.buttons_container.add_widget(self.btn_clear)

        # Assemble layout
        self.add_widget(self.lbl_phrase)
        self.add_widget(self.buttons_container)

        # Bind properties
        self.bind(phrase_text=self._on_phrase_changed)
        self.bind(pos=self.draw_background, size=self.draw_background)

    def _update_text_wrap(self, label, size):
        label.text_size = size

    def draw_background(self, *args):
        """Draws the background for the phrase bar."""
        self.canvas.before.clear()
        # Avoid drawing when widget size is too small
        if self.width < 10 or self.height < 10:
            return
        with self.canvas.before:
            # Border (Outer Rectangle)
            Color(*COLOR_BORDER)
            RoundedRectangle(
                pos=self.pos,
                size=self.size,
                radius=[12, 12, 12, 12]
            )
            
            # Fill (Inner Rectangle)
            Color(*COLOR_PHRASE_BAR_BG)
            RoundedRectangle(
                pos=(self.x + 2, self.y + 2),
                size=(self.width - 4, self.height - 4),
                radius=[10, 10, 10, 10]
            )

    def _on_phrase_changed(self, instance, text):
        """Updates label text and styling based on whether a phrase is active."""
        if text:
            self.lbl_phrase.text = text
            self.lbl_phrase.color = COLOR_TEXT_PRIMARY
        else:
            self.lbl_phrase.text = "Toca un pictograma para hablar"
            self.lbl_phrase.color = (0.6, 0.6, 0.6, 1)  # Muted placeholder gray

    def _on_speak_pressed(self, instance):
        """Re-speaks the current phrase."""
        if self.phrase_text:
            SpeechManager.get_instance().speak(self.phrase_text)

    def _on_clear_pressed(self, instance):
        """Clears the current phrase."""
        self.phrase_text = ""
