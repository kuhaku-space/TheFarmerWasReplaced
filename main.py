from game_api import (
    Entities, Grounds,
    North, South, East, West,
    move, harvest, can_harvest, plant, till, swap,
    get_entity_type, get_ground_type, get_pos_x, get_pos_y, get_world_size,
    measure, spawn_drone,
)

# 農場を縦6分割して各ドローンが担当エリアを持つ。
# エリア割り当て（y座標の範囲）:
#   Grass     : y = 0 .. stripe-1
#   Carrot    : y = stripe .. 2*stripe-1
#   Sunflower : y = 2*stripe .. 3*stripe-1
#   Pumpkin   : y = 3*stripe .. 4*stripe-1
#   Cactus    : y = 4*stripe .. 5*stripe-1
#   Tree      : y = 5*stripe .. size-1

# ---- 共通ユーティリティ ----

def move_to(tx, ty):
    size = get_world_size()
    while get_pos_x() != tx:
        dx = tx - get_pos_x()
        if dx % size == 0:
            break
        if (dx % size) < (size / 2):
            move(East)
        else:
            move(West)
    while get_pos_y() != ty:
        dy = ty - get_pos_y()
        if dy % size == 0:
            break
        if (dy % size) < (size / 2):
            move(North)
        else:
            move(South)

# ---- Grass ----

def loop_grass():
    size = get_world_size()
    stripe = size // 6
    y0 = 0
    y1 = stripe - 1
    while True:
        move_to(0, y0)
        for y in range(y0, y1 + 1):
            if (y - y0) % 2 == 0:
                for _ in range(size - 1):
                    do_grass()
                    move(East)
                do_grass()
            else:
                for _ in range(size - 1):
                    do_grass()
                    move(West)
                do_grass()
            if y < y1:
                move(North)
        move_to(0, y0)

def do_grass():
    entity = get_entity_type()
    if entity == None:  # noqa: E711
        plant(Entities.Grass)
    elif entity != Entities.Grass:
        harvest()
        plant(Entities.Grass)
    elif can_harvest():
        harvest()
        plant(Entities.Grass)

# ---- Carrot ----

def loop_carrot():
    size = get_world_size()
    stripe = size // 6
    y0 = stripe
    y1 = stripe * 2 - 1
    # x=0 の1列のみ使い往復する
    move_to(0, y0)
    while True:
        for _ in range(y1 - y0):
            do_carrot()
            move(North)
        do_carrot()
        for _ in range(y1 - y0):
            do_carrot()
            move(South)
        do_carrot()

def do_carrot():
    if get_ground_type() != Grounds.Soil:
        till()
    entity = get_entity_type()
    if entity == None:  # noqa: E711
        plant(Entities.Carrot)
    elif entity != Entities.Carrot:
        harvest()
        plant(Entities.Carrot)
    elif can_harvest():
        harvest()
        plant(Entities.Carrot)

# ---- Sunflower ----

def loop_sunflower():
    size = get_world_size()
    stripe = size // 6
    y0 = stripe * 2
    y1 = stripe * 3 - 1
    max_petals = 0
    while True:
        # 収穫可能なヒマワリがあるか確認し、あれば最大花びら数を再スキャン
        if has_harvestable_sunflower(y0, y1):
            max_petals = scan_max_petals(y0, y1)
        # 最大花びら数と同じものを全部収穫
        harvest_sunflowers(y0, y1, max_petals)

def has_harvestable_sunflower(y0, y1):
    size = get_world_size()
    move_to(0, y0)
    for y in range(y0, y1 + 1):
        if (y - y0) % 2 == 0:
            for _ in range(size - 1):
                if can_harvest():
                    move_to(0, y0)
                    return True
                move(East)
            if can_harvest():
                move_to(0, y0)
                return True
        else:
            for _ in range(size - 1):
                if can_harvest():
                    move_to(0, y0)
                    return True
                move(West)
            if can_harvest():
                move_to(0, y0)
                return True
        if y < y1:
            move(North)
    move_to(0, y0)
    return False

def scan_max_petals(y0, y1):
    size = get_world_size()
    max_petals = 0
    move_to(0, y0)
    for y in range(y0, y1 + 1):
        if (y - y0) % 2 == 0:
            for _ in range(size - 1):
                p = measure()
                if p != None and p > max_petals:  # noqa: E711
                    max_petals = p
                move(East)
            p = measure()
            if p != None and p > max_petals:  # noqa: E711
                max_petals = p
        else:
            for _ in range(size - 1):
                p = measure()
                if p != None and p > max_petals:  # noqa: E711
                    max_petals = p
                move(West)
            p = measure()
            if p != None and p > max_petals:  # noqa: E711
                max_petals = p
        if y < y1:
            move(North)
    move_to(0, y0)
    return max_petals

def harvest_sunflowers(y0, y1, max_petals):
    size = get_world_size()
    move_to(0, y0)
    for y in range(y0, y1 + 1):
        if (y - y0) % 2 == 0:
            for _ in range(size - 1):
                do_sunflower(max_petals)
                move(East)
            do_sunflower(max_petals)
        else:
            for _ in range(size - 1):
                do_sunflower(max_petals)
                move(West)
            do_sunflower(max_petals)
        if y < y1:
            move(North)
    move_to(0, y0)

def do_sunflower(max_petals):
    entity = get_entity_type()
    if entity == None:  # noqa: E711
        plant(Entities.Sunflower)
    elif entity != Entities.Sunflower:
        harvest()
        plant(Entities.Sunflower)
    elif can_harvest() and max_petals != 0 and measure() == max_petals:
        harvest()
        plant(Entities.Sunflower)

# ---- Pumpkin ----

def loop_pumpkin():
    size = get_world_size()
    stripe = size // 6
    y0 = stripe * 3
    y1 = stripe * 4 - 1
    while True:
        move_to(0, y0)
        for y in range(y0, y1 + 1):
            if (y - y0) % 2 == 0:
                for _ in range(size - 1):
                    do_pumpkin()
                    move(East)
                do_pumpkin()
            else:
                for _ in range(size - 1):
                    do_pumpkin()
                    move(West)
                do_pumpkin()
            if y < y1:
                move(North)
        move_to(0, y0)

def do_pumpkin():
    entity = get_entity_type()
    if entity == None:  # noqa: E711
        plant(Entities.Pumpkin)
    elif entity == Entities.Dead_Pumpkin:
        plant(Entities.Pumpkin)
    elif entity != Entities.Pumpkin:
        harvest()
        plant(Entities.Pumpkin)
    elif can_harvest():
        harvest()
        plant(Entities.Pumpkin)

# ---- Cactus ----

def loop_cactus():
    size = get_world_size()
    stripe = size // 6
    y0 = stripe * 4
    y1 = stripe * 5 - 1
    while True:
        # 未植のマスにサボテンを植える
        for y in range(y0, y1 + 1):
            for x in range(size):
                move_to(x, y)
                entity = get_entity_type()
                if entity == None:  # noqa: E711
                    plant(Entities.Cactus)
                elif entity != Entities.Cactus:
                    harvest()
                    plant(Entities.Cactus)
        # 各行をバブルソートして連鎖収穫
        for y in range(y0, y1 + 1):
            bubble_sort_row(y, size)
        for y in range(y0, y1 + 1):
            move_to(0, y)
            if can_harvest():
                harvest()

def bubble_sort_row(y, size):
    swapped = True
    while swapped:
        swapped = False
        for x in range(size - 1):
            move_to(x, y)
            cur = measure()
            move(East)
            nxt = measure()
            if cur == None or nxt == None:  # noqa: E711
                continue
            if cur > nxt:
                move(West)
                swap(East)
                swapped = True

# ---- Tree ----

def loop_tree():
    size = get_world_size()
    stripe = size // 6
    y0 = stripe * 5
    y1 = size - 1
    while True:
        move_to(0, y0)
        for y in range(y0, y1 + 1):
            if (y - y0) % 2 == 0:
                for x in range(size - 1):
                    do_tree(x, y)
                    move(East)
                do_tree(size - 1, y)
            else:
                for x in range(size - 1, 0, -1):
                    do_tree(x, y)
                    move(West)
                do_tree(0, y)
            if y < y1:
                move(North)
        move_to(0, y0)

def do_tree(x, y):
    if (x + y) % 2 == 0:
        if can_harvest():
            harvest()
        if get_entity_type() == None:  # noqa: E711
            plant(Entities.Tree)
    else:
        if get_entity_type() != None:  # noqa: E711
            harvest()

# ---- エントリポイント ----

spawn_drone(loop_grass)
spawn_drone(loop_carrot)
spawn_drone(loop_sunflower)
spawn_drone(loop_pumpkin)
spawn_drone(loop_cactus)

# メインドローンは Tree を担当
loop_tree()
