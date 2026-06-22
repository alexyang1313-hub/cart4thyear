from build123d import *  # noqa: F401,F403

from config import colors as c
from config.dimensions import AXLE_DIAMETER_MM, MOTOR_HUB_DIAMETER_MM, WHEEL_WIDTH_MM
from lib.geometry import colorize, cyl_y, named_compound
from parts.wheel_system.motor_cable_strain_relief import make_motor_cable_strain_relief
from parts.wheel_system.motor_torque_arm import make_motor_torque_arm
from parts.wheel_system.tire import make_tire
from parts.wheel_system.wheel_rim import make_wheel_rim


def make_front_hub_motor_wheel():
    """FRONT DRIVEN MOTOR WHEEL: hub motor with stub axle, torque arm, and cable loop."""
    return named_compound(
        [
            make_tire(),
            make_wheel_rim(),
            colorize(cyl_y(MOTOR_HUB_DIAMETER_MM / 2.0, WHEEL_WIDTH_MM + 24.0), c.GRAPHITE),
            colorize(cyl_y(AXLE_DIAMETER_MM / 2.0, WHEEL_WIDTH_MM + 62.0), c.STAINLESS),
            Pos(42.0, -WHEEL_WIDTH_MM / 2.0 - 26.0, 30.0) * make_motor_torque_arm(),
            Pos(24.0, -WHEEL_WIDTH_MM / 2.0 - 48.0, 45.0) * make_motor_cable_strain_relief(),
        ]
    )
