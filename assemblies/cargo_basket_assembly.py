import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from build123d import *  # noqa: F401,F403

from config.dimensions import *  # noqa: F401,F403
from lib.geometry import named_compound
from parts.cargo.collapsible_corner_post import make_collapsible_corner_post
from parts.cargo.fabric_side_panel import make_fabric_side_panel
from parts.cargo.top_tie_down_rail import make_top_tie_down_rail


def make_cargo_basket_assembly(deployed=True, include_accessories=False, mode="full"):
    post_h = CORNER_POST_HEIGHT_DEPLOYED_MM if deployed else CORNER_POST_HEIGHT_COLLAPSED_MM
    length = FLOOR_LENGTH_XL_MM if deployed else FLOOR_LENGTH_MEDIUM_MM
    z0 = FLOOR_Z_MM + FLOOR_PLATE_THICKNESS_MM / 2.0
    parts = []
    for x in (-length / 2.0 + 35.0, length / 2.0 - 35.0):
        for y in (-FLOOR_WIDTH_MM / 2.0 + 20.0, FLOOR_WIDTH_MM / 2.0 - 20.0):
            parts.append(Pos(x, y, z0 + post_h / 2.0) * make_collapsible_corner_post(deployed))
    z_top = z0 + post_h
    parts.extend(
        [
            Pos(0, -FLOOR_WIDTH_MM / 2.0 + 20.0, z_top) * make_top_tie_down_rail(length - 70.0, "x"),
            Pos(0, FLOOR_WIDTH_MM / 2.0 - 20.0, z_top) * make_top_tie_down_rail(length - 70.0, "x"),
            Pos(-length / 2.0 + 35.0, 0, z_top) * make_top_tie_down_rail(FLOOR_WIDTH_MM - 40.0, "y"),
            Pos(length / 2.0 - 35.0, 0, z_top) * make_top_tie_down_rail(FLOOR_WIDTH_MM - 40.0, "y"),
        ]
    )
    if deployed:
        front_panel_len = FRONT_FLOOR_LENGTH_MM - 70.0
        rear_panel_len = REAR_FLOOR_LENGTH_MM - 70.0
        include_rear_panels = mode == "full"
        parts.extend(
            [
                Pos(FRONT_FLOOR_CENTER_X_MM, -FLOOR_WIDTH_MM / 2.0 + 10.0, z0 + 125.0) * make_fabric_side_panel(front_panel_len, 230.0),
                Pos(FRONT_FLOOR_CENTER_X_MM, FLOOR_WIDTH_MM / 2.0 - 10.0, z0 + 125.0) * make_fabric_side_panel(front_panel_len, 230.0),
                Pos(-length / 2.0 + 10.0, 0, z0 + 125.0) * Rot(0, 0, 90) * make_fabric_side_panel(FLOOR_WIDTH_MM - 80.0, 230.0),
                Pos(length / 2.0 - 10.0, 0, z0 + 125.0) * Rot(0, 0, 90) * make_fabric_side_panel(FLOOR_WIDTH_MM - 80.0, 230.0),
            ]
        )
        if include_rear_panels:
            parts.append(Pos(REAR_FLOOR_CENTER_X_DEPLOYED_MM, -FLOOR_WIDTH_MM / 2.0 + 10.0, z0 + 125.0) * make_fabric_side_panel(rear_panel_len, 215.0))
            parts.append(Pos(REAR_FLOOR_CENTER_X_DEPLOYED_MM, FLOOR_WIDTH_MM / 2.0 - 10.0, z0 + 125.0) * make_fabric_side_panel(rear_panel_len, 215.0))
    return named_compound(parts)


def build():
    return make_cargo_basket_assembly(True, False)
