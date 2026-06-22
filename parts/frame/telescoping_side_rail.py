from build123d import *  # noqa: F401,F403

from config import colors as c
from config.dimensions import *  # noqa: F401,F403
from lib.geometry import colorize, cyl_y, tube_x


def make_outer_sleeve_tube(length=CENTRAL_FRAME_LENGTH_MM):
    """Outer rectangular aluminum receiver tube, open at both ends."""
    return colorize(tube_x(length, FRAME_TUBE_OUTER_MM, FRAME_TUBE_WALL_MM), c.ALUMINUM)


def make_inner_slider_tube(length=INNER_SLIDER_LENGTH_MM):
    """Smaller tube that slides inside the central receiver sleeve."""
    return colorize(tube_x(length, INNER_SLIDER_TUBE_OUTER_MM, INNER_SLIDER_WALL_MM), c.DARK_ALUMINUM)


def make_pin_boss():
    boss = cyl_y(PIN_CLEARANCE_HOLE_MM * 1.35, 8.0) - cyl_y(PIN_CLEARANCE_HOLE_MM / 2.0, 10.0)
    return colorize(boss, c.STAINLESS)


def make_anti_rattle_clamp_pad():
    pad = Box(26.0, 8.0, 18.0) - cyl_y(ANTI_RATTLE_THUMBSCREW_DIAMETER_MM / 2.0, 10.0)
    return colorize(pad, c.GRAPHITE)


def make_end_stop():
    return colorize(Box(34.0, 8.0, 20.0), c.SAFETY_ORANGE)


def make_telescoping_side_rail(outer=True):
    return make_outer_sleeve_tube() if outer else make_inner_slider_tube()

