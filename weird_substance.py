from game_api import (
    Entities, Items, Grounds,
    North, South,
    move, harvest, can_harvest, plant, till,
    use_item, get_ground_type, get_entity_type, get_world_size,
)
# Weird_Substance 生産スクリプト
# 肥料を使って植物を収穫すると、通常ドロップの半量が Weird_Substance になる
#
# ニンジンの成長時間（約6秒）に合わせて必要最小限のマス数だけ使う。
# x=0 の1列を往復するだけなので移動コストが最小になる。

def do_tile():
    if get_ground_type() != Grounds.Soil:
        till()
    if can_harvest():
        use_item(Items.Fertilizer)
        harvest()
    if get_entity_type() == None:
        plant(Entities.Carrot)

def farm():
    size = get_world_size()
    do_tile()
    for _ in range(size - 1):
        move(North)
        do_tile()
    for _ in range(size - 1):
        move(South)
        do_tile()

while True:
    farm()
