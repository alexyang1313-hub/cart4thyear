"""Generate lightweight PNG previews from exported STL files."""
import os
import struct
import sys

sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from lib.paths import PNG, STL


def read_binary_stl(path, max_tris=3500):
    with open(path, "rb") as f:
        f.read(80)
        tri_count = struct.unpack("<I", f.read(4))[0]
        step = max(1, tri_count // max_tris)
        tris = []
        for i in range(tri_count):
            data = f.read(50)
            if len(data) < 50:
                break
            if i % step:
                continue
            vals = struct.unpack("<12fH", data)
            tris.append([(vals[3], vals[4], vals[5]), (vals[6], vals[7], vals[8]), (vals[9], vals[10], vals[11])])
    return tris


def render(name, elev=22, azim=-42):
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection

    path = os.path.join(STL, f"{name}.stl")
    tris = read_binary_stl(path)
    points = [p for tri in tris for p in tri]
    xs, ys, zs = zip(*points)
    fig = plt.figure(figsize=(9, 6))
    ax = fig.add_subplot(111, projection="3d")
    mesh = Poly3DCollection(tris, alpha=0.72, linewidths=0.02)
    mesh.set_facecolor("#b8bcbc")
    mesh.set_edgecolor("#303030")
    ax.add_collection3d(mesh)
    cx, cy, cz = (sum(xs) / len(xs), sum(ys) / len(ys), sum(zs) / len(zs))
    span = max(max(xs) - min(xs), max(ys) - min(ys), max(zs) - min(zs)) / 2.0
    ax.set_xlim(cx - span, cx + span)
    ax.set_ylim(cy - span, cy + span)
    ax.set_zlim(max(0, cz - span), cz + span)
    ax.set_xlabel("X length (mm)")
    ax.set_ylabel("Y width (mm)")
    ax.set_zlabel("Z height (mm)")
    ax.view_init(elev=elev, azim=azim)
    ax.set_title(name)
    os.makedirs(PNG, exist_ok=True)
    out = os.path.join(PNG, f"{name}.png")
    plt.tight_layout()
    plt.savefig(out, dpi=130)
    plt.close(fig)
    print(f"wrote {out}")


def main():
    for name in [
        "wagon_deployed_full",
        "wagon_full_cargo_mode",
        "wagon_full_assembly_fitup",
        "wagon_rear_plate_removed",
        "wagon_collapsed_full",
        "wagon_storage_mode",
        "wagon_short_mobile_mode",
        "exploded_view",
        "front_motor_suspension_module",
        "rear_suspension_module",
        "telescoping_rail_detail",
        "floor_plate_detail",
    ]:
        render(name)


if __name__ == "__main__":
    main()
