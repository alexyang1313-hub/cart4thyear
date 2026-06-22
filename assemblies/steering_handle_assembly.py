import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from build123d import *  # noqa: F401,F403

from config.dimensions import *  # noqa: F401,F403
from lib.geometry import named_compound
from parts.electrical.cable_channel import make_cable_channel
from parts.electrical.control_cable_loop import make_control_cable_loop
from parts.handle.control_pod import make_control_pod
from parts.handle.handle_grip import make_handle_grip
from parts.handle.handle_hinge_block import make_handle_hinge_block
from parts.handle.handle_inner_telescope import make_handle_inner_telescope
from parts.handle.handle_main_tube import make_handle_main_tube
from parts.handle.handle_yoke import make_handle_yoke


def make_steering_handle_assembly(x=FRONT_AXLE_X_DEPLOYED_MM + 30.0, deployed=True):
    angle = -22.0 if deployed else -85.0
    lower_len = HANDLE_COLLAPSED_LENGTH_MM
    upper_len = HANDLE_DEPLOYED_LENGTH_MM * 0.45 if deployed else HANDLE_COLLAPSED_LENGTH_MM * 0.28
    base = Pos(x, 0, FRAME_Z_MM + 48.0)
    parts = [base * make_handle_hinge_block(), base * Pos(-30.0, 0, -38.0) * make_handle_yoke()]
    handle_tf = base * Rot(0, angle, 0)
    parts.append(handle_tf * Pos(lower_len / 2.0, 0, 0) * make_handle_main_tube(lower_len))
    parts.append(handle_tf * Pos(lower_len + upper_len / 2.0 - 60.0, 0, 0) * make_handle_inner_telescope(upper_len))
    grip_x = lower_len + upper_len - 60.0
    parts.append(handle_tf * Pos(grip_x, 0, 0) * make_handle_grip())
    parts.append(handle_tf * Pos(grip_x - 35.0, 0, -30.0) * make_control_pod())
    parts.append(handle_tf * Pos(lower_len * 0.45, 0, -20.0) * make_cable_channel(lower_len * 0.75))
    pin_x = HANDLE_TELESCOPE_DEPLOYED_PIN_X_MM if deployed else HANDLE_TELESCOPE_COLLAPSED_PIN_X_MM
    parts.append(handle_tf * Pos(pin_x, 0, 0) * Cylinder(5.0, HANDLE_TUBE_OUTER_MM + 10.0))
    parts.append(base * Pos(-12.0, -48.0, -8.0) * make_control_cable_loop())
    return named_compound(parts)


def build():
    return make_steering_handle_assembly()
