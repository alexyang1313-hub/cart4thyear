from build123d import *  # noqa: F401,F403

from config import colors as c
from lib.geometry import colorize, named_compound
from parts.handle.cable_exit_grommet import make_cable_exit_grommet
from parts.handle.power_knob import make_power_knob
from parts.handle.trigger import make_trigger


def make_control_pod():
    pod = colorize(Box(54.0, 34.0, 24.0), c.GRAPHITE)
    trigger = Pos(12.0, -19.0, -8.0) * make_trigger()
    knob = Pos(-14.0, 20.0, 3.0) * make_power_knob()
    grommet = Pos(24.0, 0, -16.0) * make_cable_exit_grommet()
    return named_compound([pod, trigger, knob, grommet])

