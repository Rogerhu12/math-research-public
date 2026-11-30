"""Exact inequalities for the twofold protected cylinder and local marker reach budget."""
from fractions import Fraction as Q


k=Q(11,20)
sweep=Q(19,25)
s=Q(7,10)
width=Q(63,100)
eps=Q(1,10**6)
radius=Q(31,100)
chord=Q(1,20)
a=Q(1,10000)
b=Q(1,200)
r0=Q(1,200)
height=Q(1,10**9)
assert 2*s-width-sweep==Q(1,100)
offset=1/k-(Q(11,7)-s)-k*s**2/2
x=k*sweep/2
held=2*offset*(x-x**3/6)-2*eps
held_width=width-k*k*width**3/24
assert offset>Q(812,1000) and held>Q(33694,100000)
assert held_width>Q(62684,100000)
assert Q(8)*height/r0+k*height<a
assert Q(56)*height/r0**2+2*k*8*height/r0+k*k*height<b
t=1-(chord/(2*radius))**2
lower_sqrt=Q(9967,10000)
assert lower_sqrt**2<t
near=(1/radius+b)/(lower_sqrt-a)**2
far=(1/radius+4*a/((1-a)*chord)+4*eps/chord**2)/(1-2*eps/chord)**2
assert max(near,far)<Q(1000,307)
d=Q(303,100)+2*eps
assert held>Q(1,10)*d and held_width>Q(1,5)*d and Q(307,1000)>Q(1,10)*d
print(dict(held_floor=str(held),open_patch_diameter_floor=str(held_width),
           center_offset_floor=str(offset),near_reciprocal=str(near),
           far_reciprocal=str(far),diameter_ceiling=str(d)))
