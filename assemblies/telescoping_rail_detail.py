import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from build123d import *  # noqa: F401,F403

from parts.frame.telescoping_rail_assembly import make_telescoping_rail_assembly


def make_telescoping_rail_detail():
    return make_telescoping_rail_assembly(deployed=True)


def build():
    return make_telescoping_rail_detail()
