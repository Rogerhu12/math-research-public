"""Strict visibility and open-window bounds from the fixed physical axial support gap."""
from fractions import Fraction as Q
import mpmath as mp

iv = mp.iv
iv.dps = 45

def rational(x):
    v=Q(x)
    return iv.mpf(v.numerator)/v.denominator

def verify(row):
    k,S,G,phase,width,y_max,center_min,motion_min,chord_min,D=map(rational,row)
    assert Q(row[3])+Q(row[4])==2*Q(row[1])-Q(".01")
    U=iv.pi/2-S
    xs=iv.sin(k*S)/k
    ys=(1-iv.cos(k*S))/k
    d=G-xs+ys
    Y=ys+(iv.sqrt(2*U**2-d**2)-d)/2
    distance=1/k-Y
    motion=2*distance*iv.sin(k*phase/2)-rational(".000002")
    chord=2*iv.sin(k*width/2)/k
    assert Y<y_max and distance>center_min
    assert motion>motion_min and chord>chord_min
    assert 10*motion>D and 5*chord>D
    print("k,S,G",row[:3],"Y",Y,"offset",distance,"motion",motion,"chord",chord,"D",row[-1])

verify([".55",".70",".16",".696",".694",".912061",".906121",".344747",".689794","3.4474"])
verify([".66",".75",".24",".819",".671",".891761",".623391",".332878",".665530","3.3276"])
