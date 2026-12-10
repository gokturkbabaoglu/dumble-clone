#!/usr/bin/env python3
"""Lehim haritası için KiCad kartından geometri ve parça bilgisi çıkarır.

Kullanım: python3 cikar.py KART.kicad_pcb cikti.json
Koordinatlar mm, KiCad'in kendi eksenleri (y aşağı). Yalnız okur, kartı değiştirmez.
"""
import json
import math
import sys

import pcbnew

MM = 1e6


def r(v):
    return round(v / MM, 3)


def poly_d(ps):
    """SHAPE_POLY_SET -> SVG path d (dış hat + delikler, evenodd)."""
    out = []
    for i in range(ps.OutlineCount()):
        chains = [ps.Outline(i)] + [ps.Hole(i, h) for h in range(ps.HoleCount(i))]
        for ch in chains:
            n = ch.PointCount()
            if n < 2:
                continue
            pts = [ch.CPoint(j) for j in range(n)]
            out.append("M" + " L".join(f"{r(p.x)} {r(p.y)}" for p in pts) + "Z")
    return "".join(out)


def shape_d(s):
    """Grafik şekli -> (d, dolu_mu)."""
    t = s.GetShape()
    if t == pcbnew.SHAPE_T_SEGMENT:
        a, b = s.GetStart(), s.GetEnd()
        return f"M{r(a.x)} {r(a.y)} L{r(b.x)} {r(b.y)}", False
    if t == pcbnew.SHAPE_T_RECTANGLE:
        a, b = s.GetStart(), s.GetEnd()
        return (f"M{r(a.x)} {r(a.y)} L{r(b.x)} {r(a.y)} L{r(b.x)} {r(b.y)} L{r(a.x)} {r(b.y)}Z",
                s.IsSolidFill())
    if t == pcbnew.SHAPE_T_CIRCLE:
        c, rad = s.GetCenter(), s.GetRadius()
        x, y, rr = r(c.x), r(c.y), r(rad)
        return (f"M{x - rr} {y} A{rr} {rr} 0 1 0 {x + rr} {y} A{rr} {rr} 0 1 0 {x - rr} {y}Z",
                s.IsSolidFill())
    if t == pcbnew.SHAPE_T_ARC:
        a, m, b = s.GetStart(), s.GetArcMid(), s.GetEnd()
        c = s.GetCenter()
        rr = r(s.GetRadius())
        ang = s.GetArcAngle().AsDegrees()
        large = 1 if abs(ang) > 180 else 0
        # süpürme yönü: a->m->b çapraz çarpımı
        cr = (m.x - a.x) * (b.y - a.y) - (m.y - a.y) * (b.x - a.x)
        sweep = 0 if cr > 0 else 1
        return f"M{r(a.x)} {r(a.y)} A{rr} {rr} 0 {large} {sweep} {r(b.x)} {r(b.y)}", False
    if t == pcbnew.SHAPE_T_POLY:
        return poly_d(s.GetPolyShape()), s.IsSolidFill()
    return "", False


def kategori(fp, val):
    lib = str(fp.GetFPID().GetLibItemName())
    if lib.startswith("R_Axial"):
        return "kopru" if val.upper() in ("0R", "0") else "direnc"
    if lib.startswith("CP_Radial"):
        return "elko"
    if lib.startswith("C_Rect"):
        return "film"
    if lib.startswith("C_Disc"):
        return "seramik"
    if lib.startswith("D_"):
        return "diyot"
    if lib.startswith("LED"):
        return "led"
    if lib.startswith("DIP"):
        return "entegre"
    if lib.startswith("TO-220"):
        return "guc"
    if lib.startswith("TO-92"):
        return "transistor"
    if lib.startswith("Pot_"):
        return "pot"
    if lib.startswith("Potentiometer"):
        return "trimpot"
    if lib.startswith(("Jak", "PJ-")):
        return "jak"
    if lib.startswith("TerminalBlock"):
        return "klemens"
    if lib.startswith("Sigorta"):
        return "sigorta"
    if lib.startswith("SolderWire"):
        return "tel"
    if lib.startswith("MountingHole"):
        return "vida"
    return "diger"


def main(src, dst):
    b = pcbnew.LoadBoard(src)
    BCU = pcbnew.B_Cu
    err = int(0.01 * MM)

    edge = [shape_d(d)[0] for d in b.GetDrawings() if d.GetLayer() == pcbnew.Edge_Cuts]
    bb = b.GetBoardEdgesBoundingBox()

    # Bakır (alt yüz): kaplamalar + B.Cu çizimleri dolu, izler çizgi
    cu = pcbnew.SHAPE_POLY_SET()
    for z in b.Zones():
        if z.GetIsRuleArea() or not z.IsOnLayer(BCU):
            continue
        cu.Append(z.GetFilledPolysList(BCU))
    for d in b.GetDrawings():
        if d.GetLayer() == BCU:
            d.TransformShapeToPolygon(cu, BCU, 0, err, pcbnew.ERROR_INSIDE)
    tracks = {}
    for t in b.GetTracks():
        if t.GetLayer() != BCU:
            continue
        w = r(t.GetWidth())
        a, e = t.GetStart(), t.GetEnd()
        if t.GetClass() == "PCB_ARC":
            ps = pcbnew.SHAPE_POLY_SET()
            t.TransformShapeToPolygon(ps, BCU, 0, err, pcbnew.ERROR_INSIDE)
            cu.Append(ps)
            continue
        tracks.setdefault(w, []).append(f"M{r(a.x)} {r(a.y)} L{r(e.x)} {r(e.y)}")

    parts = []
    allpads = pcbnew.SHAPE_POLY_SET()
    for fp in b.GetFootprints():
        ref, val = fp.GetReference(), fp.GetValue()
        cat = kategori(fp, val)
        fab, crt = [], []
        for g in fp.GraphicalItems():
            if g.GetClass() != "PCB_SHAPE":
                continue
            ln = g.GetLayer()
            if ln == pcbnew.F_Fab:
                fab.append(shape_d(g))
            elif ln == pcbnew.F_CrtYd:
                crt.append(shape_d(g)[0])
        for z in fp.Zones():
            if z.IsOnLayer(BCU) and not z.GetIsRuleArea():
                cu.Append(z.GetFilledPolysList(BCU))
        pads = []
        for p in fp.Pads():
            ps = pcbnew.SHAPE_POLY_SET()
            p.TransformShapeToPolygon(ps, BCU, 0, err, pcbnew.ERROR_INSIDE)
            allpads.Append(ps)
            c = p.GetPosition()
            pads.append({
                "n": p.GetNumber(), "net": p.GetNetname(),
                "x": r(c.x), "y": r(c.y), "d": poly_d(ps),
                "dr": r(p.GetDrillSizeX()),
                "sq": p.GetShape() in (pcbnew.PAD_SHAPE_RECTANGLE, pcbnew.PAD_SHAPE_ROUNDRECT),
            })
        cb = fp.GetCourtyard(pcbnew.F_CrtYd).BBox() if crt else fp.GetBoundingBox(False)
        pos = fp.GetPosition()
        parts.append({
            "ref": ref, "val": val, "cat": cat,
            "lib": str(fp.GetFPID().GetLibItemName()),
            "x": r(pos.x), "y": r(pos.y), "rot": fp.GetOrientationDegrees(),
            "fab": [[d, f] for d, f in fab if d],
            "crt": crt,
            "bb": [r(cb.GetX()), r(cb.GetY()), r(cb.GetWidth()), r(cb.GetHeight())],
            "pads": pads,
        })

    # tüm çizim kutusu: kart + taşan parçalar
    xs = [bb.GetX() / MM, bb.GetRight() / MM]
    ys = [bb.GetY() / MM, bb.GetBottom() / MM]
    for p in parts:
        x, y, w, h = p["bb"]
        xs += [x, x + w]
        ys += [y, y + h]
    data = {
        "board": [r(bb.GetX()), r(bb.GetY()), r(bb.GetWidth()), r(bb.GetHeight())],
        "view": [min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)],
        "edge": "".join(edge),
        "copper": poly_d(cu),
        "tracks": {str(w): "".join(v) for w, v in tracks.items()},
        "parts": sorted(parts, key=lambda p: p["ref"]),
    }
    with open(dst, "w") as f:
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
    print(dst, "parça", len(parts), "bakır", len(data["copper"]) // 1024, "KB")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
