"""Compare actual annular and native vertical two-jets at the fixed analytic cut, including binary knot relocation."""
import argparse,hashlib,json,math
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from annulus_lobatto import Annulus,R,fl,SOURCES,digest
def fixed_cut_interval(B):
    """Enclose exp(-B) with rational alternating Taylor brackets; no float enters the bounds."""
    x=B/128
    assert 0<x<1
    v=F(1); even=F(1)
    for j in range(1,44):
        v*=-x/j
        even+=v
    lo=even
    hi=lo-v
    assert 0<lo<hi and hi-lo<F(1,10**50)
    return F(1,100000)*lo**128,F(1,100000)*hi**128


class Interval:
    def __init__(self,lo,hi=None):
        self.lo=F(lo);self.hi=F(lo if hi is None else hi);assert self.lo<=self.hi
    def __add__(self,other):
        o=as_interval(other);return Interval(self.lo+o.lo,self.hi+o.hi)
    __radd__=__add__
    def __neg__(self):return Interval(-self.hi,-self.lo)
    def __sub__(self,other):return self+(-as_interval(other))
    def __rsub__(self,other):return (-self)+other
    def __mul__(self,other):
        o=as_interval(other);v=[a*b for a in (self.lo,self.hi) for b in (o.lo,o.hi)]
        return Interval(min(v),max(v))
    __rmul__=__mul__
    def __truediv__(self,other):
        o=as_interval(other);assert o.lo>0
        return self*Interval(1/o.hi,1/o.lo)
    def upper_abs(self):return max(abs(self.lo),abs(self.hi))

def as_interval(v):return v if isinstance(v,Interval) else Interval(v)

def casteljau(c,t):
    c=[as_interval(v) for v in c]
    while len(c)>1:c=[x+t*(y-x) for x,y in zip(c,c[1:])]
    return c[0]

def jets(c,t,d,count=3):
    v=[]
    for j in range(count):
        v.append(casteljau(c,t));c=[(len(c)-1)*(y-x)/d for x,y in zip(c,c[1:])]
    return v

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('field','geometry','binding','jets','out'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();f=np.load(a.field);raw=json.loads(a.geometry.read_text());bind=json.loads(a.binding.read_text())
    cells=raw.get('geometry',raw.get('log_bernstein'));assert isinstance(cells,list)
    check=raw['geometry'] if 'geometry' in raw else raw
    kh=hashlib.sha256(json.dumps(check,sort_keys=isinstance(check,dict),separators=(',',':')).encode()).hexdigest()
    assert tuple(raw.get('source_sha256',SOURCES))==SOURCES
    assert kh==f['geometry'].item()==bind['annulus_geometry'] and digest(a.field)==bind['annulus_sha256']
    record=json.loads(a.jets.with_name('return.json').read_text());assert record['verified'] and record['field']==digest(a.field) and record['metric']==kh
    z=json.loads(a.jets.read_text())['jets'];M=len(f['Hphysical']);assert np.array_equal(f['y'][:M,0],bind['normalized_U'])
    assert len(z['height'])==len(z['slope'])==len(z['second'])==M and 0<F(z['radius'])
    assert abs(F(R)/F(z['radius'])-1)<F(1,10**13)
    B=F(cells[-1][1]);lo,hi=fixed_cut_interval(B);scale=1<<320
    ri=Interval(F(math.floor(lo*scale),scale),F(math.ceil(hi*scale),scale))
    # Register the actual returned working-coordinate radius at the fixed cut.
    # This is h exactly whenever the returned radius equals R bit for bit.
    unit=ri/F(z['radius']); target_w=ri*fl.AA
    geom=[(F(l),F(u),list(map(F,c))) for l,u,c in cells];fl.RO=F(1,100000)
    md=Annulus(fl.numerical(geom),f['Hphysical'],np.zeros(M),2*M+1)
    r,w,A=md.background(f['x'][:2]);assert r[1]<1e-5
    y=f['y'][:,:2];dy=f['dy'][:,:2]
    dd=F(r[1])-F(r[0]);t=(ri-F(r[0]))/dd
    assert t.upper_abs()<F(1,100000000)
    H=(r*w)[:,None]*y[:M].T;Hp=w[:,None]*y[M+1:].T;Hpp=(w/r)[:,None]*(dy[M+1:]+A*y[M+1:]).T
    mean=w*y[M];mdr=(w/r)*(dy[M]+A*y[M]);d=[]
    cm=[F(mean[0]),F(mean[0])+dd*F(mdr[0])/3,F(mean[1])-dd*F(mdr[1])/3,F(mean[1])]
    vr,vrr=jets(cm,t,dd,2)
    d.append([F(0),(vr+target_w-F(z['meanSlope'])).upper_abs(),(vrr-Interval(z['meanSecond'])/unit).upper_abs()])
    for k in range(M):
        a0,b0,c0,a1,b1,c1=map(F,(H[0,k],Hp[0,k],Hpp[0,k],H[1,k],Hp[1,k],Hpp[1,k]))
        c=[a0,a0+dd*b0/5,a0+2*dd*b0/5+dd*dd*c0/20,a1-2*dd*b1/5+dd*dd*c1/20,a1-dd*b1/5,a1]
        va=jets(c,t,dd)
        vn=[unit*F(z['height'][k]),Interval(z['slope'][k]),Interval(z['second'][k])/unit]
        d.append([(aa-bb).upper_abs() for aa,bb in zip(va,vn)])
    m=[2*i for i in range(M+1)];rl=ri.lo
    S=lambda j,n=0:sum(mm**n*row[j] for mm,row in zip(m,d))
    def up(v):return float(np.nextafter(float(v),np.inf))
    result=dict(field=digest(a.field),metric=kh,binding=digest(a.binding),native_jets=digest(a.jets),native_root_receipt=digest(a.jets.with_name('return.json')),
        modes=M,native_work_radius=z['radius'],native_to_target_length_ratio_error=str(F(R)/F(z['radius'])-1),native_background_slope_error=up((target_w-F(z['backgroundSlope'])).upper_abs()),native_background_second_error=up((Interval(z['backgroundSecond'])/unit).upper_abs()),native_actual_vs_requested_work_height=up(max(abs(F(x)-F(y)) for x,y in zip(z['height'],bind['computational_H']))),analytic_cut='(1/100000)*exp(-B)',B=str(B),binary_first_knot=float(r[0]),knot_displacement_in_first_interval_bound=up(t.upper_abs()),
        vertical_C0=up(S(0)),vertical_radial_C1=up(S(1)),vertical_radian_C1_over_r=up(S(0,1)/rl),
        vertical_rr=up(S(2)),vertical_polar_covariant_rt_over_r=up(S(1,1)/rl+S(0,1)/rl**2),vertical_polar_covariant_tt_over_r2=up(S(0,2)/rl**2+S(1)/rl),
        max_modal=[up(max(row[j] for row in d)) for j in range(3)],
        scope='The analytic target uses fixed h=ri/R. The finite native field uses the actual returned height, total mean slope and total mean second, with both background mismatches included. Uniform length conversion by ri/native_work_radius registers its actual endpoint exactly at the same analytic cut; its ratio to h is separately reported. The mean height is aligned by a single vertical translation. Domain-wide native metric/curvature under this registration, horizontal frame, and convergence require separate audits.')
    a.out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result),flush=True)
if __name__=='__main__':main()
