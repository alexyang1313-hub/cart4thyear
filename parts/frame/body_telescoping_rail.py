from build123d import *  # noqa: F401,F403

from config import colors as c
from config.dimensions import *  # noqa: F401,F403
from lib.geometry import colorize, cyl_y, named_compound, tube_x
from parts.frame.anti_rattle_clamp import make_anti_rattle_clamp


def make_wear_pad(length=70.0):
    return colorize(Box(length, 3.0, 8.0), c.GRAPHITE)


def make_body_rail_pair(deployed=True, top=False):
    outer = TOP_RAIL_OUTER_TUBE_MM if top else SIDE_RAIL_OUTER_TUBE_MM
    inner = TOP_RAIL_INNER_TUBE_MM if top else SIDE_RAIL_INNER_TUBE_MM
    y_abs = TOP_RAIL_Y_MM if top else SIDE_RAIL_Y_MM
    z = TOP_RAIL_Z_MM if top else SIDE_RAIL_Z_MM
    sleeve_len = FRONT_CORE_LENGTH_MM * 0.55
    slider_len = REAR_MODULE_TRAVEL_MM + MIN_TELESCOPE_OVERLAP_MM + 70.0
    sleeve_center_x = FRONT_CORE_FRONT_X_MM - sleeve_len / 2.0 - 55.0
    slider_center_x = sleeve_center_x - (REAR_MODULE_TRAVEL_MM if deployed else 0.0)
    pin_x = TOP_RAIL_DEPLOYED_PIN_X_MM if top and deployed else TOP_RAIL_COLLAPSED_PIN_X_MM if top else SIDE_RAIL_DEPLOYED_PIN_X_MM if deployed else SIDE_RAIL_COLLAPSED_PIN_X_MM
    parts = []
    for side in (-1, 1):
        y = side * y_abs
        parts.append(Pos(sleeve_center_x, y, z) * colorize(tube_x(sleeve_len, outer, 2.0), c.ALUMINUM))
        parts.append(Pos(slider_center_x, y, z) * colorize(tube_x(slider_len, inner, 1.6), c.DARK_ALUMINUM))
        parts.append(Pos(pin_x, y + side * 9.0, z) * colorize(cyl_y(PIN_CLEARANCE_HOLE_MM / 2.0, 4.0), c.SAFETY_ORANGE))
        parts.append(Pos(pin_x, y, z) * colorize(cyl_y(PIN_DIAMETER_MM / 2.0, 44.0), c.STAINLESS))
        parts.append(Pos(sleeve_center_x - sleeve_len / 2.0 + 65.0, y - side * (outer / 2.0 + 2.0), z) * make_wear_pad())
        parts.append(Pos(sleeve_center_x - sleeve_len / 2.0 + 100.0, y, z + outer) * make_anti_rattle_clamp())
        parts.append(Pos(slider_center_x - slider_len / 2.0 + 18.0, y, z) * colorize(Box(8.0, outer + 6.0, outer + 6.0), c.SAFETY_ORANGE))
    return named_compound(parts)

