from config import colors as c
from config.dimensions import WHEEL_WIDTH_MM
from lib.geometry import colorize, cyl_y


def make_wheel_rim(diameter=170.0, width=None):
    rim_width = width or WHEEL_WIDTH_MM + 6.0
    rim = cyl_y(diameter / 2.0, rim_width) - cyl_y(diameter / 4.0, rim_width + 4.0)
    return colorize(rim, c.DARK_ALUMINUM)
