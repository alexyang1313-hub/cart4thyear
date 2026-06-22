from build123d import *  # noqa: F401,F403

from config import colors as c
from config.dimensions import *  # noqa: F401,F403
from lib.geometry import colorize, cyl_y, cyl_z, named_compound
from parts.frame.locking_pin import make_locking_pin
from parts.frame.nylon_wear_pad import make_nylon_wear_pad
from parts.frame.pin_hole_collar import make_pin_hole_collar
from parts.frame.rail_end_stop import make_rail_end_stop
from parts.frame.telescoping_inner_tube import make_telescoping_inner_tube
from parts.frame.telescoping_outer_tube import make_telescoping_outer_tube
from parts.frame.thumb_screw_slack_clamp import make_thumb_screw_slack_clamp
from parts.frame.tube_end_cap import make_tube_end_cap


def make_telescoping_rail_assembly(deployed=True, length_outer=360.0, length_inner=260.0):
    lock_x = DEPLOYED_LOCK_X if deployed else COLLAPSED_LOCK_X
    inner_shift = -REAR_MODULE_TRAVEL_MM if deployed else 0.0
    parts = [
        make_telescoping_outer_tube(length_outer),
        Pos(inner_shift, 0, 0) * make_telescoping_inner_tube(length_inner),
        Pos(-length_outer / 2.0, 0, 0) * make_tube_end_cap(),
        Pos(inner_shift - length_inner / 2.0 + 12.0, 0, 0) * make_rail_end_stop(),
        Pos(-90.0, -21.0, -10.0) * make_nylon_wear_pad(120.0),
        Pos(70.0, 0, 30.0) * make_thumb_screw_slack_clamp(),
        Pos(lock_x - DEPLOYED_LOCK_X, -20.5, 0) * make_pin_hole_collar(),
        Pos(lock_x - DEPLOYED_LOCK_X, 20.5, 0) * Rot(0, 0, 180) * make_pin_hole_collar(),
        Pos(lock_x - DEPLOYED_LOCK_X, 0, 0) * make_locking_pin(74.0),
        Pos(lock_x - DEPLOYED_LOCK_X, 0, -FRAME_TUBE_OUTER_MM / 2.0 - 1.0) * colorize(cyl_z(3.0, 2.0), c.GRAPHITE),
        Pos(lock_x - DEPLOYED_LOCK_X, 0, 0) * colorize(cyl_y(PIN_CLEARANCE_HOLE_MM / 2.0, FRAME_TUBE_OUTER_MM + 6.0), c.SAFETY_ORANGE),
    ]
    return named_compound(parts)

