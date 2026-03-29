import math
from circle_geo import circle_area, circle_circumference, circle_from_3_points, circles_intersect, point_on_circle, tangent_lines
assert abs(circle_area(1) - math.pi) < 0.01
assert abs(circle_circumference(1) - 2*math.pi) < 0.01
c, r = circle_from_3_points((0,0),(1,0),(0,1))
assert abs(c[0]-0.5)<0.01 and abs(c[1]-0.5)<0.01
pts = circles_intersect((0,0), 1, (1,0), 1)
assert len(pts) == 2
pts2 = circles_intersect((0,0), 1, (5,0), 1)
assert len(pts2) == 0
p = point_on_circle((0,0), 1, 0)
assert abs(p[0]-1)<0.01 and abs(p[1])<0.01
tans = tangent_lines((0,0), 1, (2,0))
assert len(tans) == 2
print("circle_geo tests passed")
