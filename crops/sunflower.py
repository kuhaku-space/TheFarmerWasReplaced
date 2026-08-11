from game_api import (
    Entities,
    North, South, East, West,
    move, harvest, can_harvest, plant,
    get_entity_type, get_world_size, measure,
)

# ヒマワリは最多花びらのものだけ収穫可能。
# それ以外を収穫すると農場全体が全滅するため、
# 2パス方式で最大値を先に確認してから収穫する。

def get_max_petals():
    size = get_world_size()
    max_petals = 0
    for y in range(size):
        if y % 2 == 0:
            for x in range(size - 1):
                petals = measure()
                if petals > max_petals:
                    max_petals = petals
                move(East)
            petals = measure()
            if petals > max_petals:
                max_petals = petals
        else:
            for x in range(size - 1):
                petals = measure()
                if petals > max_petals:
                    max_petals = petals
                move(West)
            petals = measure()
            if petals > max_petals:
                max_petals = petals
        if y < size - 1:
            move(North)
    # 南端まで戻る
    for _ in range(size - 1):
        move(South)
    return max_petals

def farm_sunflower():
    size = get_world_size()
    max_petals = get_max_petals()

    for y in range(size):
        if y % 2 == 0:
            for x in range(size - 1):
                do_tile_sunflower(max_petals)
                move(East)
            do_tile_sunflower(max_petals)
        else:
            for x in range(size - 1):
                do_tile_sunflower(max_petals)
                move(West)
            do_tile_sunflower(max_petals)
        if y < size - 1:
            move(North)

    for _ in range(size - 1):
        move(South)

def do_tile_sunflower(max_petals):
    if get_entity_type() == None:
        plant(Entities.Sunflower)
    elif can_harvest() and measure() == max_petals:
        harvest()
        plant(Entities.Sunflower)

while True:
    farm_sunflower()
