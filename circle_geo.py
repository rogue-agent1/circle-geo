#!/usr/bin/env python3
"""Circle geometry utilities. Zero dependencies."""
import math

def circle_area(r): return math.pi * r * r
def circle_circumference(r): return 2 * math.pi * r

def circle_from_3_points(p1, p2, p3):
    ax,ay=p1; bx,by=p2; cx,cy=p3
    d = 2*(ax*(by-cy)+bx*(cy-ay)+cx*(ay-by))
    if abs(d) < 1e-10: return None
    ux = ((ax*ax+ay*ay)*(by-cy)+(bx*bx+by*by)*(cy-ay)+(cx*cx+cy*cy)*(ay-by))/d
    uy = ((ax*ax+ay*ay)*(cx-bx)+(bx*bx+by*by)*(ax-cx)+(cx*cx+cy*cy)*(bx-ax))/d
    r = math.hypot(ax-ux, ay-uy)
    return (ux, uy), r

def circles_intersect(c1, r1, c2, r2):
    d = math.hypot(c2[0]-c1[0], c2[1]-c1[1])
    if d > r1 + r2: return []  # no intersection
    if d < abs(r1 - r2): return []  # contained
    if abs(d) < 1e-10: return []  # concentric
    a = (r1*r1 - r2*r2 + d*d) / (2*d)
    h = math.sqrt(max(0, r1*r1 - a*a))
    mx = c1[0] + a*(c2[0]-c1[0])/d
    my = c1[1] + a*(c2[1]-c1[1])/d
    if abs(h) < 1e-10: return [(mx, my)]
    dx = h*(c2[1]-c1[1])/d; dy = h*(c2[0]-c1[0])/d
    return [(mx+dx, my-dy), (mx-dx, my+dy)]

def point_on_circle(center, radius, angle):
    return (center[0]+radius*math.cos(angle), center[1]+radius*math.sin(angle))

def tangent_lines(center, radius, point):
    dx, dy = point[0]-center[0], point[1]-center[1]
    d = math.hypot(dx, dy)
    if d < radius - 1e-10: return []
    if abs(d - radius) < 1e-10: return [math.atan2(dy, dx) + math.pi/2]
    angle = math.acos(radius / d)
    base = math.atan2(dy, dx)
    return [base + angle, base - angle]

if __name__ == "__main__":
    c, r = circle_from_3_points((0,0),(1,0),(0,1))
    print(f"Circle: center={c}, radius={r:.3f}")
