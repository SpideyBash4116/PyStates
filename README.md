# PyStates - Country Builder Game

## Overview
PyStates is a country-building strategy game where you establish and develop your own nation on an unexplored procedurally generated map. Manage resources, population, infrastructure, and expand your territory to become a prosperous nation.

## Game Features
- **Procedurally Generated Map**: Each game features a unique randomly-generated world with varied terrain
- **Resource Management**: Manage food, wood, stone, and gold to sustain your nation
- **Infrastructure Building**: Construct farms, houses, and resource buildings
- **Population System**: Grow your population and manage their happiness
- **Territory Expansion**: Explore and claim new land for your growing nation
- **Economy**: Trade resources and manage your nation's wealth

## Requirements
- Python 3.8+
- pygame 2.5.2
- numpy 1.24.3

## Installation
```bash
pip install -r requirements.txt
```

## Running the Game
```bash
python main.py
```

## Game Controls
- **Mouse Click**: Select and place buildings
- **Q**: Quit game
- **P**: Pause game
- **SPACE**: End turn (turn-based actions)

## Game Mechanics

### Resources
- **Food**: Required to feed population (from farms)
- **Wood**: Used for construction (from forests)
- **Stone**: Used for building (from quarries)
- **Gold**: Currency for trading and advanced buildings

### Buildings
- **Farm**: Produces food (+2 food/turn)
- **House**: Provides housing for population growth
- **Woodcutter's Lodge**: Produces wood (+1 wood/turn)
- **Stone Quarry**: Produces stone (+1 stone/turn)

### Terrain Types
- **Grass**: Buildable, fertile land
- **Forest**: Contains wood resources
- **Mountain**: Contains stone resources
- **Water**: Not buildable, acts as natural borders

## Tips for Success
1. Start by building farms to feed your population
2. Build houses to enable population growth
3. Establish resource buildings near appropriate terrain
4. Monitor your resources to avoid shortages
5. Expand strategically to secure more resources

## Development
Created with Pygame for graphics and game loop management.

### Project Structure
```
PyStates/
├── main.py              # Main game entry point
├── game.py              # Game logic and state
├── world.py             # World/map generation
├── country.py           # Player country management
├── buildings.py         # Building definitions and mechanics
├── renderer.py          # Graphics rendering
└── requirements.txt     # Python dependencies
```

## License
Created as an educational project.
