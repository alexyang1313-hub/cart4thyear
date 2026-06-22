"""Build and export major wagon parts and assemblies.

STEP is the primary SolidWorks handoff format. STL is exported only as a
secondary preview/printing artifact. Parasolid export is attempted if the local
CAD backend exposes an x_t exporter; open-source build123d/OCP usually does not.
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from lib.geometry import safe_export_step, safe_export_stl, try_export_parasolid
from lib.paths import STL, STEP

from assemblies.cargo_basket_assembly import build as cargo_basket
from assemblies.exploded_view import build as exploded_view
from assemblies.floor_plate_detail import build as floor_plate_detail
from assemblies.frame_core_assembly import build as frame_core_assembly
from assemblies.front_motor_suspension_module import build as front_motor_suspension_module
from assemblies.front_motor_wheel_module import build as front_motor_wheel_module
from assemblies.front_wheel_module import build as front_wheel_module
from assemblies.rear_suspension_module import build as rear_suspension_module
from assemblies.rear_wheel_module import build as rear_wheel_module
from assemblies.steering_handle_assembly import build as handle_assembly
from assemblies.telescoping_rail_detail import build as telescoping_rail_detail
from assemblies.wagon_collapsed_full import build as wagon_collapsed_full
from assemblies.wagon_deployed_full import build as wagon_deployed_full
from assemblies.wagon_full_cargo_mode import build as wagon_full_cargo_mode
from assemblies.wagon_full_assembly_fitup import build as wagon_full_assembly_fitup
from assemblies.wagon_rear_plate_removed import build as wagon_rear_plate_removed
from assemblies.wagon_short_mobile_mode import build as wagon_short_mobile_mode
from assemblies.wagon_storage_mode import build as wagon_storage_mode
from parts.deck.front_floor_plate import make_front_floor_plate
from parts.deck.rear_removable_floor_plate import make_rear_removable_floor_plate
from parts.electrical.battery_enclosure import make_battery_enclosure
from parts.electrical.electronics_enclosure import make_electronics_enclosure
from parts.frame.central_frame import make_central_frame
from parts.frame.front_extension_frame import make_front_extension_frame
from parts.frame.rear_extension_frame import make_rear_extension_frame
from parts.frame.telescoping_rail_assembly import make_telescoping_rail_assembly
from parts.wheel_system.front_hub_motor_wheel import make_front_hub_motor_wheel


EXPORTS = {
    "central_frame": make_central_frame,
    "front_extension_frame": lambda: make_front_extension_frame(True),
    "rear_extension_frame": lambda: make_rear_extension_frame(True),
    "front_floor_plate": make_front_floor_plate,
    "rear_removable_floor_plate": make_rear_removable_floor_plate,
    "front_hub_motor_wheel": make_front_hub_motor_wheel,
    "front_motor_wheel_module": front_motor_wheel_module,
    "front_motor_suspension_module": front_motor_suspension_module,
    "rear_suspension_module": rear_suspension_module,
    "front_wheel_module": front_wheel_module,
    "rear_wheel_module": rear_wheel_module,
    "handle_assembly": handle_assembly,
    "battery_enclosure": make_battery_enclosure,
    "electronics_enclosure": make_electronics_enclosure,
    "cargo_basket_assembly": cargo_basket,
    "frame_core_assembly": frame_core_assembly,
    "wagon_deployed_full": wagon_deployed_full,
    "wagon_full_cargo_mode": wagon_full_cargo_mode,
    "wagon_full_assembly_fitup": wagon_full_assembly_fitup,
    "wagon_rear_plate_removed": wagon_rear_plate_removed,
    "wagon_collapsed_full": wagon_collapsed_full,
    "wagon_storage_mode": wagon_storage_mode,
    "wagon_short_mobile_mode": wagon_short_mobile_mode,
    "telescoping_rail_assembly": lambda: make_telescoping_rail_assembly(True),
    "telescoping_rail_detail": telescoping_rail_detail,
    "floor_plate_detail": floor_plate_detail,
    "exploded_view": exploded_view,
}


def main():
    os.makedirs(STEP, exist_ok=True)
    os.makedirs(STL, exist_ok=True)
    parasolid_count = 0
    for name, maker in EXPORTS.items():
        obj = maker()
        step_path = os.path.join(STEP, f"{name}.step")
        stl_path = os.path.join(STL, f"{name}.stl")
        xt_path = os.path.join(STEP, f"{name}.x_t")
        safe_export_step(obj, step_path)
        safe_export_stl(obj, stl_path)
        if try_export_parasolid(obj, xt_path):
            parasolid_count += 1
        print(f"exported {name}: STEP solid/multibody, STL preview")
    if parasolid_count == 0:
        print("Parasolid .x_t export not available in this build123d/OCP environment; STEP files are the SolidWorks primary handoff.")


if __name__ == "__main__":
    main()
