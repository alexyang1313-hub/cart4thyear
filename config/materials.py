"""Material data used for mass estimates and CAD labeling."""

ALUMINUM_6061_T6 = {"name": "6061-T6 aluminum", "density_g_cm3": 2.70}
ALUMINUM_SHEET = {"name": "5052/6061 aluminum sheet", "density_g_cm3": 2.70}
STAINLESS = {"name": "stainless steel hardware", "density_g_cm3": 7.90}
ABS = {"name": "ABS/polycarbonate enclosure placeholder", "density_g_cm3": 1.15}
RUBBER = {"name": "rubber tire placeholder", "density_g_cm3": 1.10}
FABRIC = {"name": "coated outdoor fabric placeholder", "density_g_cm3": 0.35}
NYLON = {"name": "nylon isolation washer", "density_g_cm3": 1.15}

NOTES = [
    "Use anodized or powder-coated aluminum for outdoor corrosion resistance.",
    "Seal tube ends with caps but include drain/weep holes at low points.",
    "Use stainless fasteners with nylon isolation washers and anti-seize where they contact aluminum.",
    "Prototype brackets should be bolted or riveted where iteration is expected.",
]

