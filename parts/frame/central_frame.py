from build123d import *  # noqa: F401,F403

from config.dimensions import *  # noqa: F401,F403
from parts.frame.anti_rattle_clamp import make_anti_rattle_clamp
from parts.frame.crossmember import make_crossmember
from parts.frame.floor_tab_socket import make_floor_tab_socket
from parts.frame.telescoping_side_rail import make_outer_sleeve_tube, make_pin_boss
from parts.frame.tube_end_cap import make_tube_end_cap
from lib.geometry import cyl_z, named_compound


def make_central_frame():
    parts = []
    for y in (-FRAME_RAIL_Y_MM, FRAME_RAIL_Y_MM):
        parts.append(Pos(FRONT_CORE_CENTER_X_MM, y, FRAME_Z_MM) * make_outer_sleeve_tube(FRONT_CORE_LENGTH_MM))
        for x in (FRONT_CORE_REAR_X_MM, FRONT_CORE_FRONT_X_MM):
            parts.append(Pos(x, y, FRAME_Z_MM) * make_tube_end_cap())
        for x in (LOWER_RAIL_DEPLOYED_PIN_X_MM, LOWER_RAIL_COLLAPSED_PIN_X_MM):
            parts.append(Pos(x, y + (18.0 if y < 0 else -18.0), FRAME_Z_MM + 20.0) * make_pin_boss())
        for x in (LOWER_RAIL_DEPLOYED_PIN_X_MM + 45.0, LOWER_RAIL_COLLAPSED_PIN_X_MM - 45.0):
            parts.append(Pos(x, y, FRAME_Z_MM + 28.0) * make_anti_rattle_clamp())
    for x in (FRONT_CORE_REAR_X_MM, FRONT_CORE_FRONT_X_MM, FRONT_CORE_CENTER_X_MM - 95.0, FRONT_CORE_CENTER_X_MM + 95.0):
        parts.append(Pos(x, 0, FRAME_Z_MM) * make_crossmember(WIDTH_MM - FRAME_TUBE_OUTER_MM))
    for x in (FRONT_CORE_CENTER_X_MM - 120.0, FRONT_CORE_CENTER_X_MM + 120.0):
        for y in (-110.0, 110.0):
            parts.append(Pos(x, y, FLOOR_UNDERSIDE_Z_MM - 3.0) * make_floor_tab_socket())
    # Drain/weep holes are represented as small dark low-point holes/caps.
    for x in (FRONT_CORE_CENTER_X_MM - 120.0, FRONT_CORE_CENTER_X_MM + 120.0):
        for y in (-FRAME_RAIL_Y_MM, FRAME_RAIL_Y_MM):
            parts.append(Pos(x, y, FRAME_Z_MM - FRAME_TUBE_OUTER_MM / 2.0 - 1.0) * cyl_z(3.0, 2.0))
    # Battery mounting pads underneath the central frame.
    for x in (FRONT_CORE_CENTER_X_MM - 95.0, FRONT_CORE_CENTER_X_MM + 95.0):
        for y in (-58.0, 58.0):
            parts.append(Pos(x, y, FRAME_Z_MM - 30.0) * Box(28.0, 18.0, 5.0))
    return named_compound(parts)
