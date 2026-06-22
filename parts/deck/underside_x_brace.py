import math

from build123d import *  # noqa: F401,F403

from config import colors as c
from config.dimensions import *  # noqa: F401,F403
from lib.geometry import colorize, diagonal_bar, named_compound


def make_underside_x_brace(length=FLOOR_LENGTH_XL_MM, width=FLOOR_WIDTH_MM):
    diag = math.hypot(length - 80.0, width - 70.0)
    angle = math.degrees(math.atan2(width - 70.0, length - 80.0))
    z = -FLOOR_PLATE_THICKNESS_MM / 2.0 - X_BRACE_BAR_THICKNESS_MM / 2.0
    bars = [
        diagonal_bar(diag, X_BRACE_BAR_WIDTH_MM, X_BRACE_BAR_THICKNESS_MM, angle, z),
        diagonal_bar(diag, X_BRACE_BAR_WIDTH_MM, X_BRACE_BAR_THICKNESS_MM, -angle, z),
        Pos(0, 0, z + X_BRACE_BAR_THICKNESS_MM / 2.0 + 1.0) * Box(55.0, 55.0, 2.0),
    ]
    return colorize(named_compound(bars), c.DARK_ALUMINUM)

