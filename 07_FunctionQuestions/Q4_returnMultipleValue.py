import math

def circle(r):
   area = math.pi * r **2
   circumference = 2 * math.pi * r
   return area, circumference

a,c  = circle(5)
print("Area is :", round(a,2))
print("Circumference is :", round(c,2))