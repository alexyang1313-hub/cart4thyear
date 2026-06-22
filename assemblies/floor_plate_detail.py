import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from build123d import *  # noqa: F401,F403

from config.dimensions import FLOOR_WIDTH_MM
from lib.geometry import named_compound
from parts.deck.floor_storage_clip import make_floor_storage_clip
from parts.deck.front_floor_plate import make_front_floor_plate
from parts.deck.rear_removable_floor_plate import make_rear_removable_floor_plate


def make_floor_plate_detail():
    return named_compound(
        [
            Pos(0, -FLOOR_WIDTH_MM * 0.65, 0) * make_front_floor_plate(),
            Pos(0, FLOOR_WIDTH_MM * 0.65, 0) * make_rear_removable_floor_plate(),
            Pos(-130.0, -FLOOR_WIDTH_MM * 0.2, 35.0) * make_floor_storage_clip(),
            Pos(130.0, -FLOOR_WIDTH_MM * 0.2, 35.0) * make_floor_storage_clip(),
        ]
    )


def build():
    return make_floor_plate_detail()

