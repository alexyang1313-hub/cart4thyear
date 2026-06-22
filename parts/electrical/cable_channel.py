from build123d import *  # noqa: F401,F403

from config import colors as c
from lib.geometry import colorize


def make_cable_channel(length=300.0):
    channel = Box(length, 20.0, 12.0) - Pos(0, 0, 3.0) * Box(length + 2.0, 12.0, 12.0)
    return colorize(channel, c.GRAPHITE)

