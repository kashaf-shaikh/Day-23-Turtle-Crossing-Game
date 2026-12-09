# Day 23 – Turtle Crossing Game

## Overview

This project is a simple Turtle Crossing Game built using Python's Turtle graphics module and Object-Oriented Programming (OOP).

The player controls a turtle and tries to cross the road without colliding with moving cars.

Every time the turtle reaches the finish line, the level increases and the cars move faster, making the game more challenging.

The game ends when the turtle collides with a car.

## Features

- Control the turtle using the Up Arrow key.
- Generate cars at random positions.
- Move cars across the screen.
- Detect collisions between the turtle and cars.
- Increase the game level after reaching the finish line.
- Increase car speed with every new level.
- Display a Game Over message when a collision occurs.

## Keyboard Controls

| Key | Action |
|---|---|
| Up Arrow | Move the turtle forward |

## Project Structure

```text
Day-23-Turtle-Crossing-Game/
│
├── main.py
├── player.py
├── car_manager.py
└── scoreboard.py
```

## How the Project Works

The project is divided into four Python files. Each file handles a separate responsibility.

### 1. main.py – Main Game Logic

This is the main file that runs the game.

Responsibilities:

- Creates the game screen.
- Initializes the Player, CarManager, and Scoreboard objects.
- Registers keyboard controls.
- Runs the main game loop.
- Creates and moves cars.
- Detects collisions.
- Checks whether the player reaches the finish line.
- Updates the level and car speed.

The main game loop continuously updates the screen and controls the game flow.

### 2. player.py – Player Class

Contains the `Player` class, which inherits from Python's Turtle class.

```python
class Player(Turtle):
```

Responsibilities:

- Creates the player as a turtle.
- Sets the starting position.
- Sets the turtle's direction.
- Moves the turtle forward.
- Restarts the turtle at the starting position.

Important methods:

| Method | Purpose |
|---|---|
| `move_timmy()` | Moves the turtle forward by 10 units. |
| `restart()` | Returns the turtle to its starting position. |

The `FINISH_LINE_Y` constant defines the vertical position that the player must cross to complete a level.

### 3. car_manager.py – CarManager Class

Contains the `CarManager` class, which manages the cars.

Responsibilities:

- Creates cars randomly.
- Selects random car colors.
- Places cars at random vertical positions.
- Moves cars across the screen.
- Increases car speed after each level.

Important methods:

| Method | Purpose |
|---|---|
| `create_car()` | Creates a new car randomly. |
| `move_cars()` | Moves all cars backward across the screen. |
| `increase_car_speed()` | Increases the movement speed of cars. |

The `random.randint()` function controls how frequently cars are created.

The `random.choice()` function selects a color from the predefined color list.

### 4. scoreboard.py – Scoreboard Class

Contains the `Scoreboard` class, which also inherits from the Turtle class.

Responsibilities:

- Displays the current level.
- Increases the level when the player reaches the finish line.
- Displays the Game Over message after a collision.

Important methods:

| Method | Purpose |
|---|---|
| `increase_level()` | Increases the level and updates the display. |
| `game_over()` | Displays the Game Over message. |

## Game Mechanics

### Car Generation

Cars are generated randomly using:

```python
random_chance = random.randint(1, 6)

if random_chance == 1:
    # Create a new car
```

This gives the game a random car-generation pattern.

### Collision Detection

```python
if timmy.distance(car) < 20:
```

Checks the distance between the player and each car.

If the distance is less than 20:

- The Game Over message is displayed.
- The game loop stops.

### Level Progression

```python
if timmy.ycor() > FINISH_LINE_Y:
    timmy.restart()
    car_manager.increase_car_speed()
    scoreboard.increase_level()
```

When the turtle crosses the finish line:

- The player returns to the starting position.
- Car speed increases.
- The level increases.

This makes each new level more challenging.

## Python Concepts Used

- Object-Oriented Programming (OOP)
- Classes and Objects
- Inheritance
- Constructors (`__init__`)
- `super()` Function
- Instance Attributes and Methods
- Functions
- Lists
- For Loops and While Loops
- Conditional Statements
- Random Module
- Turtle Graphics
- Keyboard Event Handling
- Collision Detection
- Screen Updates and Animation
- Constants

## Technologies Used

- Python 3
- VS Code
- Python Turtle Module

No external libraries are required.

## How to Run

1. Clone this repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Open the project folder:

```bash
cd Day-23-Turtle-Crossing-Game
```

3. Run the main file:

```bash
python main.py
```

4. Use the Up Arrow key to control the turtle and cross the road.

## What I Learned

Through this project, I learned how to build a game using multiple classes and separate Python modules.

I understood how inheritance helps organize game objects, how to generate and move objects randomly, and how collision detection works.

I also learned how to implement level progression and gradually increase game difficulty using object attributes and methods.

---

**Day 23 of 100 Days of Code – Python Bootcamp**