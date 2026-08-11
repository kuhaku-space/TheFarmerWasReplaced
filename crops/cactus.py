from game_api import (
    Entities,
    North, South, East, West,
    move, harvest, can_harvest, plant,
    get_entity_type, get_world_size, measure, swap,
)

# サボテンは整列条件（北・東が自分以上、南・西が自分以下）を満たすと
# 連鎖収穫が発生し n² 個獲得できる。
# バブルソートで East 方向に昇順整列してから収穫する。

def move_to(tx, ty):
    while get_pos_x() != tx:
        if get_pos_x() < tx:
            move(East)
        else:
            move(West)
    while get_pos_y() != ty:
        if get_pos_y() < ty:
            move(North)
        else:
            move(South)

def bubble_sort_row(y, size):
    swapped = True
    while swapped:
        swapped = False
        for x in range(size - 1):
            move_to(x, y)
            cur = measure()
            move(East)
            nxt = measure()
            if cur > nxt:
                move(West)
                swap(East)
                swapped = True

def farm_cactus():
    size = get_world_size()

    # 全マスにサボテンを植える
    for y in range(size):
        for x in range(size):
            move_to(x, y)
            if get_entity_type() == None:
                plant(Entities.Cactus)

    # 各行をバブルソートで整列
    for y in range(size):
        bubble_sort_row(y, size)

    # 各行の最小値（x=0）を収穫すると連鎖収穫が発生
    for y in range(size):
        move_to(0, y)
        if can_harvest():
            harvest()

while True:
    farm_cactus()
