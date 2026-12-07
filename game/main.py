import pyxel

def update():
    pass

def draw():
    pyxel.cls(1)
    pyxel.rect(72, 52, 16, 16, 11)

pyxel.init(160, 120)
pyxel.run(update, draw)