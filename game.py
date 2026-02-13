"""Main game logic for PyStates."""

from world import World
from country import Country
from renderer import Renderer
import pygame


class Game:
    """Main game controller."""
    
    def __init__(self, country_name="My Nation"):
        """Initialize the game."""
        pygame.init()
        
        # Create world with realistic Earth-like geography
        self.world = World(width=100, height=60, use_realistic=True)
        
        # Create player country at a random location
        import random
        while True:
            start_x = random.randint(5, 45)
            start_y = random.randint(5, 45)
            if self.world.is_buildable(start_x, start_y):
                break
        
        self.country = Country(country_name, start_x, start_y)
        
        # Expand starting territory
        for dx in range(-2, 3):
            for dy in range(-2, 3):
                x, y = start_x + dx, start_y + dy
                if self.world.is_buildable(x, y):
                    self.country.add_territory(x, y)
        
        # Initialize renderer
        self.renderer = Renderer()
        
        # Game state
        self.running = True
        self.paused = False
        self.show_controls = False
        self.selected_building = None
        self.clock = pygame.time.Clock()
        self.fps = 60
        
        # Starting resources bonus
        self.country.resources["wood"] = 50
        self.country.resources["stone"] = 30
        self.country.resources["food"] = 40
    
    def handle_events(self):
        """Handle user input and events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    self.running = False
                elif event.key == pygame.K_p:
                    self.paused = not self.paused
                elif event.key == pygame.K_c:
                    self.show_controls = not self.show_controls
                elif event.key == pygame.K_SPACE:
                    if not self.paused:
                        self.advance_turn()
                
                # Building selection
                elif event.key == pygame.K_f:
                    self.selected_building = "farm"
                elif event.key == pygame.K_h:
                    self.selected_building = "house"
                elif event.key == pygame.K_w:
                    self.selected_building = "woodcutter"
                elif event.key == pygame.K_u:
                    self.selected_building = "quarry"
                elif event.key == pygame.K_m:
                    self.selected_building = "market"
                elif event.key == pygame.K_b:
                    self.selected_building = "barracks"
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Left click
                    self.handle_mouse_click(event.pos)
    
    def handle_mouse_click(self, mouse_pos):
        """Handle mouse click for building placement."""
        tile_coords = self.renderer.get_tile_at_mouse(mouse_pos)
        
        if tile_coords is None:
            return
        
        x, y = tile_coords
        
        if self.selected_building:
            # Try to place building
            success = self.country.place_building(self.selected_building, x, y, self.world)
            if success:
                print(f"Built {self.selected_building} at ({x}, {y})")
            else:
                print(f"Cannot build {self.selected_building} at ({x}, {y})")
        else:
            # Show tile info
            terrain_name = self.world.get_terrain_name(x, y)
            print(f"Clicked tile ({x}, {y}): {terrain_name}")
    
    def advance_turn(self):
        """Advance game by one turn."""
        completed = self.country.advance_turn()
        
        if completed:
            print(f"Turn {self.country.turn}: Buildings completed!")
        
        print(f"Turn {self.country.turn}: Food={self.country.resources['food']}, "
              f"Pop={int(self.country.population)}")
    
    def update(self):
        """Update game state."""
        pass
    
    def render(self):
        """Render the game."""
        self.renderer.render(self)
    
    def run(self):
        """Main game loop."""
        print(f"Welcome to PyStates!")
        print(f"Country: {self.country.name}")
        print(f"Capital at: ({self.country.capital_x}, {self.country.capital_y})")
        print(f"\nControls:")
        print(f"  F/H/W/U/M/B - Select building type (Farm/House/Woodcutter/Quarry/Market/Barracks)")
        print(f"  Click - Place building or view tile")
        print(f"  SPACE - Advance turn")
        print(f"  P - Pause")
        print(f"  C - Show controls")
        print(f"  Q - Quit")
        print(f"\nPress C in-game to view full controls reference!\n")
        
        while self.running:
            self.handle_events()
            self.update()
            self.render()
            self.clock.tick(self.fps)
        
        pygame.quit()


if __name__ == "__main__":
    game = Game("NewWorld")
    game.run()
