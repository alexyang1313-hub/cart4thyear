from build123d import Box

from config import colors as c
from config.dimensions import FABRIC_PANEL_THICKNESS_MM
from lib.geometry import colorize


def make_fabric_side_panel(length=500.0, height=230.0):
    return colorize(Box(length, FABRIC_PANEL_THICKNESS_MM, height), c.FABRIC_BLUE_GRAY)
