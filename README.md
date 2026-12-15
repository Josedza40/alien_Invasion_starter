
## Final Submission - Milestone 3

For the final milestone, I focused on completing the
game's interface and game-state functionality.

### Completed Features
- Play button to start and restart the game.
- HUD displaying score, high score, level, and lives.
- Scoring system that works with custom enemy health.
- Game-over functionality after losing three lives.
- High-score saving between game sessions.
- Updated keyboard controls and gameplay improvements.
- Completed code documentation.

### Final Demonstration
**Final_Project_Demo:** https://youtu.be/j-uxKvHgMmU

### Presentation Slides

[View PowerPoint Presentation](presentations/Alien_Invasion_JD_Game_Studios.pptx)


This presentation includes a demonstration of the
completed game and an architectural postmortem
covering OOP, SOLID principles, development
challenges, risk management, and lessons learned.

Powerpoint Presentation attached to Blackboard





# Alien Invasion - Battle Mode

## Project Description

This project is based on the Alien Invasion game developed during our Python class tutorials. For this project, I selected Track 1: Custom Game Mechanics.

My goal is to add new shooting mechanics to the existing game and improve the gameplay throughout the three milestones.

## Milestone 1 - Core Mechanics

For the first milestone, I implemented two custom shooting features:

**Spread Shot**
- Press S to fire three bullets simultaneously.
- The bullets travel left, straight, and right.
- This mechanic uses horizontal and vertical movement to create different shooting directions.

**Rapid Fire**
- Hold R to fire bullets continuously.
- The game uses `pygame.time.get_ticks()` to control the time between shots.
- Rapid Fire follows the existing bullet limit.

I also temporarily disabled the alien fleet, scoring system, HUD, and Play button to focus on testing the new mechanics.

## Controls

| Key | Action |
|---|---|
| Left Arrow | Move left |
| Right Arrow | Move right |
| Space | Fire a normal bullet |
| S | Fire Spread Shot |
| R (Hold) | Activate Rapid Fire |
| Q | Quit the game |

## How to Run

1. Clone or download the repository.
2. Open the project folder in VS Code or a terminal.
3. Install the required dependencies:

   `python -m pip install -r requirements.txt`

4. Run the game:

   `python alien_invasion.py`

## Milestone Demonstrations

**Milestone_1_Demo:** https://youtu.be/Qi1usb292Ns.

**Milestone_2_Demo:** (https://youtu.be/uj41YHzJDfA)

**Final_Project_Demo:** Coming soon.

## Milestone 2 - Fleet and Collision Logic

For Milestone 2, I brought back the alien fleet and added new mechanics to make the game more challenging.

### Enemy Health System

I modified the Alien class so enemies have different amounts of health.

- Normal aliens require 1 hit to destroy.
- Armored aliens require 2 hits to destroy.
- Heavy aliens require 3 hits to destroy.

I used the row positions in the fleet to assign different health values to the aliens.

### Custom Collision Detection

I updated the collision system so aliens are not automatically destroyed after being hit by a bullet.

Instead, each bullet reduces the alien's health by one. Once an alien reaches zero health, it is removed from the fleet.

Both Spread Shot and Rapid Fire work with the new collision system.

### Player Lives and Game Over

The player starts with three lives.

When an alien touches the ship or reaches the bottom of the screen, the player loses one life.

If lives remain, the ship and alien fleet reset. When all three lives are lost, the game stops updating gameplay.

### Level Progression

After all aliens are destroyed, a new fleet is created.

The game also increases the movement speeds, making each new level more challenging.

### Milestone 2 Code Isolation

The HUD, scoring display, and Play button remain disabled because they are part of the final submission.

### Milestone 2 Demonstration

**Milestone_2_Demo:** (https://youtu.be/uj41YHzJDfA)