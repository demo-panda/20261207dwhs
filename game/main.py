import pyxel

x = 72
y = 52

def update():
    global x, y

    if pyxel.btn(pyxel.KEY_LEFT):
        x = max(0, x - 2)
    if pyxel.btn(pyxel.KEY_RIGHT):
        x = min(pyxel.width - 16, x + 2)
    if pyxel.btn(pyxel.KEY_UP):
        y = max(0, y - 2)
    if pyxel.btn(pyxel.KEY_DOWN):
        y = min(pyxel.height - 16, y + 2)

def draw():
    pyxel.cls(1)
    pyxel.rect(x, y, 16, 16, 11)

pyxel.init(160, 120)
pyxel.run(update, draw)