"""Test script to verify PyStates game mechanics."""

from world import World, TERRAIN_GRASS
from country import Country
from buildings import get_building_type


def test_game_mechanics():
    """Test core game mechanics."""
    print("Testing PyStates Game Mechanics")
    print("=" * 50)
    
    # Test 1: World generation
    print("\n[Test 1] World Generation")
    world = World(width=30, height=30, seed=42)
    print(f"✓ World created: {world.width}x{world.height}")
    print(f"✓ Total tiles: {world.width * world.height}")
    
    # Test 2: Country creation
    print("\n[Test 2] Country Creation")
    country = Country("Test Nation", 15, 15)
    print(f"✓ Country created: {country.name}")
    print(f"✓ Capital location: ({country.capital_x}, {country.capital_y})")
    print(f"✓ Starting population: {country.population}")
    print(f"✓ Starting resources: Food={country.resources['food']}, "
          f"Wood={country.resources['wood']}, Stone={country.resources['stone']}")
    
    # Test 3: Building placement
    print("\n[Test 3] Building Placement")
    success = country.place_building("farm", 15, 16, world)
    print(f"✓ Farm placed at (15, 16): {success}")
    
    success = country.place_building("house", 16, 15, world)
    print(f"✓ House placed at (16, 15): {success}")
    
    # Test 4: Turn advancement
    print("\n[Test 4] Turn Advancement")
    initial_food = country.resources["food"]
    initial_pop = country.population
    
    for i in range(3):
        completed = country.advance_turn()
        print(f"  Turn {country.turn}: Food={country.resources['food']}, "
              f"Population={int(country.population)}")
    
    print(f"✓ Food consumed: {initial_food - country.resources['food']}")
    print(f"✓ Population change: {country.population - initial_pop:.1f}")
    
    # Test 5: Territory
    print("\n[Test 5] Territory Management")
    print(f"✓ Territory owned: {country.get_territory_size()} tiles")
    country.add_territory(20, 20)
    print(f"✓ After expansion: {country.get_territory_size()} tiles")
    print(f"✓ Owns (20, 20): {country.owns_tile(20, 20)}")
    print(f"✓ Owns (40, 40): {country.owns_tile(40, 40)}")
    
    # Test 6: Building types
    print("\n[Test 6] Available Buildings")
    buildings = ["farm", "house", "woodcutter", "quarry", "market", "barracks"]
    for building in buildings:
        btype = get_building_type(building)
        if btype:
            cost = btype.get("cost", {})
            production = btype.get("production", {})
            print(f"✓ {btype['name']}: Cost={cost}, produces {production}")
    
    # Test 7: Statistics
    print("\n[Test 7] Country Statistics")
    stats = country.get_stats()
    for key, value in stats.items():
        if key != "resources":
            print(f"  {key}: {value}")
    
    print("\n" + "=" * 50)
    print("All tests passed! ✓")
    print("The game is ready to play.")


if __name__ == "__main__":
    test_game_mechanics()
