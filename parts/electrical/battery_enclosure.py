from build123d import *  # noqa: F401,F403

from config import colors as c
from config.dimensions import *  # noqa: F401,F403
from lib.geometry import colorize, cyl_z, named_compound


def make_battery_enclosure():
    body = Box(BATTERY_ENCLOSURE_LENGTH_MM, BATTERY_ENCLOSURE_WIDTH_MM, BATTERY_ENCLOSURE_HEIGHT_MM)
    lid = Pos(0, 0, BATTERY_ENCLOSURE_HEIGHT_MM / 2.0 + 3.0) * Box(
        BATTERY_ENCLOSURE_LENGTH_MM + 12.0, BATTERY_ENCLOSURE_WIDTH_MM + 12.0, 6.0
    )
    bosses = []
    for x in (-BATTERY_ENCLOSURE_LENGTH_MM / 2.0 + 28.0, BATTERY_ENCLOSURE_LENGTH_MM / 2.0 - 28.0):
        for y in (-BATTERY_ENCLOSURE_WIDTH_MM / 2.0 + 22.0, BATTERY_ENCLOSURE_WIDTH_MM / 2.0 - 22.0):
            bosses.append(Pos(x, y, BATTERY_ENCLOSURE_HEIGHT_MM / 2.0 + 8.0) * cyl_z(5.0, 7.0))
    splash_lip = Pos(0, 0, BATTERY_ENCLOSURE_HEIGHT_MM / 2.0 + 8.0) * Box(
        BATTERY_ENCLOSURE_LENGTH_MM + 28.0, BATTERY_ENCLOSURE_WIDTH_MM + 22.0, 3.0
    )
    return colorize(named_compound([body, lid, splash_lip, *bosses]), c.BATTERY_BLACK)

