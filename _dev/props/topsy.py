"""Shared by the four tables of the Topsy-Turvy Cup (longgrass, fridge, duck, cheese): surfaces and small helpers."""
from garden import *
from gingerbread import col, facet, bx
from toybox import cap, chain, extr
from fouer import lit
from watchmaker import loft, slab, at
from watertable import two, cyl
from kinnekswiss import block
from dino import ell, h3
from math import sin, cos
# white surfaces, coloured with col(): gloss, plastic, matt, metal, brushed metal, glazed, wood along X / upright / weathered, fur, clay, leather, cork, cloth; i..: times the colour given in the game
MAT.update(tg=((1, 1, 1), .20, 0, .9, 0), tp=((1, 1, 1), .38, 0, .35, 0), tm=((1, 1, 1), .82, 0, 0, 0), tk=((1, 1, 1), .16, 1, 0, 0), tkb=((1, 1, 1), .36, .92, 0, 0), tc=((1, 1, 1), .14, 0, 1, 0), tw=((1, 1, 1), .55, 0, .15, 35), twu=((1, 1, 1), .55, 0, .15, 36), two=((1, 1, 1), .82, 0, 0, 28),
           tf=((1, 1, 1), .92, 0, 0, 33), tcl=((1, 1, 1), .90, 0, 0, 27), tl=((1, 1, 1), .52, 0, .15, 40), tco=((1, 1, 1), .85, 0, 0, 39), tso=((1, 1, 1), .93, 0, 0, 43), tgl=((1, 1, 1), .5, 0, 0, 20), ig=((1, 1, 1), .22, 0, .85, 1), im=((1, 1, 1), .75, 0, 0, 1), ip=((1, 1, 1), .40, 0, .3, 1))
H = lambda v: h3(v) ** 1.0
WHITE, BLACK, RED, YEL, GRN, BLU, STEEL, OAK = (.96, .96, .94), (.05, .05, .055), (.80, .10, .08), (.96, .76, .12), (.16, .52, .22), (.13, .34, .74), (.86, .88, .90), (.80, .58, .34)


def two_tone(p, fn, a, b): return paint(p, a, [(fn, b)])      # crisp edge along fn = 0
def rod(P, r, mat, c, n=8, **o): return col(tube(P, r, mat, n, **o), c)
def turned(prof, mat, c, n=24, axis='y', c0=(0, 0, 0), angle=38): return col(lathe(prof, mat, n, axis, c0, angle), c)
def flatword(t, size, d, mat, c, width=None, side=.6): return block(t, size, d, mat, c, width, side)      # in the XY plane, back at z = 0
def lying(p): return p.moved(rot('x', -PI / 2))      # from the XY plane onto the table, top edge towards -z
