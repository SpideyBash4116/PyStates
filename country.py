"""Player country management for PyStates."""

from buildings import Building, get_building_type


class Country:
    """Represents the player's country."""
    
    def __init__(self, name, capital_x, capital_y):
        """
        Initialize a country.
        
        Args:
            name: Country name
            capital_x: X coordinate of capital
            capital_y: Y coordinate of capital
        """
        self.name = name
        self.capital_x = capital_x
        self.capital_y = capital_y
        
        # Territory (set of owned tile coordinates)
        self.territory = set()
        self.territory.add((capital_x, capital_y))
        
        # Resources
        self.resources = {
            "food": 20,
            "wood": 20,
            "stone": 10,
            "gold": 0
        }
        
        # Population
        self.population = 5
        self.max_population = 5
        self.population_happiness = 0.7  # 0.0 to 1.0
        
        # Buildings
        self.buildings = []
        self.buildings_by_tile = {}  # (x, y) -> Building
        
        # Economy
        self.trade_routes = []
        self.defense_level = 0
        
        # Game stats
        self.turn = 0
        self.age = "Ancient"
    
    def add_territory(self, x, y):
        """Add a tile to the country's territory."""
        self.territory.add((x, y))
    
    def owns_tile(self, x, y):
        """Check if country owns a tile."""
        return (x, y) in self.territory
    
    def get_territory_size(self):
        """Get number of tiles owned."""
        return len(self.territory)
    
    def place_building(self, building_name, x, y, world):
        """
        Place a building.
        
        Args:
            building_name: Name of building type
            x: X coordinate
            y: Y coordinate
            world: World object for terrain checks
            
        Returns:
            True if successful, False otherwise
        """
        # Check if we own the tile
        if not self.owns_tile(x, y):
            return False
        
        # Check if tile is buildable
        if not world.is_buildable(x, y):
            return False
        
        # Check if already has building
        if (x, y) in self.buildings_by_tile:
            return False
        
        # Get building type
        building_type = get_building_type(building_name)
        if not building_type:
            return False
        
        # Check resources
        cost = building_type.get("cost", {})
        for resource, amount in cost.items():
            if self.resources.get(resource, 0) < amount:
                return False
        
        # Deduct resources
        for resource, amount in cost.items():
            self.resources[resource] -= amount
        
        # Create building
        building = Building(x, y, building_type)
        self.buildings.append(building)
        self.buildings_by_tile[(x, y)] = building
        
        return True
    
    def advance_turn(self):
        """Advance time by one turn."""
        self.turn += 1
        
        # Advance building construction
        completed_buildings = []
        for building in self.buildings:
            if building.advance_turn():
                completed_buildings.append(building)
        
        # Produce resources
        self._produce_resources()
        
        # Consume resources (food)
        self._consume_resources()
        
        # Update population
        self._update_population()
        
        return completed_buildings
    
    def _produce_resources(self):
        """Calculate and add produced resources."""
        for building in self.buildings:
            production = building.get_production()
            for resource, amount in production.items():
                if resource == "housing":
                    self.max_population += amount
                else:
                    self.resources[resource] = self.resources.get(resource, 0) + amount
    
    def _consume_resources(self):
        """Calculate and consume resources (mainly food)."""
        food_needed = self.population * 1
        
        if self.resources["food"] >= food_needed:
            self.resources["food"] -= food_needed
            self.population_happiness = min(1.0, self.population_happiness + 0.05)
        else:
            # Starvation
            self.resources["food"] = 0
            shortage = food_needed - self.resources.get("food", 0)
            self.population = max(1, self.population - int(shortage / 2))
            self.population_happiness = max(0.0, self.population_happiness - 0.2)
    
    def _update_population(self):
        """Update population growth."""
        if self.population < self.max_population:
            # Natural growth based on happiness
            growth_rate = 0.15 * self.population_happiness
            new_pop = self.population + growth_rate
            self.population = min(self.max_population, new_pop)
    
    def get_stats(self):
        """Get summary of country stats."""
        return {
            "name": self.name,
            "turn": self.turn,
            "territory": self.get_territory_size(),
            "population": int(self.population),
            "max_population": self.max_population,
            "happiness": f"{self.population_happiness * 100:.1f}%",
            "resources": self.resources.copy(),
            "buildings": len(self.buildings),
            "completed_buildings": sum(1 for b in self.buildings if b.completed)
        }
