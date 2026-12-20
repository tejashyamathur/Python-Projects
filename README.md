# Python-Projects
Here are my python projects listed in the repo

#1)Snake, Water, Gun Game

A command-line Python game where you play 5 rounds of **Snake, Water, Gun** against the computer, complete with input validation, score tracking, and graceful handling for invalid entries or interrupts (`Ctrl + C`).

### Features
- **5-round match** against a randomized computer opponent (`random.randint(1, 3)`).
- **Number-to-choice mapping** using a dictionary (`1: Snake`, `2: Water`, `3: Gun`).
- **Input & interrupt safety**: Catches non-numeric inputs (`ValueError`), out-of-range numbers, and `KeyboardInterrupt` so current scores are still printed on exit.
- **Scoreboard & winner announcement** at the end of the game.

### Project Structure
```text
Snake Water Gun Game/
└── snake_water_gun.py
