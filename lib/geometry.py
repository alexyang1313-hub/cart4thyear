"""Reusable robust primitives for the wagon CAD scripts."""
import math
import os
from typing import Iterable

from build123d import *  # noqa: F401,F403


def colorize(obj, rgba):
    obj.color = Color(*rgba)
    return obj


def box(length, width, height, align=(Align.CENTER, Align.CENTER, Align.CENTER)):
    return Box(length, width, height, align=align)


def tube_x(length, outer, wall):
    inner = max(outer - 2.0 * wall, 0.1)
    return Box(length, outer, outer) - Box(length + 2.0, inner, inner)


def tube_y(length, outer, wall):
    inner = max(outer - 2.0 * wall, 0.1)
    return Box(outer, length, outer) - Box(inner, length + 2.0, inner)


def tube_z(length, outer, wall):
    inner = max(outer - 2.0 * wall, 0.1)
    return Box(outer, outer, length) - Box(inner, inner, length + 2.0)


def cyl_z(radius, height):
    return Cylinder(radius, height)


def cyl_x(radius, length):
    return Rot(0, 90, 0) * Cylinder(radius, length)


def cyl_y(radius, length):
    return Rot(90, 0, 0) * Cylinder(radius, length)


def washer(outer_d, inner_d, thickness):
    return Cylinder(outer_d / 2.0, thickness) - Cylinder(inner_d / 2.0, thickness + 1.0)


def named_compound(children: Iterable):
    return Compound(children=list(children))


def safe_export_step(obj, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    export_step(obj, path)


def safe_export_stl(obj, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    export_stl(obj, path)


def try_export_parasolid(obj, path):
    """Attempt Parasolid export if the local CAD backend exposes it.

    build123d/OCP installations commonly provide STEP/STL but not licensed
    Parasolid export. Returning False is expected on most open-source setups.
    """
    try:
        from build123d import export_x_t  # type: ignore

        os.makedirs(os.path.dirname(path), exist_ok=True)
        export_x_t(obj, path)
        return True
    except Exception:
        return False


def diagonal_bar(length, width, thickness, angle_deg, z=0.0):
    return Pos(0, 0, z) * Rot(0, 0, angle_deg) * Box(length, width, thickness)


def grid_positions(rows, cols, length, width, margin_x, margin_y):
    xs = [0.0] if cols == 1 else [
        -length / 2.0 + margin_x + i * (length - 2.0 * margin_x) / (cols - 1)
        for i in range(cols)
    ]
    ys = [0.0] if rows == 1 else [
        -width / 2.0 + margin_y + i * (width - 2.0 * margin_y) / (rows - 1)
        for i in range(rows)
    ]
    return [(x, y) for y in ys for x in xs]


def bbox_tuple(obj):
    bb = obj.bounding_box()
    return (
        round(bb.min.X, 3),
        round(bb.min.Y, 3),
        round(bb.min.Z, 3),
        round(bb.max.X, 3),
        round(bb.max.Y, 3),
        round(bb.max.Z, 3),
    )


def bbox_size(obj):
    bb = obj.bounding_box()
    return (bb.max.X - bb.min.X, bb.max.Y - bb.min.Y, bb.max.Z - bb.min.Z)

