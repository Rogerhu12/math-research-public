"""Check the precise radial density imported by the complete whole-sphere solver."""
import importlib.util,json,sys
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.integrate import solve_ivp
cfg=json.loads(Path(sys.argv[1]).read_text())
out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
path=next(Path(sys.argv[3]).rglob("smooth-ambient-physical-harmonic-sphere-map-with-hard-two-jets.npz"))
ar=np.load(path);s=ar["material_s"];period=(s[1]-s[0])*len(s)
spec=importlib.util.spec_from_file_location("joined_density",cfg["source"]);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
d=mod.HardLockedRadialDensity(period,ar);rng=np.random.default_rng(501);sig=d.sigma
q=rng.normal(size=d.count)*.037
mid=np.linspace(d.eta0,d.eta1,8193)
original=BSpline(d.knots,d.original,3)
base,_,_=d.evaluate(np.tanh(mid))
restoration=float(abs(base-original(mid)).max())
vmax=.10500001
def eq(v,y):return [y[1],(.12*v)**2*y[0],sig/y[0]]
true=solve_ivp(eq,[0,vmax],[1.,0.,sig*1.08],method="DOP853",rtol=2.3e-14,atol=1.e-15,dense_output=True,max_step=.002)
v=np.linspace(0,.105,1001);j,jp,e=true.sol(v);h,he,hee=d._lower(e)
shoulder=np.array([abs(h-2*np.log(j*np.cosh(e)/sig)).max(),abs(he-(2*jp/sig+2*np.tanh(e))).max(),abs(hee-(2*(.12*v)**2*j**2/sig**2+2/np.cosh(e)**2)).max()])
z=rng.uniform(-.99998,.99998,4096);dz=rng.uniform(-.1,.1,len(z));dq=rng.normal(size=d.count)*.1
free_bar=q.copy()
h,hz,shape,hzz=d.evaluate_second(z,q)
def DH(t):
    hh,h1,_=d.evaluate(z+t*dz,q+t*dq)
    return hh
ht=3.e-6
num=(DH(-2*ht)-8*DH(-ht)+8*DH(ht)-DH(2*ht))/(12*ht)
joint=float(np.max(abs(num-hz*dz-shape@dq)))
same=np.ones_like(z)
def derivative_h1(t):return d.evaluate(z+t,q)[1]
num2=(derivative_h1(-2*ht)-8*derivative_h1(-ht)+8*derivative_h1(ht)-derivative_h1(2*ht))/(12*ht)
# Separate spline knots only for a derivative finite difference of h_z, which has a third derivative jump there.
ok=np.min(abs(abs(z[:,None])-np.tanh(np.unique(d.knots))[None,:]),axis=1)>3*ht
second=float(np.max(np.abs(num2[ok]-hzz[ok])/np.maximum(1.,np.abs(hzz[ok]))))
edge=[]
for i,ee in enumerate([d.eta0,d.eta1]):
    xx=np.tanh(ee);w=1-xx*xx
    c=d.base.copy();c[3:-3]+=q
    b=BSpline(d.knots,c,3)
    sp=np.array([b(ee),b(ee,nu=1),b(ee,nu=2)])
    branch=np.array(d._lower(np.array(ee)) if i==0 else d._cap_eta(np.array(ee)))
    edge.append((sp-branch).tolist())
poles=[float(a) for a in d.evaluate_second(1.,q)[:2]];zero_design=float(abs(d.evaluate(np.array([-1.,-.1,0.,.1,1.]),q)[2]).max())
record=dict(count=d.count,period=period,sigma=sig,largest_locked_coefficient_change=d.endpoint_adjustment,
            original_soft_density_recovery=restoration,independent_shoulder_errors=shoulder.tolist(),
            arbitrary_z_and_free_direction_error=joint,second_z_derivative_relative_error=second,
            endpoint_value_first_second_eta_differences=edge,positive_pole_value_and_derivative=poles,
            hard_design_zero=zero_design)
print("actual hard locked radial audit",json.dumps(record),flush=True)
(out/"actual-radial-density-audit.json").write_text(json.dumps(record,indent=2)+"\n")
assert restoration<3.e-13 and joint<2.e-7 and second<1.e-5 and np.abs(edge).max()<5.e-10
assert shoulder.max()<2.e-12 and zero_design==0
