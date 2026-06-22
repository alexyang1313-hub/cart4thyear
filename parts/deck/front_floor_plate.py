from build123d import *  # noqa: F401,F403

from config import colors as c
from config.dimensions import *  # noqa: F401,F403
from lib.geometry import colorize, grid_positions, named_compound
from parts.deck.magnetic_mount_point import make_magnetic_mount_point
from parts.deck.tie_down_rail import make_tie_down_rail


def make_front_floor_plate():
    plate = colorize(Box(FRONT_FLOOR_LENGTH_MM, FLOOR_WIDTH_MM, FLOOR_PLATE_THICKNESS_MM), c.ALUMINUM)
    parts = [plate]
    for x, y in grid_positions(2, 3, FRONT_FLOOR_LENGTH_MM, FLOOR_WIDTH_MM, 65.0, 62.0):
        parts.append(Pos(x, y, FLOOR_PLATE_THICKNESS_MM / 2.0 + MAGNETIC_MOUNT_HEIGHT_MM / 2.0) * make_magnetic_mount_point())
    for y in (-FLOOR_WIDTH_MM / 2.0 + 18.0, FLOOR_WIDTH_MM / 2.0 - 18.0):
        parts.append(Pos(0, y, FLOOR_PLATE_THICKNESS_MM / 2.0 + 4.0) * make_tie_down_rail(FRONT_FLOOR_LENGTH_MM - 70.0))
    # Service cutout / hand hold for battery/electronics access.
    parts.append(colorize(Pos(-35.0, 0, FLOOR_PLATE_THICKNESS_MM / 2.0 + 0.5) * Box(80.0, 18.0, 1.0), c.GRAPHITE))
    return named_compound(parts)

