from build123d import *  # noqa: F401,F403

from config import colors as c
from lib.geometry import colorize, named_compound


def make_floor_storage_clip():
    return named_compound(
        [
            colorize(Box(44.0, 12.0, 18.0), c.GRAPHITE),
            colorize(Pos(0, 10.0, 4.0) * Box(34.0, 8.0, 8.0), c.SAFETY_ORANGE),
        ]
    )

