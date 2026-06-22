import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from config.dimensions import *  # noqa: F401,F403

LB_PER_KG = 2.20462


def tube_mass(length_mm, outer_mm, wall_mm, count):
    area_mm2 = outer_mm * outer_mm - (outer_mm - 2 * wall_mm) ** 2
    return area_mm2 * length_mm * count * 2.70e-6


def main():
    frame_kg = (
        tube_mass(CENTRAL_FRAME_LENGTH_MM, FRAME_TUBE_OUTER_MM, FRAME_TUBE_WALL_MM, 2)
        + tube_mass(WIDTH_MM, CROSSMEMBER_TUBE_OUTER_MM, FRAME_TUBE_WALL_MM, 6)
        + tube_mass(INNER_SLIDER_LENGTH_MM, INNER_SLIDER_TUBE_OUTER_MM, INNER_SLIDER_WALL_MM, 4)
        + 2.2
    )
    floor_kg = FLOOR_LENGTH_XL_MM * FLOOR_WIDTH_MM * FLOOR_PLATE_THICKNESS_MM * 2.70e-6 + 1.4
    wheel_kg = 4 * 2.2 + 2 * 1.4
    electrical_kg = 5.8
    cargo_kg = 3.0
    total = frame_kg + floor_kg + wheel_kg + electrical_kg + cargo_kg
    print("Mass estimate (placeholder)")
    print(f"Frame: {frame_kg:.1f} kg / {frame_kg * LB_PER_KG:.1f} lb")
    print(f"Floor plate: {floor_kg:.1f} kg / {floor_kg * LB_PER_KG:.1f} lb")
    print(f"Wheel system: {wheel_kg:.1f} kg / {wheel_kg * LB_PER_KG:.1f} lb")
    print(f"Battery/electrical: {electrical_kg:.1f} kg / {electrical_kg * LB_PER_KG:.1f} lb")
    print(f"Cargo/basket: {cargo_kg:.1f} kg / {cargo_kg * LB_PER_KG:.1f} lb")
    print(f"Total: {total:.1f} kg / {total * LB_PER_KG:.1f} lb")
    print(f"Main frame <50 lb: {'PASS' if frame_kg * LB_PER_KG < 50 else 'WARN'}")
    print(f"Assembled <=55 lb: {'PASS' if total * LB_PER_KG <= 55 else 'WARN'}")


if __name__ == "__main__":
    main()

