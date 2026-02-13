#!/usr/bin/env python
"""Quick test to verify game initialization."""

from game import Game
import pygame

# Test that the game initializes correctly
game = Game('TestNation')
print('Game initialized successfully!')
print(f'Starting territory: {game.country.get_territory_size()} tiles')
print(f'Resources: Food={game.country.resources["food"]}, Wood={game.country.resources["wood"]}, Stone={game.country.resources["stone"]}')
print(f'Capital: ({game.country.capital_x}, {game.country.capital_y})')
pygame.quit()
print('✓ Game is ready to play!')
