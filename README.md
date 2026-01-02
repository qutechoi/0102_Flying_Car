# Flying Car Game 🚗✈️ - Enhanced Edition

A fun Flappy Bird-style game featuring a flying sports car! Navigate through buildings and try to achieve the highest score.

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Run the game
python flying_car_game.py

# Select difficulty (1/2/3) and press SPACE to start!
```

## Description

Flying Car is an arcade-style game inspired by Flappy Bird, but instead of a bird, you control a sleek red sports car flying through a cityscape. Enhanced with difficulty settings, gap-based scoring system, and background music support!

## Features

### Core Gameplay
- **Smooth Physics**: Realistic gravity and jump mechanics
- **Dynamic Obstacles**: Randomly generated buildings with varying gap positions
- **Beautiful Graphics**: Hand-drawn sports car with animated clouds
- **Responsive Controls**: Simple one-button gameplay

### NEW in Enhanced Edition ✨
- **🎵 Background Music System**: Add your own music files for immersive gameplay
- **🎮 Difficulty Settings**: Three difficulty levels (Easy/Normal/Hard) with different jump strengths
  - Easy: Jump strength 12 (easier control)
  - Normal: Jump strength 10 (balanced)
  - Hard: Jump strength 8 (precise control required)
- **🎯 Gap-Based Scoring**: Earn more points for navigating through narrower gaps
  - Wide gaps (+1 point) - 50% spawn rate
  - Normal gaps (+2 points) - 35% spawn rate
  - Narrow gaps (+3 points) - 15% spawn rate
- **🔊 Sound Effects**: Jump, score, and game over sounds
- **📊 High Score Tracking**: Persistent high score across sessions
- **🎨 Visual Indicators**: Color-coded gaps showing difficulty and point values

## Requirements

- Python 3.7 or higher
- Pygame library

## Installation

1. **Clone or download this repository**

```bash
git clone <repository-url>
cd 0102_Flying_Car
```

2. **Install Dependencies**

Using requirements.txt (recommended):

```bash
pip install -r requirements.txt
```

Or install pygame directly:

```bash
pip install pygame
```

If you're using pip3:

```bash
pip3 install -r requirements.txt
# or
pip3 install pygame
```

## How to Run

Simply run the Python script:

```bash
python flying_car_game.py
```

Or:

```bash
python3 flying_car_game.py
```

## How to Play

### First Time Setup
1. **Run the game**: `python flying_car_game.py`
2. **Select Difficulty**: Press `1`, `2`, or `3` to choose difficulty
3. **(Optional) Add Music**: Place MP3/OGG/WAV files in the `music/` folder

### During Gameplay
1. **Start the Game**: Press `SPACE` to start flying
2. **Control the Car**: Press `SPACE` to make the car jump/fly upward
3. **Navigate Gaps**: Watch for color-coded gap indicators
   - 🟢 Green = Wide gap (+1 point)
   - 🟠 Orange = Normal gap (+2 points)
   - 🔴 Red = Narrow gap (+3 points)
4. **Avoid Obstacles**: Don't hit buildings, ground, or ceiling
5. **Beat High Score**: Try to beat your previous best!
6. **Return to Menu**: Press `ESC` during gameplay or `SPACE` after game over

## Game Controls

### Menu Controls
| Key | Action |
|-----|--------|
| `1` | Select Easy difficulty |
| `2` | Select Normal difficulty |
| `3` | Select Hard difficulty |
| `M` | Toggle Music ON/OFF |
| `S` | Toggle Sound Effects ON/OFF |

### Gameplay Controls
| Key | Action |
|-----|--------|
| `SPACE` | Jump / Start / Return to Menu |
| `ESC` | Return to Main Menu |
| Close Window | Quit Game |

## Gameplay Tips

### General Tips
- **Timing is Everything**: Don't tap too frequently or too slowly
- **Watch the Gap Colors**: Plan ahead based on gap difficulty indicators
- **Stay Centered**: Try to keep the car in the middle of the screen when possible
- **Smooth Taps**: Gentle, rhythmic tapping works better than frantic pressing
- **Practice**: The game gets easier once you understand the physics

### Difficulty-Specific Tips
- **Easy Mode**: More forgiving jumps, great for learning the game
- **Normal Mode**: Balanced challenge, recommended for most players
- **Hard Mode**: Requires precise timing, for experienced players only

### Scoring Strategy
- **High Score Focus**: Go for narrow gaps when you're comfortable with controls
- **Safe Play**: Stick to wide gaps when learning or in difficult situations
- **Risk vs Reward**: Narrow gaps give 3x points but are much harder to clear

## Game Mechanics

### Physics System
- **Gravity**: Constant downward force (0.5 units/frame)
- **Jump Strength**: Varies by difficulty (Easy: 12, Normal: 10, Hard: 8)
- **Car Tilt**: Visual feedback based on velocity

### Obstacle System
- **Building Speed**: Constant 3 units/frame
- **Gap Position**: Randomly positioned vertically
- **Gap Width**: Randomly selected based on weighted probabilities
  - Wide (250px): 50% chance
  - Normal (200px): 35% chance
  - Narrow (150px): 15% chance
- **Spawn Rate**: New building every 1.5 seconds

### Scoring System
- **Points per Gap**: Based on gap width (1, 2, or 3 points)
- **High Score**: Automatically saved and displayed
- **Visual Feedback**: Sound plays on each successful pass

### Collision System
- **Building Collision**: Instant game over
- **Ground/Ceiling Collision**: Instant game over
- **Precise Hitboxes**: Collision matches car visual size

## Screenshots

```
┌─────────────────────────────────────┐
│  Score: 15            ☁️    ☁️      │
│                                     │
│         ┌─────┐                     │
│         │▓▓▓▓▓│                     │
│         │▓▓▓▓▓│                     │
│         │▓▓▓▓▓│      🏎️             │
│         └─────┘                     │
│                  ┌─────┐            │
│                  │▓▓▓▓▓│            │
│                  │▓▓▓▓▓│            │
└─────────────────────────────────────┘
```

## Technical Details

- **Resolution**: 800x600 pixels
- **Frame Rate**: 60 FPS
- **Language**: Python
- **Library**: Pygame
- **Graphics**: Procedurally generated using Pygame drawing functions

## Code Structure

```
flying_car_game.py
├── SoundManager class    # Background music and sound effects
├── Car class            # Player character with physics and difficulty-based jump
├── Pipe class           # Obstacle buildings with variable gaps and scoring
├── Game class           # Main game logic, menu system, and loop
└── Constants            # Game configuration values and settings
    ├── DIFFICULTY_SETTINGS   # Jump strength per difficulty
    ├── GAP_SETTINGS         # Gap sizes, points, and spawn weights
    └── Game variables       # Physics, speed, and timing
```

### File Structure
```
0102_Flying_Car/
├── flying_car_game.py      # Main game file
├── README.md              # This documentation
├── requirements.txt       # Python dependencies
└── music/                 # Background music folder (optional)
    └── README_MUSIC.txt   # Music setup guide
```

## Adding Background Music

1. Create a `music` folder in the game directory (already created)
2. Add your music files (.mp3, .ogg, or .wav)
3. The game will automatically detect and play the first music file found
4. Press `M` in the menu to toggle music on/off

**Recommended Music Sources** (Royalty-Free):
- [YouTube Audio Library](https://studio.youtube.com/)
- [Free Music Archive](https://freemusicarchive.org/)
- [Incompetech](https://incompetech.com/music/royalty-free/)
- [Bensound](https://www.bensound.com/)

## Customization

You can easily customize the game by modifying these settings in `flying_car_game.py`:

### Difficulty Settings
```python
DIFFICULTY_SETTINGS = {
    'Easy': {'jump': -12, 'name': 'Easy', 'color': GREEN},
    'Normal': {'jump': -10, 'name': 'Normal', 'color': BLUE},
    'Hard': {'jump': -8, 'name': 'Hard', 'color': RED}
}
```

### Gap Settings (Scoring System)
```python
GAP_SETTINGS = {
    'Wide': {'size': 250, 'points': 1, 'weight': 0.5, 'color': GREEN},
    'Normal': {'size': 200, 'points': 2, 'weight': 0.35, 'color': ORANGE},
    'Narrow': {'size': 150, 'points': 3, 'weight': 0.15, 'color': RED}
}
```

### Physics & Game Speed
```python
GRAVITY = 0.5              # How fast the car falls
PIPE_VELOCITY = 3         # How fast buildings move
PIPE_SPAWN_TIME = 1500    # Time between new buildings (ms)
```

## Troubleshooting

**Problem**: "ModuleNotFoundError: No module named 'pygame'"
- **Solution**: Install pygame using `pip install pygame` or `pip install -r requirements.txt`

**Problem**: "No module named 'numpy'" when using sound effects
- **Solution**: Install numpy using `pip install numpy` (required for sound generation)

**Problem**: No background music playing
- **Solution**:
  1. Check if music files exist in the `music/` folder
  2. Ensure files are in supported formats (.mp3, .ogg, .wav)
  3. Press 'M' in menu to check if music is enabled
  4. Game works fine without music files

**Problem**: Game runs slowly
- **Solution**: Close other applications or reduce the FPS constant in the code

**Problem**: Window doesn't appear
- **Solution**: Make sure you have a display environment (doesn't work in headless environments)

**Problem**: Sound effects not working
- **Solution**:
  1. Press 'S' in menu to check if SFX is enabled
  2. Check system volume settings
  3. Install numpy if not already installed

## Future Enhancements

### Implemented ✅
- [x] High score tracking
- [x] Sound effects and background music
- [x] Multiple difficulty levels
- [x] Gap-based scoring system

### Potential Features to Add
- [ ] High score persistence (save to file)
- [ ] Different car skins/colors
- [ ] Power-ups (shields, slow-motion, double points)
- [ ] Day/night cycle with visual changes
- [ ] Particle effects (engine trail, collision effects)
- [ ] Achievements system
- [ ] Leaderboard (local or online)
- [ ] Progressive difficulty (game speeds up over time)
- [ ] Multiple game modes (endless, time attack, etc.)
- [ ] Controller support

## License

This project is free to use for educational and personal purposes.

## Credits

Developed as a Python learning project inspired by Flappy Bird.

## Contributing

Feel free to fork this project and add your own features! Some ideas:
- Add sound effects
- Create different themes
- Add multiplayer support
- Implement a leaderboard

---

**Have fun and good luck achieving a high score!** 🎮🏆
