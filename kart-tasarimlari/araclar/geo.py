"""Basit 2B geometri (mm). Bağımlılık yok."""
import math


def seg_pt(ax, ay, bx, by, px, py):
    dx, dy = bx - ax, by - ay
    L = dx * dx + dy * dy
    if L == 0:
        return math.hypot(px - ax, py - ay)
    t = max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / L))
    return math.hypot(px - ax - t * dx, py - ay - t * dy)


def _ccw(ax, ay, bx, by, cx, cy):
    return (cy - ay) * (bx - ax) - (by - ay) * (cx - ax)


def seg_intersect(a, b, c, d):
    d1 = _ccw(*c, *d, *a); d2 = _ccw(*c, *d, *b)
    d3 = _ccw(*a, *b, *c); d4 = _ccw(*a, *b, *d)
    return (d1 * d2 < 0) and (d3 * d4 < 0)


def seg_seg(a, b, c, d):
    if seg_intersect(a, b, c, d):
        return 0.0
    return min(seg_pt(*a, *b, *c), seg_pt(*a, *b, *d), seg_pt(*c, *d, *a), seg_pt(*c, *d, *b))


def point_in_poly(px, py, poly):
    inside = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]; xj, yj = poly[j]
        if (yi > py) != (yj > py) and px < (xj - xi) * (py - yi) / (yj - yi + 1e-300) + xi:
            inside = not inside
        j = i
    return inside


def seg_poly(a, b, poly):
    """Doğru parçası ile çokgen (kenar dahil) arası en kısa mesafe; içerdeyse 0."""
    if point_in_poly(a[0], a[1], poly) or point_in_poly(b[0], b[1], poly):
        return 0.0
    m = 1e9
    n = len(poly)
    for i in range(n):
        c = poly[i]; d = poly[(i + 1) % n]
        m = min(m, seg_seg(a, b, c, d))
        if m == 0:
            return 0.0
    return m


def bbox_pts(pts, pad=0.0):
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    return (min(xs) - pad, min(ys) - pad, max(xs) + pad, max(ys) + pad)


def bbox_overlap(a, b):
    return a[0] <= b[2] and b[0] <= a[2] and a[1] <= b[3] and b[1] <= a[3]
