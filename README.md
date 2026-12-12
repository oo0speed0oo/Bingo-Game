# Bingo Maker 🎱

> *A classroom bingo game built by a teacher, for teachers. Early prototype.*

Bingo Maker is a Python desktop app that turns any folder of images into a live, playable bingo game. The teacher controls the caller screen — the app displays images one by one with text-to-speech — while students tap matching images on their bingo grid. Built for my English classes. **Status: early prototype.** Solo Game works; group play and the grid maker are marked "Coming Soon" in the menu.


---

## 📸 Screenshots

Real screenshots of the program running, with simple drawings as the pictures: https://212english.com/portfolio/bingo-maker.html

---

## 🎮 How It Works

1. Drop your images into the `photos/` folder (vocabulary cards, objects, animals — anything)
2. Launch the app and choose a **3x3 or 4x4** grid
3. The **caller screen** (teacher's view) shows each image and speaks the word aloud
4. Students tap the matching image on their bingo grid
5. Complete a row, column, or diagonal to win — the app detects it automatically

---

## ✅ Features

- 🖼️ **Image-based bingo grid** — randomized every game
- 🔊 **Text-to-speech caller** — speaks each word automatically via `pyttsx3`
- ✋ **Smart press validation** — students can only mark the currently called word
- 🏆 **Auto win detection** — checks rows, columns, and diagonals
- 📐 **3x3 or 4x4 grid** — configurable at game start
- ⏱️ **2-second startup delay** — no audio surprise when the game loads
- 🔁 **Repeat & Back buttons** — teacher can replay or go back to previous word

---

## 🛠️ Built With

- Python 3
- [Kivy](https://kivy.org/) — cross-platform UI framework
- [pyttsx3](https://pyttsx3.readthedocs.io/) — offline text-to-speech

---

## 🚀 Getting Started

### Requirements

- Python 3.8+
- pip

### Installation

```bash
# Clone the repo
git clone https://github.com/oo0speed0oo/Bingo-Game.git
cd Bingo-Game

# Install dependencies
pip install kivy pyttsx3

# Add your images
# Drop .jpg or .png files into the photos/ folder
# Filename = the word that gets called  (e.g. "apple.jpg" → calls "apple")

# Run
python main.py
```

---

## 📁 Project Structure

```
Bingo-Game/
├── main.py            # App entry point, screen manager setup
├── MainMenu.py        # Main menu screen (Solo / Group / Create)
├── soloMenu.py        # Grid size + image source selection
├── BingoScreen.py     # Main game layout (caller panel + grid)
├── BingoGrid.py       # Renders the randomized image grid
├── WordController.py  # Game flow — calling words, validating presses
├── GameLogic.py       # Win detection (rows, columns, diagonals)
├── ImageButton.py     # Custom Kivy button with image + press state
├── ImageLoader.py     # Loads images from the photos/ folder
└── photos/            # Put your bingo images here
```

---

## 🗺️ Roadmap

- [x] Image bingo grid (3x3 and 4x4)
- [x] Text-to-speech word caller
- [x] Smart press validation
- [x] Auto win detection
- [x] Repeat / Back / Next controls
- [ ] BINGO! win popup screen
- [ ] Multiplayer / group mode
- [ ] Custom word list input (no images needed)
- [ ] Save game progress

---

## 👤 Author

**Michael Placido** — English teacher in Saitama, Japan 🇯🇵
Built this for my own students. If you're a teacher, feel free to use it.

- GitHub: [@oo0speed0oo](https://github.com/oo0speed0oo)
- Email: mpfx01@gmail.com
