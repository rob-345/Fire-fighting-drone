# SPDX-FileCopyrightText: 2026 rob-345
# SPDX-License-Identifier: CERN-OHL-P-2.0
# Fire-fighting Drone - https://github.com/rob-345/Fire-fighting-drone
# See NOTICE and LICENSE. No warranty.

"""Build the original EO-02 shared bracket, CP-04 mount and CP-05 enclosure.

Requires CadQuery 2.8.0. Dimensions are in mm. The assembly origin and Z-up
orientation match Original parts.sc. Run with a new, empty output directory.
Only the three custom parts are generated. No supplier files are read.
"""

import argparse
from pathlib import Path
from math import radians, sin, cos
import cadquery as cq


def block(x, y, z, l, w, h, r=0, d="Z"):
    a = cq.Workplane("XY").box(l, w, h)
    if r:
        a = a.edges("|" + d if d else None).fillet(r)
    return a.val().translate((x, y, z))


def tube(x, z, y0, y1, r):
    return cq.Solid.makeCylinder(r, y1 - y0, (x, y0, z), (0, 1, 0))


def drill(x, y, z0, z1, r):
    return cq.Solid.makeCylinder(r, z1 - z0, (x, y, z0))


angle = 20.0
Y0 = 155.0
Z0 = -61.0


def place(a):
    return a.rotate((0, 0, 0), (1, 0, 0), -angle).translate((0, Y0, Z0))


def camera_support():
    # Front face y=0 in camera coordinates, 3 mm backing with central harness opening.
    back = block(0, -1.5, 11, 38, 3, 73)
    back = back.cut(block(0, 0, 0, 22.4, 8, 36.6, 2.2, "Y"))
    for x in [-13, 13]:
        for z in [-20.8, 20.8]:
            back = back.cut(tube(x, z, -4, 1, 0.95))
    back = place(back).intersect(block(0, 155, -67, 100, 200, 100))
    # Formed return represented by a solid heel, machining radii omitted.
    outline = [
        (-32, 106),
        (-32, 120),
        (-19, 139),
        (-19, 168.5),
        (19, 168.5),
        (19, 139),
        (32, 120),
        (32, 106),
        (11, 106),
        (11, 114),
        (-11, 114),
        (-11, 106),
    ]
    base = (
        cq.Workplane("XY", origin=(0, 0, -20))
        .polyline(outline)
        .close()
        .extrude(3)
        .edges("|Z")
        .fillet(2.5)
        .val()
    )
    for x in [-25, 25]:
        base = base.cut(drill(x, 113, -21, -16, 1.7))
    base = base.cut(block(0, 140, -18.5, 22, 31, 5, 5))
    mount = back.fuse(base).clean()
    # Short side gussets stiffen the cantilever below the foot.
    for x in [-19, 16]:
        tri = (
            cq.Workplane("YZ", origin=(x, 0, 0))
            .polyline([(139, -20), (168, -20), (162.8, -37), (159.4, -37)])
            .close()
            .extrude(3)
            .val()
        )
        mount = mount.fuse(tri).clean()
    return mount


Y = 170
Z = -158
pitch = 5


def mount(t):
    return t.rotate((0, 0, 0), (1, 0, 0), pitch).translate((0, Y, Z))


def support():
    orig = camera_support()
    # Continuous 3 mm back, with two windows between the four mounting points.
    plate = block(0, -1.5, 0, 99, 3, 56.7, 5, "Y")
    for x in [-20, 20]:
        plate = plate.cut(block(x, -1.5, 0, 28, 7, 40, 5, "Y"))
    for x in [-43.75, 43.75]:
        for z in [-22, 22]:
            plate = plate.cut(tube(x, z, -4, 1, 1.7))

    # Attach a central web to the lower edge of the original camera support,
    # preserving the rear interface, fastener heads and service window.
    def pt(y, z):
        return (
            155 + cos(radians(20)) * y + sin(radians(20)) * z,
            -61 - sin(radians(20)) * y + cos(radians(20)) * z,
        )

    def foot(y, z):
        return (
            Y + cos(radians(pitch)) * y - sin(radians(pitch)) * z,
            Z + sin(radians(pitch)) * y + cos(radians(pitch)) * z,
        )

    contour = [
        pt(-3, -23),
        pt(0, -23),
        pt(0, -32),
        foot(0, 29),
        foot(0, 24),
        foot(-3, 24),
        foot(-3, 27),
        pt(-3, -33),
    ]
    web = (
        cq.Workplane("YZ", origin=(-15, 0, 0))
        .polyline(contour)
        .close()
        .extrude(30)
        .val()
    )
    a = orig.fuse(web).fuse(mount(plate)).clean()
    return a


saddle = [(86, 37), (-86, 37), (-86, -37), (86, -37)]
pcb = [(69, -37), (69, 32), (-52.5, -37), (-52.5, 32)]
lid = [(x, y) for x in [-86, 86] for y in [-46, 46]]


def rect(x, y, z, dx, dy, dz, r=0, axis="Z"):
    s = cq.Workplane().box(dx, dy, dz)
    if r:
        s = s.edges("|" + axis).fillet(r)
    return s.val().translate((x, y, z))


def cyl(x, y, a, b, r):
    return cq.Solid.makeCylinder(r, b - a, (x, y, a))


def surround():
    p = rect(0, 0, -45, 184, 104, 2, 6)
    for x, y in saddle:
        p = p.cut(cyl(x, y, -48, -42, 1.7))
    for x, y in pcb + lid:
        p = p.fuse(cyl(x, y, -54, -46, 3 if (x, y) in pcb else 4))
        p = p.cut(cyl(x, y, -55, -46.3, 1.25))
    b = rect(0, 0, -65, 184, 104, 38, 6).cut(rect(0, 0, -63.25, 181, 101, 38.5, 4.5))
    # Return bosses take the cover screws from below and bear against the plate posts.
    for x, y in lid:
        b = b.fuse(cyl(x, y, -82.5, -54, 4.85)).cut(cyl(x, y, -86, -52, 1.4))
    # Rear I/O openings through the 1.5 mm wall, including allowances for overmoulds.
    for x, z, w, h in [
        (57, -59.1, 21, 13),
        (32, -59.1, 21, 13),
        (6, -62.8, 20, 19.8),
        (-13, -63.4, 19, 21),
        (-35, -57.65, 30, 9.5),
    ]:
        b = b.cut(rect(x, -51, z, w, 8, h, 1.25, "Y"))
    # Power button, ribbon cables and loom. Long edges rounded to reduce chafing.
    for x, z, w, h in [
        (50.5, -59, 11, 11),
        (68.5, -58.5, 21, 7),
        (32.5, -58.5, 21, 7),
        (12, -61, 14, 13),
    ]:
        b = b.cut(rect(x, 51, z, w, 8, h, 1.4, "Y"))
    # Cooling slots face the heat sink. More openings on both sides support crossflow.
    for i in range(12):
        b = b.cut(rect(-20 + (i - 5.5) * 4.8, 14, -83.25, 2.8, 57, 5, 1.38))
    for x in [-91.25, 91.25]:
        for j in range(10):
            b = b.cut(rect(x, (j - 4.5) * 7.5, -66, 6, 4, 22, 1.98, "X"))
    return p.clean(), b.clean()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path, help="New output directory")
    folder = parser.parse_args().out
    folder.mkdir(parents=True, exist_ok=False)
    plate, cover = surround()
    for key, solid in [("EO02", support()), ("CP04", plate), ("CP05", cover)]:
        if len(solid.Solids()) != 1 or not solid.isValid():
            raise ValueError(key + " failed the solid check")
        path = folder / (key + ".step")
        solid.exportStep(str(path))
        # Put the original attribution in each independent STEP export.
        header = b"HEADER;"
        credit = (
            b"/* Fire-fighting Drone | Copyright (c) 2026 rob-345 | "
            b"SPDX-License-Identifier: CERN-OHL-P-2.0 | "
            b"https://github.com/rob-345/Fire-fighting-drone | See NOTICE. No warranty. */"
        )
        data = path.read_bytes()
        if header not in data:
            raise ValueError("Missing STEP header in " + path.name)
        path.write_bytes(data.replace(header, header + b"\n" + credit, 1))
        print(key, round(solid.Volume(), 3), "cubic mm")


if __name__ == "__main__":
    main()
