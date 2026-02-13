"""World and map generation for PyStates game."""

import random
import numpy as np
import math

TERRAIN_GRASS = 0
TERRAIN_FOREST = 1
TERRAIN_MOUNTAIN = 2
TERRAIN_WATER = 3

TERRAIN_NAMES = {
    TERRAIN_GRASS: "Grass",
    TERRAIN_FOREST: "Forest",
    TERRAIN_MOUNTAIN: "Mountain",
    TERRAIN_WATER: "Water"
}

TERRAIN_COLORS = {
    TERRAIN_GRASS: (34, 139, 34),
    TERRAIN_FOREST: (0, 100, 0),
    TERRAIN_MOUNTAIN: (128, 128, 128),
    TERRAIN_WATER: (65, 105, 225)
}


class World:
    """Represents the game world/map."""
    
    def __init__(self, width=100, height=60, seed=None, use_realistic=True):
        """
        Initialize the world.
        
        Args:
            width: Width of the map in tiles
            height: Height of the map in tiles
            seed: Random seed for generation (None for random)
            use_realistic: Use realistic Earth-like geography if True
        """
        if seed is not None:
            random.seed(seed)
            np.random.seed(seed)
        
        self.width = width
        self.height = height
        self.terrain = np.zeros((height, width), dtype=int)
        self.water_bodies = np.zeros((height, width), dtype=int)
        
        if use_realistic:
            self._generate_realistic_terrain()
        else:
            self._generate_terrain()
    
    def _generate_realistic_terrain(self):
        """Generate terrain using Perlin-like noise for realistic continents."""
        # Start with water
        self.terrain[:] = TERRAIN_WATER
        
        # Create continents using multi-scale noise
        noise = self._generate_perlin_noise(self.width, self.height, scale=20)
        
        # Apply noise to create landmasses
        threshold = 0.4
        for y in range(self.height):
            for x in range(self.width):
                if noise[y, x] > threshold:
                    # Land
                    if noise[y, x] > 0.65:
                        # Mountain peaks
                        self.terrain[y, x] = TERRAIN_MOUNTAIN
                    elif noise[y, x] > 0.55:
                        # Forests
                        if random.random() > 0.3:
                            self.terrain[y, x] = TERRAIN_FOREST
                        else:
                            self.terrain[y, x] = TERRAIN_GRASS
                    else:
                        # Rolling grassland
                        self.terrain[y, x] = TERRAIN_GRASS
    
    def _generate_perlin_noise(self, width, height, scale=10):
        """Generate Perlin-like noise for realistic terrain."""
        # Create base noise
        noise = np.zeros((height, width))
        
        # Multiple octaves for natural-looking terrain
        for octave in range(4):
            freq = 1 / (scale / (2 ** octave))
            ampl = 1 / (2 ** octave)
            
            for y in range(height):
                for x in range(width):
                    # Simple value noise
                    xi = (x * freq) % 100
                    yi = (y * freq) % 100
                    
                    # Smooth interpolation
                    sample = math.sin(xi) * math.cos(yi) * ampl
                    noise[y, x] += sample
        
        # Normalize
        noise = (noise - noise.min()) / (noise.max() - noise.min())
        return noise
    
    def _generate_terrain(self):
        """Generate the terrain map using noise-based algorithm."""
        # Start with all grass
        self.terrain[:] = TERRAIN_GRASS
        
        # Add water bodies
        self._generate_water()
        
        # Add forests and mountains
        self._generate_forests()
        self._generate_mountains()
    
    def _generate_water(self):
        """Generate water bodies (lakes and coastlines)."""
        # Create some random water blobs
        num_water_areas = random.randint(2, 5)
        
        for _ in range(num_water_areas):
            x = random.randint(0, self.width - 1)
            y = random.randint(0, self.height - 1)
            size = random.randint(3, 8)
            
            # Create water blob
            self._blob_fill(x, y, size, TERRAIN_WATER)
    
    def _generate_forests(self):
        """Generate forest areas."""
        num_forests = random.randint(5, 10)
        
        for _ in range(num_forests):
            x = random.randint(0, self.width - 1)
            y = random.randint(0, self.height - 1)
            size = random.randint(3, 6)
            
            if self.terrain[y, x] == TERRAIN_GRASS:
                self._blob_fill(x, y, size, TERRAIN_FOREST)
    
    def _generate_mountains(self):
        """Generate mountain ranges."""
        num_mountains = random.randint(3, 7)
        
        for _ in range(num_mountains):
            x = random.randint(0, self.width - 1)
            y = random.randint(0, self.height - 1)
            size = random.randint(2, 5)
            
            if self.terrain[y, x] == TERRAIN_GRASS:
                self._blob_fill(x, y, size, TERRAIN_MOUNTAIN)
    
    def _blob_fill(self, center_x, center_y, size, terrain_type):
        """Fill a circular/blob area with a terrain type."""
        for dy in range(-size, size + 1):
            for dx in range(-size, size + 1):
                x = center_x + dx
                y = center_y + dy
                
                # Check bounds
                if 0 <= x < self.width and 0 <= y < self.height:
                    # Distance check for blob shape
                    distance = (dx ** 2 + dy ** 2) ** 0.5
                    if distance <= size:
                        # Don't overwrite water
                        if terrain_type != TERRAIN_WATER or self.terrain[y, x] != TERRAIN_WATER:
                            if terrain_type == TERRAIN_WATER or self.terrain[y, x] == TERRAIN_GRASS:
                                self.terrain[y, x] = terrain_type
    
    def get_terrain(self, x, y):
        """Get terrain type at coordinates."""
        if 0 <= x < self.width and 0 <= y < self.height:
            return self.terrain[y, x]
        return TERRAIN_WATER
    
    def get_terrain_name(self, x, y):
        """Get human-readable terrain name."""
        terrain = self.get_terrain(x, y)
        return TERRAIN_NAMES.get(terrain, "Unknown")
    
    def get_terrain_color(self, x, y):
        """Get RGB color for terrain type."""
        terrain = self.get_terrain(x, y)
        return TERRAIN_COLORS.get(terrain, (0, 0, 0))
    
    def is_buildable(self, x, y):
        """Check if a tile can have buildings placed on it."""
        terrain = self.get_terrain(x, y)
        return terrain in [TERRAIN_GRASS, TERRAIN_FOREST, TERRAIN_MOUNTAIN]
    
    def get_neighbors(self, x, y, radius=1):
        """Get tiles within a certain radius."""
        neighbors = []
        for dy in range(-radius, radius + 1):
            for dx in range(-radius, radius + 1):
                nx, ny = x + dx, y + dy
                if 0 <= nx < self.width and 0 <= ny < self.height:
                    if not (dx == 0 and dy == 0):
                        neighbors.append((nx, ny, self.get_terrain(nx, ny)))
        return neighbors
