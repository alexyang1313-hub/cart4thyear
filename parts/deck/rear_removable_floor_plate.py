import math

from build123d import *  # noqa: F401,F403

from config import colors as c
from config.dimensions import *  # noqa: F401,F403
from lib.geometry import colorize, diagonal_bar, grid_positions, named_compound
from parts.deck.floor_latch import make_floor_latch
from parts.deck.floor_plate_tabs import make_floor_plate_tab
from parts.deck.magnetic_mount_point import make_magnetic_mount_point


def make_rear_removable_floor_plate():
    parts = [colorize(Box(REAR_FLOOR_LENGTH_MM, FLOOR_WIDTH_MM, FLOOR_PLATE_THICKNESS_MM), c.ALUMINUM)]
    for x in FLOOR_TAB_X_OFFSETS_MM:
        for y in (-FLOOR_WIDTH_MM / 2.0 - FLOOR_PLATE_TAB_DEPTH_MM / 2.0, FLOOR_WIDTH_MM / 2.0 + FLOOR_PLATE_TAB_DEPTH_MM / 2.0):
            parts.append(Pos(x, y, -FLOOR_PLATE_THICKNESS_MM / 2.0 - 2.5) * make_floor_plate_tab())
    for x in FLOOR_LATCH_X_OFFSETS_MM:
        for y in (-FLOOR_LATCH_Y_MM, FLOOR_LATCH_Y_MM):
            parts.append(Pos(x, y, FLOOR_PLATE_THICKNESS_MM / 2.0 + 6.0) * make_floor_latch())
    diag = math.hypot(REAR_FLOOR_LENGTH_MM - 70.0, FLOOR_WIDTH_MM - 70.0)
    angle = math.degrees(math.atan2(FLOOR_WIDTH_MM - 70.0, REAR_FLOOR_LENGTH_MM - 70.0))
    z = -FLOOR_PLATE_THICKNESS_MM / 2.0 - X_BRACE_BAR_THICKNESS_MM / 2.0
    parts.append(colorize(diagonal_bar(diag, X_BRACE_BAR_WIDTH_MM, X_BRACE_BAR_THICKNESS_MM, angle, z), c.DARK_ALUMINUM))
    parts.append(colorize(diagonal_bar(diag, X_BRACE_BAR_WIDTH_MM, X_BRACE_BAR_THICKNESS_MM, -angle, z), c.DARK_ALUMINUM))
    for x, y in grid_positions(2, 3, REAR_FLOOR_LENGTH_MM, FLOOR_WIDTH_MM, 60.0, 62.0):
        parts.append(Pos(x, y, FLOOR_PLATE_THICKNESS_MM / 2.0 + MAGNETIC_MOUNT_HEIGHT_MM / 2.0) * make_magnetic_mount_point())
    # Lift handholds are shown as dark access slots.
    for x in (-REAR_FLOOR_LENGTH_MM / 4.0, REAR_FLOOR_LENGTH_MM / 4.0):
        parts.append(colorize(Pos(x, 0, FLOOR_PLATE_THICKNESS_MM / 2.0 + 0.5) * Box(62.0, 16.0, 1.0), c.GRAPHITE))
    return named_compound(parts)

