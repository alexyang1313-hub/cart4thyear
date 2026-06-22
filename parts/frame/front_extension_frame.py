from build123d import *  # noqa: F401,F403

from config import colors as c
from config.dimensions import *  # noqa: F401,F403
from lib.geometry import colorize, cyl_z, named_compound
from parts.frame.crossmember import make_crossmember
from parts.frame.hinge_block import make_hinge_block
from parts.frame.telescoping_side_rail import make_end_stop, make_inner_slider_tube, make_pin_boss


def make_front_extension_frame(deployed=True):
    offset = EXTENSION_TRAVEL_PER_END_MM if deployed else 0.0
    x_center = CENTRAL_FRAME_LENGTH_MM / 2.0 + offset - INNER_SLIDER_LENGTH_MM / 2.0 + MIN_TELESCOPE_OVERLAP_MM
    front_x = EXPANDED_LENGTH_MM / 2.0 - 78.0 if deployed else COLLAPSED_LENGTH_MM / 2.0 - 78.0
    parts = []
    for y in (-INNER_RAIL_Y_MM, INNER_RAIL_Y_MM):
        parts.append(Pos(x_center, y, FRAME_Z_MM) * make_inner_slider_tube())
        for x in (x_center - 70.0, x_center + 70.0):
            parts.append(Pos(x, y + (16.0 if y < 0 else -16.0), FRAME_Z_MM + 18.0) * make_pin_boss())
        parts.append(Pos(front_x - 30.0, y, FRAME_Z_MM + 20.0) * make_end_stop())
        parts.append(Pos(front_x - 18.0, y, FRAME_Z_MM + 3.0) * colorize(cyl_z(7.0, 5.0), c.GRAPHITE))
    parts.append(Pos(front_x, 0, FRAME_Z_MM) * make_crossmember(WIDTH_MM - FRAME_TUBE_OUTER_MM))
    parts.append(Pos(front_x + 22.0, 0, FRAME_Z_MM + 26.0) * make_hinge_block())
    # Protected grommet/cable routing holes for powered front wheels.
    for y in (-145.0, 145.0):
        parts.append(Pos(front_x - 10.0, y, FRAME_Z_MM + 18.0) * colorize(cyl_z(9.0, 5.0), c.GRAPHITE))
    return named_compound(parts)
