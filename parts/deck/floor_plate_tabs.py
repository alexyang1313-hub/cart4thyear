from build123d import *  # noqa: F401,F403

from config import colors as c
from config.dimensions import FLOOR_PLATE_TAB_DEPTH_MM, FLOOR_PLATE_TAB_WIDTH_MM, TAB_CLEARANCE_PER_SIDE_MM
from lib.geometry import colorize


def make_floor_plate_tab():
    return colorize(
        Box(FLOOR_PLATE_TAB_WIDTH_MM - 2.0 * TAB_CLEARANCE_PER_SIDE_MM, FLOOR_PLATE_TAB_DEPTH_MM, 5.0),
        c.DARK_ALUMINUM,
    )


def make_floor_plate_slot_gauge():
    return colorize(
        Box(FLOOR_PLATE_TAB_WIDTH_MM + 2.0 * TAB_CLEARANCE_PER_SIDE_MM, FLOOR_PLATE_TAB_DEPTH_MM + 2.0, 6.0),
        c.SAFETY_ORANGE,
    )

