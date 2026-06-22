from assemblies.front_wheel_module import make_front_wheel_module
from config.dimensions import FRONT_AXLE_X_DEPLOYED_MM, STEERING_ANGLE_DEG


def make_front_motor_wheel_module():
    return make_front_wheel_module(FRONT_AXLE_X_DEPLOYED_MM, STEERING_ANGLE_DEG)


def build():
    return make_front_motor_wheel_module()

