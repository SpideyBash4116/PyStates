"""Game rendering and UI for PyStates."""

import pygame
from world import TERRAIN_COLORS, TERRAIN_NAMES


class Renderer:
    """Handles all rendering for the game."""
    
    def __init__(self, screen_width=1400, screen_height=850):
        """Initialize the renderer."""
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.screen = pygame.display.set_mode((screen_width, screen_height))
        pygame.display.set_caption("PyStates - Country Builder | Real World Map")
        
        # Fonts
        self.font_large = pygame.font.Font(None, 36)
        self.font_medium = pygame.font.Font(None, 24)
        self.font_small = pygame.font.Font(None, 18)
        
        # Colors
        self.COLOR_BLACK = (0, 0, 0)
        self.COLOR_WHITE = (255, 255, 255)
        self.COLOR_GRAY = (128, 128, 128)
        self.COLOR_DARK_GRAY = (64, 64, 64)
        self.COLOR_LIGHT_GRAY = (200, 200, 200)
        self.COLOR_GOLD = (255, 215, 0)
        self.COLOR_SELECTED = (255, 255, 0)
        self.COLOR_OWNED = (144, 238, 144)
        
        # Map display settings - smaller tiles for larger map
        self.tile_size = 8
        self.map_x = 10
        self.map_y = 10
        self.map_width = 100
        self.map_height = 60
    
    def render(self, game):
        """Render the entire game screen."""
        self.screen.fill(self.COLOR_DARK_GRAY)
        
        # Draw map
        self._draw_map(game)
        
        # Draw UI panels
        self._draw_info_panel(game)
        self._draw_resources_panel(game)
        self._draw_building_menu(game)
        
        # Draw controls hint
        self._draw_controls_hint()
        
        # Draw controls overlay if requested
        if game.show_controls:
            self._draw_controls()
        
        # Update display
        pygame.display.flip()
    
    def _draw_map(self, game):
        """Draw the game map."""
        world = game.world
        country = game.country
        
        for y in range(world.height):
            for x in range(world.width):
                # Calculate screen position
                screen_x = self.map_x + x * self.tile_size
                screen_y = self.map_y + y * self.tile_size
                
                # Draw terrain
                color = world.get_terrain_color(x, y)
                pygame.draw.rect(
                    self.screen,
                    color,
                    (screen_x, screen_y, self.tile_size, self.tile_size)
                )
                
                # Draw ownership overlay
                if country.owns_tile(x, y):
                    pygame.draw.rect(
                        self.screen,
                        self.COLOR_OWNED,
                        (screen_x, screen_y, self.tile_size, self.tile_size),
                        1
                    )
                
                # Draw buildings
                if (x, y) in country.buildings_by_tile:
                    building = country.buildings_by_tile[(x, y)]
                    color = building.building_type.get("color", (255, 0, 0))
                    pygame.draw.rect(
                        self.screen,
                        color,
                        (screen_x + 2, screen_y + 2, self.tile_size - 4, self.tile_size - 4)
                    )
                    
                    # Draw construction progress
                    if not building.completed:
                        progress = 1 - (building.turns_remaining / building.construction_turns)
                        bar_width = int((self.tile_size - 4) * progress)
                        pygame.draw.rect(
                            self.screen,
                            (100, 255, 100),
                            (screen_x + 2, screen_y + self.tile_size - 6, bar_width, 4)
                        )
                
                # Draw grid
                pygame.draw.rect(
                    self.screen,
                    self.COLOR_GRAY,
                    (screen_x, screen_y, self.tile_size, self.tile_size),
                    1
                )
        
        # Draw capital indicator
        if country.capital_x is not None:
            cap_x = self.map_x + country.capital_x * self.tile_size
            cap_y = self.map_y + country.capital_y * self.tile_size
            pygame.draw.circle(
                self.screen,
                self.COLOR_GOLD,
                (cap_x + self.tile_size // 2, cap_y + self.tile_size // 2),
                8
            )
    
    def _draw_info_panel(self, game):
        """Draw information panel on the right."""
        panel_x = self.map_x + self.map_width * self.tile_size + 20
        panel_y = self.map_y
        panel_width = self.screen_width - panel_x - 10
        
        # Panel background
        pygame.draw.rect(
            self.screen,
            self.COLOR_GRAY,
            (panel_x, panel_y, panel_width, 300)
        )
        pygame.draw.rect(
            self.screen,
            self.COLOR_WHITE,
            (panel_x, panel_y, panel_width, 300),
            2
        )
        
        # Title
        title = self.font_large.render(game.country.name, True, self.COLOR_WHITE)
        self.screen.blit(title, (panel_x + 10, panel_y + 10))
        
        # Country stats
        y_offset = panel_y + 50
        stats = game.country.get_stats()
        
        lines = [
            f"Turn: {stats['turn']}",
            f"Population: {stats['population']}/{stats['max_population']}",
            f"Territory: {stats['territory']} tiles",
            f"Happiness: {stats['happiness']}",
            f"Buildings: {stats['completed_buildings']}/{stats['buildings']}"
        ]
        
        for line in lines:
            text = self.font_small.render(line, True, self.COLOR_WHITE)
            self.screen.blit(text, (panel_x + 10, y_offset))
            y_offset += 25
    
    def _draw_resources_panel(self, game):
        """Draw resources panel."""
        panel_x = self.map_x + self.map_width * self.tile_size + 20
        panel_y = self.map_y + 350
        panel_width = self.screen_width - panel_x - 10
        
        # Panel background
        pygame.draw.rect(
            self.screen,
            self.COLOR_GRAY,
            (panel_x, panel_y, panel_width, 180)
        )
        pygame.draw.rect(
            self.screen,
            self.COLOR_WHITE,
            (panel_x, panel_y, panel_width, 180),
            2
        )
        
        # Title
        title = self.font_medium.render("Resources", True, self.COLOR_WHITE)
        self.screen.blit(title, (panel_x + 10, panel_y + 10))
        
        # Resources
        y_offset = panel_y + 40
        resources = game.country.resources
        
        for resource_name in ["food", "wood", "stone", "gold"]:
            amount = resources.get(resource_name, 0)
            text = self.font_small.render(
                f"{resource_name.capitalize()}: {amount}",
                True,
                self.COLOR_GOLD
            )
            self.screen.blit(text, (panel_x + 10, y_offset))
            y_offset += 25
    
    def _draw_building_menu(self, game):
        """Draw building menu at the bottom."""
        menu_y = self.map_y + self.map_height * self.tile_size + 20
        
        title = self.font_medium.render("Buildings (F: Farm, H: House, W: Woodcutter, U: Quarry, M: Market, B: Barracks) | Press C for full controls", True, self.COLOR_WHITE)
        self.screen.blit(title, (self.map_x, menu_y))
    
    def get_tile_at_mouse(self, mouse_pos):
        """Convert mouse position to tile coordinates."""
        x = mouse_pos[0] - self.map_x
        y = mouse_pos[1] - self.map_y
        
        if x < 0 or y < 0:
            return None
        
        tile_x = x // self.tile_size
        tile_y = y // self.tile_size
        
        if tile_x >= self.map_width or tile_y >= self.map_height:
            return None
        
        return (tile_x, tile_y)
    
    def get_screen_pos(self, tile_x, tile_y):
        """Convert tile coordinates to screen position."""
        screen_x = self.map_x + tile_x * self.tile_size
        screen_y = self.map_y + tile_y * self.tile_size
        return (screen_x, screen_y)
    
    def _draw_controls_hint(self):
        """Draw the controls hint in the corner."""
        hint_text = self.font_small.render("Push C for Controls", True, self.COLOR_LIGHT_GRAY)
        self.screen.blit(hint_text, (self.screen_width - 200, 10))
    
    def _draw_controls(self):
        """Draw the controls overlay."""
        # Overlay background
        overlay = pygame.Surface((self.screen_width, self.screen_height))
        overlay.set_alpha(200)
        overlay.fill(self.COLOR_BLACK)
        self.screen.blit(overlay, (0, 0))
        
        # Controls text
        controls_data = [
            ("GAME CONTROLS", ""),
            ("", ""),
            ("BUILDING SELECTION", ""),
            ("F", "Farm - Produces food"),
            ("H", "House - Enables population growth"),
            ("W", "Woodcutter's Lodge - Produces wood"),
            ("U", "Quarry - Produces stone"),
            ("M", "Market - Advanced trading"),
            ("B", "Barracks - Defense"),
            ("", ""),
            ("GENERAL", ""),
            ("Click", "Place building or inspect tile"),
            ("SPACE", "Advance one turn"),
            ("P", "Pause/Resume game"),
            ("C", "Show/Hide controls"),
            ("Q", "Quit game"),
        ]
        
        start_x = 150
        start_y = 100
        y_offset = start_y
        
        for key, description in controls_data:
            if key == "" and description == "":
                y_offset += 15
            elif key == "":
                # Note text
                text = self.font_small.render(description, True, self.COLOR_LIGHT_GRAY)
                self.screen.blit(text, (start_x + 200, y_offset))
                y_offset += 25
            elif key.isupper() or key == "Click" or key == "SPACE":
                # Section header or control key
                if key in ["GAME CONTROLS", "BUILDING SELECTION", "GENERAL"]:
                    text = self.font_medium.render(key, True, self.COLOR_GOLD)
                    self.screen.blit(text, (start_x, y_offset))
                else:
                    # Control key and description
                    key_text = self.font_small.render(f"{key}:", True, self.COLOR_SELECTED)
                    self.screen.blit(key_text, (start_x + 20, y_offset))
                    
                    desc_text = self.font_small.render(description, True, self.COLOR_WHITE)
                    self.screen.blit(desc_text, (start_x + 200, y_offset))
                y_offset += 30
            else:
                y_offset += 25
        
        # Footer
        footer = self.font_small.render("Press C to close controls", True, self.COLOR_GRAY)
        self.screen.blit(footer, (self.screen_width - 400, self.screen_height - 40))
