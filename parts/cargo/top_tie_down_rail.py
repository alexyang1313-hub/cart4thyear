from config import colors as c
from config.dimensions import TOP_RAIL_TUBE_MM
from lib.geometry import colorize, tube_x, tube_y


def make_top_tie_down_rail(length=500.0, axis="x"):
    rail = tube_x(length, TOP_RAIL_TUBE_MM, 2.0) if axis == "x" else tube_y(length, TOP_RAIL_TUBE_MM, 2.0)
    return colorize(rail, c.DARK_ALUMINUM)

