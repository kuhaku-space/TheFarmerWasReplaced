from game_api import (
    Entities,
    North, South, East, West,
    move, harvest, can_harvest, plant,
    get_entity_type, get_world_size,
)

# 木は隣接する木が多いと成長が遅くなるため市松模様に配置する。
# (x + y) % 2 == 0 のマスのみ使用し、隣接を避ける。

def do_tile_tree(x, y):
    if (x + y) % 2 == 0:
        if can_harvest():
            harvest()
        if get_entity_type() == None:
            plant(Entities.Tree)
    else:
        # 非配置マスに他の植物があれば除去
        if get_entity_type() != None:
            harvest()

def farm_tree():
    size = get_world_size()
    for y in range(size):
        if y % 2 == 0:
            for x in range(size - 1):
                do_tile_tree(x, y)
                move(East)
            do_tile_tree(size - 1, y)
        else:
            for x in range(size - 1, 0, -1):
                do_tile_tree(x, y)
                move(West)
            do_tile_tree(0, y)
        if y < size - 1:
            move(North)

    for _ in range(size - 1):
        move(South)

while True:
    farm_tree()
