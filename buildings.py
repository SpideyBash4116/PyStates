"""Building definitions and mechanics for PyStates."""

class Building:
    """Base class for buildings."""
    
    def __init__(self, x, y, building_type):
        """Initialize a building."""
        self.x = x
        self.y = y
        self.building_type = building_type
        self.completed = False
        self.construction_turns = 1
        self.turns_remaining = building_type.get("construction_time", 1)
    
    def advance_turn(self):
        """Advance building construction."""
        self.turns_remaining -= 1
        if self.turns_remaining <= 0:
            self.completed = True
            return True
        return False
    
    def get_production(self):
        """Get resources produced per turn."""
        if not self.completed:
            return {}
        return self.building_type.get("production", {})
    
    def get_cost(self):
        """Get construction cost."""
        return self.building_type.get("cost", {})
    
    def get_name(self):
        """Get building name."""
        return self.building_type.get("name", "Unknown")


# Building type definitions
BUILDING_TYPES = {
    "farm": {
        "name": "Farm",
        "cost": {"wood": 5, "stone": 0},
        "construction_time": 1,
        "production": {"food": 2},
        "max_per_tile": 1,
        "color": (255, 215, 0)
    },
    "house": {
        "name": "House",
        "cost": {"wood": 10, "stone": 5},
        "construction_time": 2,
        "production": {"housing": 1},
        "max_per_tile": 1,
        "color": (210, 105, 30)
    },
    "woodcutter": {
        "name": "Woodcutter's Lodge",
        "cost": {"wood": 0, "stone": 5},
        "construction_time": 1,
        "production": {"wood": 1},
        "max_per_tile": 1,
        "color": (101, 67, 33)
    },
    "quarry": {
        "name": "Stone Quarry",
        "cost": {"wood": 5, "stone": 0},
        "construction_time": 1,
        "production": {"stone": 1},
        "max_per_tile": 1,
        "color": (128, 128, 128)
    },
    "market": {
        "name": "Market",
        "cost": {"wood": 20, "stone": 10},
        "construction_time": 3,
        "production": {"trade": 1},
        "max_per_tile": 1,
        "color": (255, 0, 0)
    },
    "barracks": {
        "name": "Barracks",
        "cost": {"wood": 15, "stone": 15},
        "construction_time": 2,
        "production": {"defense": 1},
        "max_per_tile": 1,
        "color": (139, 0, 0)
    }
}


def get_building_type(building_name):
    """Get building type definition."""
    return BUILDING_TYPES.get(building_name)


def get_available_buildings():
    """Get list of all available buildings."""
    return list(BUILDING_TYPES.keys())
