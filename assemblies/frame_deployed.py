import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from build123d import *  # noqa: F401,F403

from config.dimensions import *  # noqa: F401,F403
from lib.geometry import named_compound
from parts.frame.central_frame import make_central_frame
from parts.frame.front_extension_frame import make_front_extension_frame
from parts.frame.locking_pin import make_locking_pin
from parts.frame.rear_extension_frame import make_rear_extension_frame
from parts.frame.body_telescoping_rail import make_body_rail_pair


def make_frame_deployed(include_floor_ghost=False):
    parts = [make_central_frame(), make_front_extension_frame(True), make_rear_extension_frame(True), make_body_rail_pair(True, False), make_body_rail_pair(True, True)]
    for x in (LOWER_RAIL_DEPLOYED_PIN_X_MM,):
        for y in (-FRAME_RAIL_Y_MM, FRAME_RAIL_Y_MM):
            parts.append(Pos(x, y, FRAME_Z_MM + 18.0) * make_locking_pin())
    if include_floor_ghost:
        from parts.deck.front_floor_plate import make_front_floor_plate
        from parts.deck.rear_removable_floor_plate import make_rear_removable_floor_plate

        front = make_front_floor_plate()
        rear = make_rear_removable_floor_plate()
        front.color = Color(0.8, 0.85, 0.9, 0.25)
        rear.color = Color(0.8, 0.85, 0.9, 0.25)
        parts.append(Pos(FRONT_FLOOR_CENTER_X_MM, 0, FLOOR_Z_MM) * front)
        parts.append(Pos(REAR_FLOOR_CENTER_X_DEPLOYED_MM, 0, FLOOR_Z_MM) * rear)
    return named_compound(parts)


def build():
    return make_frame_deployed()


if __name__ == "__main__":
    from build123d import export_step

    out = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "exports", "step", "frame_deployed.step"))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    export_step(build(), out)
    print(out)
