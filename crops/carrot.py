from game_api import (
    Entities, Grounds,
    North, South,
    move, harvest, can_harvest, plant, till,
    get_entity_type, get_ground_type, get_world_size,
)

# x=0 の1列のみ使用。成長サイクル（約6秒）に対して
# size マスの往復コストが小さいため無駄なく収穫できる。

def do_tile_carrot():
    if get_ground_type() != Grounds.Soil:
        till()
    if can_harvest():
        harvest()
    if get_entity_type() == None:
        plant(Entities.Carrot)

def farm_carrot():
    size = get_world_size()
    do_tile_carrot()
    for _ in range(size - 1):
        move(North)
        do_tile_carrot()
    for _ in range(size - 1):
        move(South)
        do_tile_carrot()

while True:
    farm_carrot()
