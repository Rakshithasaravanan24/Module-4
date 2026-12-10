import math


class cse:
    def mech(self, r):
        area = math.pi * r * r
        print(area)


radius = float(input("Enter the radius of the circle: "))
obj = cse()
obj.mech(radius)
