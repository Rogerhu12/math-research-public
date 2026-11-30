"""Directed Rayleigh point on the upper outer equator-side wall of a rolled R395 child."""
from fractions import Fraction as Q
import argparse,hashlib,importlib.util,json
from pathlib import Path
import numpy as np

def load(n):
    s=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
X=load('3f95_strong_waist_rolled_child_gram')
B,M=X.B,X.M
I,rat=M.I,M.rat
def measure(path,v,arc):
    with np.load(path,allow_pickle=False) as f:
        c=f['c'];ks=f['ks'];n=int(f['spans'])
        assert str(f['physics'])==M.E.expected and str(f['target'])=='R395-original-angular-mean-and-original-inner-marks'
        assert str(f['radial'])=='clamped-two-bands' and int(f['equator_multiplicity'])==3
    raw=c.reshape(2,n+1,1+2*len(ks),3)
    assert np.array_equal(ks,np.arange(1,len(ks)+1)) and c.dtype==np.float64 and np.isfinite(c).all()
    field=B.Band(raw[0],n,ks,B.NativeArc(True,arc))
    root=M.S.F.Bound()
    p,native=M.T.radial_root([(v,v)],'outer',root,False)
    if np.min(native[0].l)<=float(M.T.outside):raise ValueError('point must be beyond the rolled transition')
    V,U=M.native_strain(p,native,'outer',False,False,I(1),I(0))
    val,d,_=field.factors('outer',True,(v,v),native,True)
    az=I(np.r_[1,np.ones(len(ks)),np.zeros(len(ks))][:,None])
    daz=I(np.r_[0,np.zeros(len(ks)),ks][:,None])
    pv=B.T.series(d,az);pu=B.T.series(val,daz)
    err,g=M.correlated(native,M.T.add(V,pv),M.T.add(U,pu))
    e,f,z=err[0]/g[0],err[1]/(g[0]*g[1]).sqrt(),err[2]/g[1]
    # Each signed dyadic direction below is a legitimate Rayleigh witness
    # for the 2-by-2 normalized Gram. Its choice need not be certified optimal.
    mid=np.array([[np.asarray(e.l+e.h).item()/2,np.asarray(f.l+f.h).item()/2],
                  [np.asarray(f.l+f.h).item()/2,np.asarray(z.l+z.h).item()/2]])
    vals,dirs=np.linalg.eigh(mid)
    d0,d1=[Q(float(x)) for x in dirs[:,np.argmax(abs(vals))]]
    q=(rat(d0*d0)*e+rat(2*d0*d1)*f+rat(d1*d1)*z)/rat(d0*d0+d1*d1)
    return dict(archive=X.digest(path),field=hashlib.sha256(c.tobytes()).hexdigest(),outer_native_v=str(v),material_angle_turn=0,
                phase=0,upper=True,arc=arc,direction=[str(d0),str(d1)],signed=[float(q.l.item()),float(q.h.item())],
                spectral_lower=float(M.pos(q).item()))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('child');p.add_argument('--v',default='9933/10000');p.add_argument('--arc',type=int,default=262144)
    a=p.parse_args();print(json.dumps(measure(a.child,Q(a.v),a.arc)),flush=True)
