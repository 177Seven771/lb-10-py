dist = 0
dist_x = 0
dist_y = 0
import math as m
fn = input("Enter a file name: ")
with open (fn, 'r') as f:
    for i in f:
        x, y = i.split()
        x, y = float(x), float(y)
        tmp = m.sqrt(x**2 + y**2)
        if tmp > dist:
            dist = tmp
            dist_x = x
            dist_y = y
print('There is a point with coordinates at the maximum distance ({:.3}) from the origin of the coordinates ({}, {} )'.format(dist,dist_x,dist_y))