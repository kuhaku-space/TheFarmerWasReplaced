from game_api import (
    Entities, Grounds,
    North, South, East, West,
    move, harvest, can_harvest, plant, till,
    get_entity_type, get_ground_type, get_world_size,
)

def farm_grass():
    size = get_world_size()
    for y in range(size):
        if y % 2 == 0:
            for x in range(size - 1):
                do_tile_grass()
                move(East)
            do_tile_grass()
        else:
            for x in range(size - 1):
                do_tile_grass()
                move(West)
            do_tile_grass()
        if y < size - 1:
            move(North)

def do_tile_grass():
    if can_harvest():
        harvest()
    if get_entity_type() == None:
        plant(Entities.Grass)

while True:
    farm_grass()
