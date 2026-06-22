from build123d import *  # noqa: F401,F403

from config import colors as c
from config.dimensions import AXLE_DIAMETER_MM, MOTOR_TORQUE_ARM_LENGTH_MM
from lib.geometry import colorize, cyl_y


def make_motor_torque_arm():
    arm = Box(MOTOR_TORQUE_ARM_LENGTH_MM, 6.0, 18.0) - Pos(-MOTOR_TORQUE_ARM_LENGTH_MM / 2.0 + 14.0, 0, 0) * cyl_y(
        AXLE_DIAMETER_MM / 2.0 + 1.0, 8.0
    )
    tab = Pos(MOTOR_TORQUE_ARM_LENGTH_MM / 2.0 - 10.0, 0, 0) * Box(20.0, 8.0, 28.0)
    return colorize(Compound(children=[arm, tab]), c.SAFETY_ORANGE)

