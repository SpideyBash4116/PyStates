"""PyStates - Country Building Game

Main entry point for the game.
"""

from game import Game


def main():
    """Start the game."""
    print("=" * 50)
    print("Welcome to PyStates!")
    print("Build and manage your own nation")
    print("=" * 50)
    
    # Game initialization
    game = Game("My First Nation")
    
    # Run the game
    game.run()


if __name__ == "__main__":
    main()
