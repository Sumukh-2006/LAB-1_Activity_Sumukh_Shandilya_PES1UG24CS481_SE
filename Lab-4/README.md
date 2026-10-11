# Traffic Escape — Lab 4: VibeCoding Report & Documentation

## 1. Problem Statement & Objective

The objective of this project is to take a broken, unfinished Frogger-style arcade game called **Traffic Escape** (`50_traffic-escape`) and use AI-assisted vibe coding to:
1. Identify and resolve all fundamental bugs in architecture, gameplay controls, and collision handling.
2. Complete all four functional tasks outlined in the specification:
   - **Task 1: Lives System (3 Lives)**
   - **Task 2: Moving Log / Raft Lane (Safe River Canal)**
   - **Task 3: Persistent High Score Table (Top 5 Leaderboard)**
   - **Task 4: Day / Night Cycle (30-second cycle with night headlights)**

---

## 2. Lab-4 Folder Structure

The directory structure of `Lab-4` and its internal components is organized as follows:

```text
Lab-4/
├── 50_traffic-escape/                  # Pygame project root containing the game implementation
│   ├── game/                           # Core game logic package
│   │   ├── __init__.py                 # Python package initialization file
│   │   ├── game_engine.py              # Main game loop, rendering, collision detection & day/night cycle
│   │   ├── highscores.py               # Persistent leaderboard manager (loads & saves top 5 scores)
│   │   ├── log.py                      # Moving log / raft entity for the safe river canal
│   │   ├── player.py                   # Player vehicle logic, lane movement, 3-life system & invulnerability
│   │   └── traffic.py                  # AI vehicle spawning, speed, and lane dispatching
│   ├── .gitignore                      # Git ignore file for Python/Pygame cache and system files
│   ├── highscores.json                 # JSON file storing persistent top 5 leaderboard entries
│   ├── main.py                         # Application entry point to launch the game
│   └── requirements.txt                # Python package dependencies (Pygame)
├── AFTER.mov                           # Video demonstration of the fixed and enhanced game
├── BEFORE.mov                          # Video demonstration of the original broken starter game
├── CHAT_HISTORY.md                     # Exported AI pair-programming chat history transcript
├── Lab_4_VibeCoding_Student_handout.pdf# Official student lab manual and assignment instructions
└── README.md                           # Lab-4 report, documentation, bug audit & run guide
```

### Description of Components

#### Top-Level Deliverables (`Lab-4/`)
* **`50_traffic-escape/`**: The primary project directory containing the complete source code, assets, and runtime configurations for the Traffic Escape arcade game.
* **`Lab_4_VibeCoding_Student_handout.pdf`**: The laboratory instruction manual detailing the objectives, vibe coding workflow, guidelines, and assignment deliverables.
* **`BEFORE.mov`**: A 10-second screen capture recording demonstrating the initial broken state of the starter code (showing lane misalignments, freezes, and lack of lives system).
* **`AFTER.mov`**: A screen capture recording showcasing the fully resolved game with all four tasks implemented (3 lives, moving raft canal, top 5 persistent leaderboard, and 30s day/night headlights cycle).
* **`CHAT_HISTORY.md`**: Complete transcript and documentation of the AI pair-programming sessions and prompts used during the development lifecycle.
* **`README.md`**: Comprehensive laboratory report including problem statement, bug analysis, feature specifications, controls, and setup instructions.

#### Game Source Package (`50_traffic-escape/game/`)
* **`game_engine.py`**: Central engine driving the Pygame loop, HUD rendering, camera shake effects, safe canal mechanics, day/night lighting overlays, and state transitions.
* **`player.py`**: Controls player car state, discrete lane-hopping physics, screen boundary clamping, 3-life decrementing, and post-hit invulnerability flashing.
* **`traffic.py`**: Handles incoming autonomous vehicles across traffic lanes with distinct speeds, directions, and lane-exclusion logic to preserve the safe canal.
* **`log.py`**: Implements moving wooden raft sprites that travel down the water canal to provide safe platforms for the player.
* **`highscores.py`**: Manages reading, writing, sorting, and formatting top 5 scores to `highscores.json`.
* **`__init__.py`**: Standard Python package marker enabling modular imports across the codebase.

#### Project Configuration & Data (`50_traffic-escape/`)
* **`main.py`**: Entry point that initializes Pygame, instantiates `GameEngine`, and starts the game loop.
* **`highscores.json`**: Persistent JSON data storage recording player names, scores, and timestamps.
* **`requirements.txt`**: Specifies third-party runtime dependencies (`pygame`).
* **`.gitignore`**: Excludes system metadata (`.DS_Store`) and bytecode (`__pycache__/`, `*.pyc`).

---

## 3. Original Bugs & Root Cause Analysis

Before implementing the new features, an in-depth code audit revealed five critical bugs and design flaws in the starter code:

### Bug 1: Apple Silicon (ARM64 vs. x86_64) Pygame Architecture Mismatch
* **Symptom:** Running `python3 main.py` failed with:
  ```text
  ImportError: dlopen(.../pygame/base.cpython-313-darwin.so): mach-o file, but is an incompatible architecture (have 'x86_64', need 'arm64')
  ```
* **Root Cause:** A pre-existing Pygame package in the system was built for `x86_64` (Intel) architecture, but modern Apple Silicon macOS runs native `arm64` binaries.
* **Fix:** Reinstalled native `arm64` wheels for Pygame (`pygame==2.6.1-cp313-cp313-macosx_11_0_arm64.whl`), allowing seamless native execution.

### Bug 2: Severe Lane Misalignment & Hitbox Offset
* **Symptom:** The player car was visibly straddling two lanes at once (sitting right on the divider line between Lane 3 and Lane 4), causing erratic collisions with cars in both lanes.
* **Root Cause:** In `player.py`, `Player(WIDTH // 2, HEIGHT - 80)` initialized the car with `rect = pygame.Rect(x - 20, y - 30, 40, 60)`. Because `WIDTH = 640`, `x = 320 - 20 = 300`. But lanes are each 80 pixels wide (`[0-80, 80-160, 160-240, 240-320, 320-400]`). The boundary between lane 3 and lane 4 is at `320`, so `300` positioned the car directly over the divider!
* **Fix:** Calibrated player coordinate math to align strictly with discrete lane centers: `lane_idx * LANE_W + (LANE_W - self.width) // 2`. Changing lanes with `dx = ±LANE_W` now snaps cleanly between exact lane columns.

### Bug 3: Controls Stuttering & Freezing on Lane Switch
* **Symptom:** Whenever the player pressed `A` / `D` or `Left` / `Right` to change lanes, the car froze for 12 frames, during which pressing `W` / `S` or `Up` / `Down` had zero effect.
* **Root Cause:** In `player.py`, the movement function checked:
  ```python
  if self.move_cooldown > 0:
      self.move_cooldown -= 1
      return
  ```
  Because the function returned early whenever `move_cooldown > 0`, horizontal debounce cooldown inadvertently locked vertical forward/backward movement as well.
* **Fix:** Decoupled horizontal lane debounce (`lane_cooldown`) from vertical movement. Forward/backward motion is now continuous and responsive, while lane hops maintain clean discrete transitions.

### Bug 4: Missing Screen Boundary Clamping (Falling Off-Screen)
* **Symptom:** Moving backwards by holding `S` or `Down` allowed the car to drive off the bottom edge of the screen into infinite negative coordinates.
* **Root Cause:** Boundary calculation only checked `ny = max(0, self.rect.y + dy)`, completely omitting any upper bound for the `y` coordinate.
* **Fix:** Clamped `self.rect.y` to `max(min_y, min(max_y, self.rect.y + dy))`, keeping the player firmly within the safe sidewalk platform.

### Bug 5: Instant Hard Game Over on Single Hit
* **Symptom:** Any tiny collision immediately terminated the game without lives, visual feedback, or recovery.
* **Root Cause:** Collision directly set `self.game_over = True` with no life tracking or respawn mechanism.
* **Fix:** Built a complete 3-lives lifecycle with respawn coordinates, 1.5-second invulnerability flashing, and screen shake.

---

## 4. Implemented Features & Architecture

### Task 1: Lives System
* **Mechanics:** Player starts with 3 lives.
* **HUD Indicator:** Renders `Lives: ❤️ ❤️ ❤️` on the header bar.
* **Hit Handling:**
  - Decrements lives by 1 on collision or water drowning.
  - Triggers camera shake and a temporary red flash.
  - Respawns the player safely at the starting platform.
  - Grants 1.5 seconds (90 frames) of invulnerability with flickering visual feedback.
* **Game Over:** Triggers only when lives drop to 0, displaying final stats.

### Task 2: Moving Log / Raft Safe Canal
* **River Safe Lane:** Lane index 3 (`x = 240` to `320`) is transformed into a dedicated River Canal with animated wave currents and stone borders.
* **Car-Free Haven:** Cars are strictly prevented from spawning in Lane 3, making it free from vehicular traffic.
* **Moving Log Rafts:** Created `game/log.py`. Realistic wooden rafts with timber grain, rings, and ropes continuously float down the canal.
* **Raft Hopping Physics:**
  - If the player enters the river lane and touches a raft, they are safe and drift along with the raft's current.
  - If the player steps into the river lane without a raft, they drown in the water, triggering a splash warning, deducting 1 life, and respawning.

### Task 3: Persistent High Score Table
* **Storage:** Implemented `game/highscores.py` managing `highscores.json`.
* **Cross-Session Persistence:** Automatically persists and loads the top 5 scores across gameplay sessions.
* **Live HUD:** Shows `Top: <score>` alongside the player's active score.
* **Hall of Fame Leaderboard:** Formatted table displaying rankings (🥇, 🥈, 🥉, 4th, 5th), points, and dates on Game Over, Victory, and via the `H` key toggle.

### Task 4: 30-Second Day/Night Cycle
* **Dynamic Time Cycle:** Automatically switches between daylight and nighttime mode every 30 seconds (1800 frames at 60 FPS).
* **HUD Cycle Clock:** Displays live countdown badges: `☀️ DAY (Xs)` or `🌙 NIGHT (Xs)`.
* **Night Atmosphere:** Darkness covers the road using an alpha overlay.
* **Directional Headlight Beams:**
  - Southbound cars project downward-shining headlights cutting through the darkness.
  - Northbound cars project upward-shining headlights cutting through the darkness.
  - The player's vehicle casts an illuminated beam forward toward the goal.

---

## 5. Controls Reference

| Key | Action |
|-----|--------|
| **A** or **Left Arrow** | Switch one lane left |
| **D** or **Right Arrow** | Switch one lane right |
| **W** or **Up Arrow** | Move forward toward the top goal |
| **S** or **Down Arrow** | Move back toward the bottom sidewalk |
| **H** | Toggle Top 5 High Score Leaderboard |
| **R** | Restart game |

---

## 6. Commands to Run & Test

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```
*(On Apple Silicon macOS, ensure arm64 Pygame is installed):*
```bash
python3 -m pip install --upgrade pygame
```

### 2. Run the Game
```bash
cd Repo/50_traffic-escape
python3 main.py
```
*(Or specify Python 3.13 directly if multiple versions exist):*
```bash
/Library/Frameworks/Python.framework/Versions/3.13/bin/python3 main.py
```

### 3. Run Automated Validation Suite (Headless)
```bash
SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy python3 -c "
from game.game_engine import GameEngine
engine = GameEngine()
assert engine.player.lives == 3, 'Lives test failed'
engine.player.hit()
assert engine.player.lives == 2, 'Hit test failed'
engine.frame_count = 1805
assert engine.is_night() == True, 'Night cycle test failed'
print('All core game systems verified successfully!')
"
```

### 4. Git Push to Your Personal Repository
*(Per instructions: Do not submit PR to SETAPESU26)*
```bash
git add .
git commit -m "Fix bugs and implement lives system, moving log lane, high score table, and day/night cycle"
git remote set-url origin https://github.com/<YOUR_USERNAME>/<YOUR_REPO_NAME>.git
git push -u origin main
```
