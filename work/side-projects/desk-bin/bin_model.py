import cadquery as cq
from cadquery import selectors as sel
import sys

# ---------------- parameters (mm), same as desk_bin.py ----------------
T = 25.4            # desk thickness (1 inch)
W = 230.0           # bin total width
H = 110.0           # bin height
B = 78.0            # bottle hole diameter
C = 60.0            # bottle hole depth
WALL = 2.0
Q = B + 12          # square bottle block size = bin depth
BOTTLE_RIGHT = True
DRAFT = 3.0
R_TOP, R_BOT = 12.0, 10.0
HOLLOW = False      # hide an empty, self-supporting pocket under the bottle hole
RIM_FILLET = 0.9


def _rrect(x0, x1, y0, y1, r):
    return (cq.Sketch().push([((x0 + x1) / 2, (y0 + y1) / 2)]).rect(x1 - x0, y1 - y0).reset()
            .vertices().fillet(r))


def _tapered(x0, x1, y0, y1, h, inset_front, inset_side_l, inset_side_r, r_top, r_bot, z0=0.0):
    bot = _rrect(x0, x1 - inset_front, y0 + inset_side_l, y1 - inset_side_r, r_bot)
    top = _rrect(x0, x1, y0, y1, r_top)
    return (cq.Workplane("XY", origin=(0, 0, z0)).placeSketch(bot, top.moved(cq.Location(cq.Vector(0, 0, h))))
            .loft())


def make_bin():
    t = WALL
    ch = 1.2
    main = _tapered(0, Q, -W, 0, H - ch, DRAFT * (H - ch) / H, DRAFT * (H - ch) / H, DRAFT * (H - ch) / H,
                    R_TOP, R_BOT + 0.02 * ch, z0=ch)
    bx1, by0, by1 = Q - DRAFT, -W + DRAFT, -DRAFT
    foot = (cq.Workplane("XY").placeSketch(_rrect(ch, bx1 - ch, by0 + ch, by1 - ch, R_BOT - ch),
            _rrect(0, bx1, by0, by1, R_BOT).moved(cq.Location(cq.Vector(0, 0, ch)))).loft())
    outer = main.union(foot)
    cy0, cy1 = -(W - Q) + t / 2, -t
    sl, sr = 0.0, DRAFT
    k = (H - t) / H
    cav = _tapered(t, Q - t, cy0, cy1, H - t + 1, DRAFT * k, sl * k, sr * k, R_TOP - t, R_BOT - t, z0=t)
    try:
        cav = cav.faces("<Z").edges().fillet(6)
    except Exception as e:
        print("cavity floor fillet skipped", e)
    b = outer.cut(cav)
    by = -W + Q / 2
    pocket = cq.Workplane("XY", origin=(0, 0, H - C)).center(Q / 2, by).circle(B / 2).extrude(C + 1)
    pocket = pocket.faces("<Z").edges().fillet(4)
    b = b.cut(pocket)
    lead = cq.Solid.makeCone(B / 2 - 0.2, B / 2 + 2.5, 2.7, pnt=cq.Vector(Q / 2, by, H - 2.7))
    b = b.cut(cq.Workplane().add(lead))
    for r in (RIM_FILLET, 0.8, 0.7, 0.6, 0.5):
        try:
            b = b.faces(">Z").edges().fillet(r); print("rim fillet", r); break
        except Exception:
            pass

    if HOLLOW:
        # Empty space under the bottle hole, sealed inside so it still looks solid.
        # Its roof is a 45 degree pyramid so it prints upright with no supports.
        floor_top = H - C - t            # keep a t-thick floor under the bottle
        x0, x1 = t, Q - DRAFT - t        # inside the back / front walls (at the narrow bottom)
        y0, y1 = -W + DRAFT + t, -(W - Q) - t / 2   # inside the right wall / divider
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        half = min(x1 - x0, y1 - y0) / 2
        z_base = t
        z_eave = floor_top - half        # where the 45 degree roof starts
        rv = R_BOT - t + 1.0             # rounded corners so the wall stays t thick at the outer corners
        box = (cq.Workplane("XY", origin=(0, 0, z_base))
               .placeSketch(_rrect(x0, x1, y0, y1, rv)).extrude(z_eave - z_base))
        d = half - 0.5
        roof = (cq.Workplane("XY", origin=(0, 0, z_eave))
                .placeSketch(_rrect(x0, x1, y0, y1, rv),
                             _rrect(x0 + d, x1 - d, y0 + d, y1 - d, max(rv - d, 0.5))
                             .moved(cq.Location(cq.Vector(0, 0, d)))).loft())
        void = box.union(roof)
        b = b.cut(void)

    for r in (1.2, 1.0, 0.8, 0.6):
        try:
            b = b.faces("<Z").edges().chamfer(r); print("bin base chamfer", r); break
        except Exception:
            pass

    lip_len = 11.0
    prof = (cq.Workplane("XZ", origin=(0, -8, 0)).polyline([
        (1.5, H), (-lip_len, H), (-lip_len, H - 9.5), (-lip_len + 3, H - 9.5),
        (-lip_len + 3, H - 3), (1.5, H - 3)]).close().extrude(W - 16))
    for (x, z, r) in [(-lip_len, H, 2.0), (-lip_len, H - 9.5, 1.2), (-lip_len + 3, H - 9.5, 1.2),
                      (-lip_len + 3, H - 3, 1.0)]:
        try:
            prof = prof.edges("|Y").edges(sel.NearestToPointSelector((x, -W / 2, z))).fillet(r)
        except Exception as e:
            print("lip fillet skipped", e)
    try:
        prof = prof.faces("<Y or >Y").edges().fillet(0.8)
    except Exception:
        pass
    b = b.union(prof)

    y_rib = H - ((T + 11.0) - (-18.0))
    rib = (cq.Workplane("XZ", origin=(0, -8, 0)).center(-7.1, y_rib).rect(14.2, 8).extrude(W - 16))
    try:
        rib = rib.edges().fillet(1.5)
    except Exception:
        pass
    rib = rib.union(cq.Workplane("XZ", origin=(0, -8, 0)).center((t - 1.5) / 2 - 0.5, y_rib).rect(t - 0.5 + 1, 8).extrude(W - 16))
    b = b.union(rib)
    return b.rotate((0, 0, 0), (1, 0, 0), -90)


if __name__ == "__main__":
    out = sys.argv[1]
    if len(sys.argv) > 2:
        WALL = float(sys.argv[2])
    if len(sys.argv) > 3:
        HOLLOW = sys.argv[3] == "1"
    if len(sys.argv) > 4:
        RIM_FILLET = float(sys.argv[4])
    b = make_bin()
    print("valid", b.val().isValid(), "solids", len(b.solids().vals()), "volume cm3", round(b.val().Volume() / 1000, 1))
    cq.exporters.export(b, out + ".stl", tolerance=0.02, angularTolerance=0.1)
    cq.exporters.export(b, out + ".step")
