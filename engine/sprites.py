"""Characters and props, drawn as text: each letter is one pixel of a colour in the key."""

HERO = """
..hhhhhh..
.hhhhhhhh.
.hssssssh.
.sswssswss
.ssbsssbss
.ssssssss.
.sssmmsss.
..ssssss..
...jjjj...
.jjjjjjjj.
jjjjjjjjjj
jjjjjjjjjj
ssjjjjjjss
..pppppp..
..pp..pp..
..kk..kk..
"""
HERO_KEY = {"h": "brown", "s": "skin", "w": "white", "b": "black", "m": "red", "j": "teal", "p": "navy", "k": "black"}

GIRL = """
..hhhhhh..
.hhhhhhhh.
hhssssssh.
hsswssswsh
hssbsssbsh
hssssssssh
hsssmmsssh
h.ssssss.h
...jjjj...
.jjjjjjjj.
jjjjjjjjjj
jjjjjjjjjj
ssjjjjjjss
..jjjjjj..
...ss.ss..
...kk.kk..
"""
GIRL_KEY = {"h": "black", "s": "skin2", "w": "white", "b": "black", "m": "red", "j": "pink", "k": "black"}

CAT = """
k...k.
kk.kk.
kkkkk.
kwkwk.
kkkkkkk
.kkkkkk
.k.k.k.
"""
CAT_KEY = {"k": "dark", "w": "yellow"}

PIZZA = """
.yyyyy
yryyry
.yyry.
..yy..
"""
PIZZA_KEY = {"y": "gold", "r": "red"}

COIN = """
.yyy.
yggyy
ygyyy
yyyyy
.yyy.
"""
COIN_KEY = {"y": "yellow", "g": "gold"}

CUP = """
wwwww.
wbbbww
wbbbw.w
wwwwww
.wwww.
"""
CUP_KEY = {"w": "white", "b": "brown"}


def person(c, art, key, x, y, s=6, blink=False, flip=False, **colours):
    k = dict(key, **colours)
    c.sprite(art, x, y, k, s, flip)
    if blink:
        c.rect(x + 3 * s, y + 4 * s, s, s, k["s"])
        c.rect(x + 7 * s, y + 4 * s, s, s, k["s"])


def hero(c, x, y, s=6, blink=False, flip=False, **colours):
    person(c, HERO, HERO_KEY, x, y, s, blink, flip, **colours)


def girl(c, x, y, s=6, blink=False, flip=False, **colours):
    person(c, GIRL, GIRL_KEY, x, y, s, blink, flip, **colours)
