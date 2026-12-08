import pyxel

DEPART_X = 60
DEPART_Y = 60

# murs autour de la map : (x, y, largeur, hauteur)
MURS = [
    (0, 20, 128, 5),    # haut
    (0, 125, 128, 3),   # bas
    (0, 20, 5, 108),    # gauche
    (125, 20, 3, 108)   # droite
]

x = DEPART_X
y = DEPART_Y

def recommencer():
    global x, y
    x = DEPART_X
    y = DEPART_Y

def touche_mur(nx, ny):
    for mx, my, largeur, hauteur in MURS:
        if nx < mx + largeur and nx + 10 > mx and ny < my + hauteur and ny + 10 > my:
            return True
    return False

def update():
    global x, y
    ancien_x = x
    ancien_y = y

    if pyxel.btnp(pyxel.KEY_R):
        recommencer()
        return
    if pyxel.btnp(pyxel.KEY_RIGHT, hold=10, repeat=2):
        x += 5
    if pyxel.btnp(pyxel.KEY_LEFT, hold=10, repeat=2):
        x -= 5
    if touche_mur(x, ancien_y):
        x = ancien_x

    if pyxel.btnp(pyxel.KEY_UP, hold=10, repeat=2):
        y -= 5
    if pyxel.btnp(pyxel.KEY_DOWN, hold=10, repeat=2):
        y += 5
    if touche_mur(x, y):
        y = ancien_y

    if pyxel.btnp(pyxel.KEY_Q):
        pyxel.quit()

def draw():
    pyxel.cls(0)
    for mx, my, largeur, hauteur in MURS:
        pyxel.rect(mx, my, largeur, hauteur, 13)
    pyxel.text(5, 5, "Niveau : 1/3", 7)
    pyxel.text(5, 13, "R : recommencer | Q : quitter", 7)
    pyxel.rect(x, y, 10, 10, 11)

pyxel.init(128, 128, title="Exemple Pyxel")
pyxel.run(update, draw)