import random
import pyttsx3
from kivy.clock import Clock
from GameLogic import BingoLogic
from BingoGrid import BingoGrid


class WordController:
    def __init__(self, all_images, label_display, image_display):
        self.all_images = all_images
        self.label_display = label_display
        self.image_display = image_display

        self.image_list = []
        self.current_index = 0
        self.current_called_word = ''
        self.game_ready = False  # blocks cell presses until game is fully loaded

        self.logic = None
        self.grid = None

    def setup_current_game(self, grid_size, source="internal"):
        self.grid_size = grid_size
        self.game_ready = False  # reset readiness on new game

        images = self.all_images  # extendable for other sources later

        self.image_list = list(images.items())
        random.shuffle(self.image_list)
        self.current_index = 0

        self.logic = BingoLogic(grid_size)

        # Build grid UI
        self.grid = BingoGrid(grid_size, images, on_cell_press=self.on_cell_press)

        # Show first image silently, then speak after 2-second delay
        self._show_image_silent(0)
        Clock.schedule_once(self._speak_first_word, 2)

    def _clean_label(self, label):
        """Strip file extension from label if present."""
        if label.lower().endswith((".jpg", ".png")):
            return label.rsplit(".", 1)[0]
        return label

    def _show_image_silent(self, index):
        """Display image and label without speaking — used on game start."""
        if index < 0 or index >= len(self.image_list):
            self.label_display.text = "Done!"
            self.image_display.source = ''
            self.current_called_word = ''
            return

        label, path = self.image_list[index]
        self.image_display.source = path
        self.current_called_word = self._clean_label(label)
        self.label_display.text = self.current_called_word

    def _speak_first_word(self, dt):
        """Called 2 seconds after game loads — speaks first word and enables pressing."""
        self.game_ready = True
        self.speak(self.current_called_word)

    def show_image(self, index):
        """Display image, update label, and speak the word."""
        if index < 0 or index >= len(self.image_list):
            self.label_display.text = "Done!"
            self.image_display.source = ''
            self.current_called_word = ''
            return

        label, path = self.image_list[index]
        self.image_display.source = path
        self.current_called_word = self._clean_label(label)
        self.label_display.text = self.current_called_word
        self.speak(self.current_called_word)

    def next_image(self, *args):
        if self.current_index + 1 < len(self.image_list):
            self.current_index += 1
            self.show_image(self.current_index)
        else:
            self.label_display.text = "Done!"
            self.image_display.source = ''
            self.current_called_word = ''

    def previous_image(self, *args):
        if self.current_index > 0:
            self.current_index -= 1
        self.show_image(self.current_index)

    def recall_image(self, *args):
        self.show_image(self.current_index)

    def speak(self, text):
        try:
            engine = pyttsx3.init()
            engine.say(text)
            engine.runAndWait()
        except Exception:
            print(f"(Speak fallback) {text}")

    def on_cell_press(self, button, row, col, label):
        # Block all presses until the game is ready
        if not self.game_ready:
            return

        # Block re-pressing an already marked cell
        if button.is_pressed:
            return

        stripped_label = self._clean_label(label)

        if stripped_label != self.current_called_word:
            self.speak(f"'{stripped_label}' is not the current word!")
            print(f"Wrong: '{stripped_label}' pressed, current word is '{self.current_called_word}'")
        else:
            print(f"Correct! '{stripped_label}' matched.")
            self.logic.mark_pressed(row, col)
            self.speak(f"Yes! {stripped_label}")
            button.is_pressed = True
            button.opacity = 0.5  # visual confirmation

        if self.logic.check_win():
            self.label_display.text = "BINGO!"
            self.speak("Bingo! You win!")
            print("BINGO! Player wins!")