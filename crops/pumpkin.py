from game_api import (
    Entities,
    North, South, East, West,
    move, harvest, can_harvest, plant,
    get_entity_type, get_world_size,
)

# カボチャは隣接する全マスが育つと巨大カボチャに合体して高収量になる。
# Dead_Pumpkin（枯れ、約20%）は新しい植物を植えると自動除去される。

def do_tile_pumpkin():
    entity = get_entity_type()
    if entity == Entities.Dead_Pumpkin:
        plant(Entities.Pumpkin)
    elif can_harvest():
        harvest()
        plant(Entities.Pumpkin)
    elif entity == None:  # noqa: E711
        plant(Entities.Pumpkin)

def farm_pumpkin():
    size = get_world_size()
    for y in range(size):
        if y % 2 == 0:
            for _ in range(size - 1):
                do_tile_pumpkin()
                move(East)
            do_tile_pumpkin()
        else:
            for _ in range(size - 1):
                do_tile_pumpkin()
                move(West)
            do_tile_pumpkin()
        if y < size - 1:
            move(North)

    for _ in range(size - 1):
        move(South)

while True:
    farm_pumpkin()
