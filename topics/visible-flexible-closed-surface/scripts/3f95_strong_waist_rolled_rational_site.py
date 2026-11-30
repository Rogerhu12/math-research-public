"""Directed full-matrix point witness beyond the transition at a rational material angle."""
from pathlib import Path
from fractions import Fraction as Q
import argparse,importlib.util,json,hashlib
import numpy as np

def load(name):
    sp=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'));m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m

C=load('3f95_strong_waist_rolled_child_gram')
M,B,I,QI=C.M,C.B,C.M.I,C.M.rat

def trig(turn,cos=False):
    r=(turn+(Q(1,4) if cos else 0))%1
    sign=1 if r<=Q(1,2) else -1
    x=min(r%Q(1,2),Q(1,2)-r%Q(1,2))
    return M.S.D.small_trig(2*M.E.PI*QI(x))*sign

def run(path,v,turn,upper,arc):
    with np.load(path,allow_pickle=False) as f:
        c,ks,n=f['c'],f['ks'],int(f['spans'])
        assert str(f['physics'])==M.E.expected and str(f['target'])=='R395-original-angular-mean-and-original-inner-marks'
        assert str(f['radial'])=='clamped-two-bands' and int(f['equator_multiplicity'])==3
    assert np.isfinite(c).all() and c.dtype==np.float64 and n%2==0 and np.array_equal(ks,np.arange(1,len(ks)+1))
    band=B.Band(c.reshape(2,n+1,1+2*len(ks),3)[0],n,ks,B.NativeArc(True,arc))
    ct,st=trig(3*turn,True),trig(3*turn)
    co,sn=trig(turn,True),trig(turn)
    root=M.S.F.Bound();p,native=M.T.radial_root([(v,v)],'outer',root,v<=M.S.d)
    assert native[0].l>QI(M.T.outside).h
    pp=p.l.item();cap=Q(706,1000)<=v<=Q(906,1000)
    V,U=M.native_strain(p,native,'outer',v<=Q(21,100),cap,ct,st)
    val,d,_=band.factors('outer',upper,(v,v),native,True)
    cs=[trig(int(k)*turn,True) for k in ks];ss=[trig(int(k)*turn) for k in ks]
    table=lambda vals:B.T.stack(vals)[:,None]
    az=table([I(1)]+cs+ss);daz=table([I(0)]+[-int(k)*x for k,x in zip(ks,ss)]+[int(k)*x for k,x in zip(ks,cs)])
    def vec(mat,phi):
        x,y,z=B.T.series(mat,phi)
        return [co*x+sn*y,-sn*x+co*y,z if upper else -z]
    err,g=M.correlated(native,M.T.add(V,vec(d,az)),M.T.add(U,vec(val,daz)))
    e,f,z=err[0]/g[0],err[1]/(g[0]*g[1]).sqrt(),err[2]/g[1]
    mid=lambda x:(x.l.item()+x.h.item())/2
    vecs,dirs=np.linalg.eigh([[mid(e),mid(f)],[mid(f),mid(z)]])
    a,b=[Q(float(w)) for w in dirs[:,np.argmax(abs(vecs))]]
    value=(QI(a*a)*e+QI(2*a*b)*f+QI(b*b)*z)/QI(a*a+b*b)
    return dict(archive=C.digest(path),field=hashlib.sha256(c.tobytes()).hexdigest(),source=C.digest(__file__),
                v=str(v),turn=str(turn),upper=upper,arc=arc,ray=[str(a),str(b)],signed=[value.l.item(),value.h.item()],lower=M.pos(value).item())
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('field');p.add_argument('--v',default='2451/2500')
    p.add_argument('--turn',default='-1/90');p.add_argument('--upper',action='store_true')
    p.add_argument('--arc',type=int,default=262144);o=p.parse_args()
    print(json.dumps(run(o.field,Q(o.v),Q(o.turn),o.upper,o.arc)),flush=True)
