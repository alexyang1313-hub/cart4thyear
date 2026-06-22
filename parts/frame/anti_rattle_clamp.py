from build123d import *  # noqa: F401,F403

from config import colors as c
from config.dimensions import ANTI_RATTLE_THUMBSCREW_DIAMETER_MM
from lib.geometry import colorize, cyl_y


def make_anti_rattle_clamp():
    boss = Box(34.0, 12.0, 24.0)
    screw = Pos(0, -20.0, 0) * cyl_y(ANTI_RATTLE_THUMBSCREW_DIAMETER_MM / 2.0, 38.0)
    knob = Pos(0, -42.0, 0) * cyl_y(11.0, 8.0)
    pad = Pos(0, 7.0, 0) * Box(22.0, 4.0, 15.0)
    return colorize(Compound(children=[boss, screw, knob, pad]), c.GRAPHITE)

