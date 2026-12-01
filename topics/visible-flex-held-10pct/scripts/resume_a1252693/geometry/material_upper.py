"""All-time bound for the q151 marked material phase family.
Run python q151_material_upper.py TOPIC/scripts GEOMETRY_DIR JOINED_CAP_DIR [N].
"""
from fractions import Fraction as Q
import hashlib, json, math, sys
from pathlib import Path
import mpmath as mp
import numpy as np

scripts, geometry, cap_dir = map(Path,sys.argv[1:4])
sys.path.insert(0,str(scripts.resolve()))
import tensor_interval_geometry as g
N=int(sys.argv[4]) if len(sys.argv)>4 else 512
expected='8a22e8937614ee28c619a33ca5a3c5afa95e1cb581bdb6c92a9a315a01decc07'
file=geometry/'tensor.npz'
assert hashlib.sha256(file.read_bytes()).hexdigest()==expected
data=np.load(file)
s,jets,odd,even=[data[k] for k in ('knots','jets','odd','even')]
n=len(odd)
raw=jets.copy()
raw[:,2*n]=0  # The mean of Z cancels in each same-ring material difference.

def absolute(iv):
    return np.maximum(np.abs(iv[0]),np.abs(iv[1]))

def sums(values):
    return g.interval_sum_terms(g.exact(values),0)[1]

def taylor(x, parity):
    # All arguments have absolute value < 1/4. The degree-16 remainder is <2^-80.
    result=g.exact(0.)
    for k in reversed(range(17)):
        c=Q((-1)**(k//2),math.factorial(k)) if k%2==parity else Q(0)
        result=g.add(g.mul(result,x),(g.dn(float(c)),g.up(float(c))))
    return g.add(result,(-2.**-80,2.**-80))

def center(v):
    a,b=v
    mid=g.scale(g.add((a[:,:1],b[:,:1]),(a[:,-1:],b[:,-1:])),.5)
    return g.sub(v,mid)

mp.iv.dps=50
table=np.empty((2,2,4*N))
for i in range(4*N):
    argument=mp.iv.pi*i/(2*N)
    for k,f in enumerate((mp.iv.cos,mp.iv.sin)):
        v=f(argument)
        table[k,0,i]=g.dn(float(v.a)); table[k,1,i]=g.up(float(v.b))

def basis(kind,freq):
    ids=np.asarray(freq)[:,None]*np.arange(N+1)[None,:]%(4*N)
    return table[kind,0][ids],table[kind,1][ids]

blocks=[basis(0,odd),basis(1,odd),basis(0,even)]
co,si=[g.take(basis(k,[1]),0) for k in (0,1)]
sin2=g.take(basis(1,[2]),0)
end,warp=[Q.from_float(float(data[k])) for k in ('physical_end','chart_warp')]
assert 0<warp<Q(4531,10000) and end>Q(19,10)
warps=[]
for value in s:
    t=min(Q(1),max(Q(0),4*Q.from_float(float(value))/end-3))
    warps.append(float(warp*(1-t**3*(10+t*(-15+6*t)))))
phase=(g.dn(warps),g.up(warps))
diameters=[]
spatial_diameters=[]
for i in range(0,len(s),12):
    j=min(len(s),i+12); c=raw[0,:,i:j]
    x,y,z=[g.linear_field(g.exact(row),b) for row,b in zip((c[:n],c[n:2*n],c[2*n+1:]),blocks)]
    true_z=g.add(z,g.exact(jets[0,2*n,i:j,None]))
    spatial_norm=g.add(g.add(g.square(x),g.square(y)),g.square(true_z))
    spatial_diameters.extend(g.up(2*g.up(np.sqrt(spatial_norm[1].max(axis=1)))))
    w=g.scale(g.mul((phase[0][i:j,None],phase[1][i:j,None]),sin2),.5)
    assert np.max(absolute(w))<.25
    cw,sw=taylor(w,0),taylor(w,1)
    cu=g.add(g.mul(co,cw),g.mul(si,sw))
    su=g.sub(g.mul(si,cw),g.mul(co,sw))
    real=g.add(g.mul(x,cu),g.mul(y,su))
    imag=g.sub(g.mul(y,cu),g.mul(x,su))
    norm=g.add(g.add(g.square(center(real)),g.square(imag)),g.square(center(z)))
    diameters.extend(g.up(2*g.up(np.sqrt(norm[1].max(axis=1)))))
diameters=np.asarray(diameters)
spatial_diameters=np.asarray(spatial_diameters)
v=[]
for k in range(3):
    c=np.abs(raw[0])
    v.append([sums(g.up(c[:n]*odd[:,None]**k)),sums(g.up(c[n:2*n]*odd[:,None]**k)),
              sums(g.up(c[2*n+1:]*even[:,None]**k))])
# The actual material angle is u=psi-E(s)sin(2psi)/2.
# |u_psi|<1.454, |u_psipsi|<.907. Norm of each positive sum is rounded up
# with a factor > 1000 times its standard binary64 summation-error bound.
Mpp=(sum(v[2])+3*sum(v[1][:2])+3.1*sum(v[0][:2]))*1.000000000001
diameters=g.up(diameters+Mpp*(1.571/N)**2*.250000000001)
spatial_diameters=g.up(spatial_diameters+sum(v[2])*(1.571/N)**2*.250000000001)
radial=[]
for k in range(3):
    lo,hi=g.hermite_bernstein(s,raw,k)
    c=np.maximum(np.abs(lo),np.abs(hi)).max(axis=0)
    radial.append([sums(c[:n]),sums(c[n:2*n]),sums(c[2*n+1:])])
# |u_s|<1, |u_ss|<7 by |S5'|<=15/8 and |S5''|<=6; both are zero on the plateau.
var=np.asarray([Q.from_float(float(v))>3*end/4 for v in s[1:]])
Mss=(sum(radial[2])+var*(2*sum(radial[1][:2])+8*sum(radial[0][:2])))*1.000000000001
h=g.up(s[1:]-s[:-1])
upper=g.up(np.maximum(diameters[:-1],diameters[1:])+Mss*g.up(h*h)*.250000000001)
mean_second=g.hermite_bernstein(s,jets[:,2*n:2*n+1],2)
Mss_spatial=(sum(radial[2])+absolute(mean_second).max(axis=(0,1)))*1.000000000001
spatial_upper=g.up(np.maximum(spatial_diameters[:-1],spatial_diameters[1:])+Mss_spatial*g.up(h*h)*.250000000001)
geom=json.loads((geometry/'geometry.json').read_text())
diag=geom['center_diagnostics']
assert geom['success'] and geom['data_sha256']==expected and geom['angular_quadrant_boxes']==1024
assert np.max(diag['center_delta_abs_bounds'])<2.4e-10
assert np.max(diag['whole_box_delta_second_abs_bounds'])<.00511
# Use the same Taylor center enclosure as tensor_interval_center.py. Multiply
# by l1 bounds 32,18*w,4*w^2 for the three quintic position-lift weights.
assert float(data['lift_width'])<.041
assert 1.733*(32+18*.041+4*.041**2)*(2.4e-10*(1+.000768)+.00511*.000768**2/2)<1.35e-7
upper=g.up(upper+2.7e-7*(s[:-1]<data['lift_width']))
spatial_upper=g.up(spatial_upper+2.7e-7*(s[:-1]<data['lift_width']))
cap=json.loads((cap_dir/'continuous-cartesian-cap.json').read_text())
flat=json.loads((cap_dir/'regular-flat-complete.json').read_text())
assert cap['tensor_sha256']==expected==flat['tensor'] and cap['ordinary_cartesian_hessian']<.582
assert cap['global_radius_upper']<1.291 and flat['pole']['local_radius']<1.232
assert flat['pole']['linear_horizontal_mismatch']<7e-15 and flat['pole']['orientation']==[1,1]
# At the pole the height has zero gradient, and flattening multiplies the entire
# deviation from the planar map by chi in [0,1]. Marks are stationary.
cap_diameter=2*(.296*7e-15+.582*.296**2/2)
assert cap_diameter<.0511
k=280
assert s[k]>data['lift_width']
x=sum(map(Q.from_float,map(float,jets[0,:n,k])))
z=sum(map(Q.from_float,map(float,jets[0,2*n:,k])))
Dlower=Q(29798748,10**7)
assert Dlower**2<4*(x*x+z*z)
i=int(np.argmax(upper))
print(json.dumps(dict(tensor=expected,angular=N,radial_spans=len(s)-1,
    raw_grid_plus_angular_upper=float(np.max(diameters)),continuous_diameter_upper=float(np.max(upper)),
    worst_span=i,ends=s[i:i+2].tolist(),angular_second_upper=float(Mpp.max()),radial_second_upper=float(Mss.max()),
    cap_diameter_upper=cap_diameter,initial_diameter_lower=float(Dlower),
    initial_diameter_upper=float(np.max(spatial_upper)))))

