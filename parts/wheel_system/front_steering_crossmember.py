from config.dimensions import WIDTH_MM
from parts.frame.crossmember import make_crossmember


def make_front_steering_crossmember():
    return make_crossmember(WIDTH_MM - 80.0)

