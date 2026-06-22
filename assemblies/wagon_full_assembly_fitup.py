import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from build123d import *  # noqa: F401,F403

from config import colors as c
from config.dimensions import *  # noqa: F401,F403
from lib.geometry import colorize, named_compound
from assemblies.wagon_full_cargo_mode import make_wagon_full_cargo_mode


def make_floor_removal_envelope():
    return colorize(
        Pos(REAR_FLOOR_CENTER_X_DEPLOYED_MM, 0, FLOOR_Z_MM + 80.0)
        * (
            Box(REAR_FLOOR_LENGTH_MM + 10.0, FLOOR_WIDTH_MM + 10.0, 150.0)
            - Box(REAR_FLOOR_LENGTH_MM + 6.0, FLOOR_WIDTH_MM + 6.0, 146.0)
        ),
        (0.2, 0.7, 1.0, 0.18),
    )


def make_handle_sweep_envelope():
    return colorize(
        Pos(HANDLE_HINGE_X + 180.0, 0, HANDLE_HINGE_Z + 25.0)
        * (
            Box(420.0, HANDLE_GRIP_WIDTH_MM + 80.0, 190.0)
            - Box(416.0, HANDLE_GRIP_WIDTH_MM + 76.0, 186.0)
        ),
        (1.0, 0.65, 0.1, 0.16),
    )


def make_wagon_full_assembly_fitup():
    """Full cargo assembly plus transparent clearance envelopes only."""
    return named_compound(
        [
            make_wagon_full_cargo_mode(),
            make_floor_removal_envelope(),
            make_handle_sweep_envelope(),
        ]
    )


def build():
    return make_wagon_full_assembly_fitup()

