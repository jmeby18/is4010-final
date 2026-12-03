# is4010-final

Unprotected Left Turn

What It Does

Unprotected Left Turn is a simple Python game where the player must safely make an unprotected left turn across a busy highway. The goal is to successfully cross the highway as many times as possible without crashing into oncoming traffic. Each successful turn increases the player's level, making the traffic faster and heavier. This creates an increasingly challenging experience where timing and patience are essential to achieving a high score.

The game uses a graphical window to display the player's car, oncoming traffic, and current level. The player presses the spacebar to attempt a left turn. If the player successfully crosses the highway, the level increases and the difficulty becomes harder. However, if the player's car collides with another vehicle, the game resets the level and difficulty back to Level 1.

Installation

This game is written in Python and uses several built-in libraries to run.

Requirements
Python
Tkinter – Creates the game window and graphical interface.
Math – Provides mathematical functions for game calculations.
Random – Generates randomized traffic behavior.
Time – Helps manage timing and traffic movement.
Dataclasses – Allows the creation of separate classes for player vehicles and traffic vehicles.

Note: Most of these libraries are included with Python. Tkinter may need to be installed separately depending on your operating system. Dataclasses is included with Python 3.7 and newer.

Installation Steps
Download or clone the project repository.
Make sure Python is installed on your computer.
Verify that Tkinter is available by running:
bash
python -m tkinter

If Tkinter is missing, install the appropriate package for your operating system.
No additional third-party Python packages are required if you are using Python 3.7 or newer.
Usage

To start the game, open a terminal or command prompt, navigate to the directory containing the project files, and run:

bash
python leftturn.py

Once the program starts, a separate game window will appear. You will see your car, traffic moving across the highway, and a prompt instructing you to press the spacebar.

Game Controls
Spacebar: Attempts to make a left turn across the highway.
Successful turn: Increases the level and makes traffic faster and heavier.
Collision: Resets the level and difficulty back to Level 1.

The objective is to reach the highest level possible without crashing.

Examples

Here are some examples of how the game works during different situations:

Example 1: Starting a New Game

Run the program using:

bash
python leftturn.py


The game window opens, the level counter displays Level 1, and traffic begins moving across the screen. The player waits for a safe opportunity to press the spacebar.

Example 2: Successfully Making a Turn

The player presses the spacebar when there is enough room to cross the highway. If the turn is successful, the level counter increases to Level 2. Traffic also becomes faster and more frequent, increasing the difficulty of the next turn.

Example 3: Crashing Into Traffic

If the player presses the spacebar at the wrong time and collides with another vehicle, the game resets. The level counter returns to Level 1, and the traffic difficulty returns to its starting setting. The player can then attempt to beat their previous progress.

Known Limitations and Future Improvements

Currently, the game has a simple design and only uses one main control. Although the basic gameplay works, there are several ways it could be improved in the future:

Advanced Controls: Add arrow-key controls so players can manually steer and control their car instead of relying on a single button.
Improved Graphics: Replace the basic rectangular cars with more realistic vehicle designs and animations.
High Score System: Add a high score feature to track the player's best level and encourage replayability.
Start Menu: Create a menu and start screen with options to begin a game, view instructions, or exit.
Additional Gameplay Features: Introduce more traffic patterns, obstacles, and difficulty settings to make the game more challenging and engaging.

The current version establishes the main gameplay concept and provides a foundation for adding more features and improving the overall experience.