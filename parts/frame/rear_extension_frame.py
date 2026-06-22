from build123d import *  # noqa: F401,F403

from config import colors as c
from config.dimensions import *  # noqa: F401,F403
from lib.geometry import colorize, named_compound
from parts.frame.crossmember import make_crossmember
from parts.frame.floor_tab_socket import make_floor_tab_socket
from parts.frame.telescoping_side_rail import make_end_stop, make_inner_slider_tube, make_pin_boss


def make_rear_extension_frame(deployed=True):
    travel = REAR_MODULE_TRAVEL_MM if deployed else 0.0
    x_center = FRONT_CORE_REAR_X_MM - travel + REAR_MODULE_SLIDER_LENGTH_MM / 2.0 - MIN_TELESCOPE_OVERLAP_MM
    rear_x = REAR_MODULE_DEPLOYED_REAR_X_MM + 78.0 if deployed else REAR_MODULE_COLLAPSED_REAR_X_MM + 78.0
    parts = []
    for y in (-INNER_RAIL_Y_MM, INNER_RAIL_Y_MM):
        parts.append(Pos(x_center, y, FRAME_Z_MM) * make_inner_slider_tube(REAR_MODULE_SLIDER_LENGTH_MM))
        for x in (LOWER_RAIL_DEPLOYED_PIN_X_MM if deployed else LOWER_RAIL_COLLAPSED_PIN_X_MM,):
            parts.append(Pos(x, y + (16.0 if y < 0 else -16.0), FRAME_Z_MM + 18.0) * make_pin_boss())
        parts.append(Pos(rear_x + 30.0, y, FRAME_Z_MM + 20.0) * make_end_stop())
    parts.append(Pos(rear_x, 0, FRAME_Z_MM) * make_crossmember(WIDTH_MM - FRAME_TUBE_OUTER_MM))
    for y in (-125.0, 125.0):
        parts.append(Pos(rear_x + 20.0, y, FLOOR_UNDERSIDE_Z_MM - 3.0) * make_floor_tab_socket())
    for y in (-170.0, 170.0):
        parts.append(Pos(rear_x, y, FRAME_Z_MM + 32.0) * colorize(Box(44.0, 8.0, 14.0), c.DARK_ALUMINUM))
    return named_compound(parts)
