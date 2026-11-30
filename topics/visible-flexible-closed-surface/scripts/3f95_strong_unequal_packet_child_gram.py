"""Whole relative Gram of a literal clamped XYZ refinement of the unequal-pair family."""
import argparse,inspect,importlib.util,json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent
def load(n):
    s=importlib.util.spec_from_file_location(n,HERE/(n+'.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
N=load('3f95_strong_unequal_packet_geometry');G=load('3f95_strong_eight_child_correlated_gram')
F='69d46e4e2fed01107898f8d8c40547b06c911d81c83733b61d30fd2e83f97b41'
def inputs(files):
    if N.J.filehash(N.M.__file__)!=F:raise ValueError('fresh metric source')
    hs=[];groups=[];eps=Q(0);pairs=0
    for path in files:
        with np.load(path,allow_pickle=False) as z:
            if str(z['seed'])!=F or list(map(str,z['background']))!=hs:raise ValueError('different literal parent')
            c=z['C'];tx,ty=map(N.J.qs,(z['tx'],z['ty']));m=int(z['modes'])
            if c.dtype!=np.float64 or not np.isfinite(c).all() or abs(m)>12 or m<1 or c.shape!=(len(tx)-12,len(ty)-12,2*m+1,3):raise ValueError('unbound stored controls')
            if ty!=[-y for y in ty[::-1]] or not 0<=tx[0]<=tx[-1]<N.A or max(ty)>Q('.04'):raise ValueError('static join')
            c1=c[:,::-1]*[1.,-1.,1.];mismatch=np.argwhere(c!=c1);pairs+=len(mismatch)
            h=min(b-a for t in (tx,ty) for a,b in zip(t,t[1:]) if b>a)
            d=max((abs(Q.from_float(float(c[tuple(i)]))-Q.from_float(float(c1[tuple(i)]))) for i in mismatch),default=Q(0))
            eps+=60*(2*m+1)*d/h
            groups.append((c,m,tx,ty));hs.append(N.J.filehash(path))
    return hs,groups,eps,pairs
def run(o):
    if N.J.filehash(G.__file__)!='8daa3451b8917b2b2a87407de32cfe444d230a0c329931ac73edc74bee03384a':raise ValueError('whole interpolation source')
    ids,groups,eps,n=inputs(o.files);G.I=N.I;G.P=N.P;G.S=N.S;G.J=N.J;G.C=N.S.C;G.F=F
    G.inputs=lambda f:(ids,groups)
    def xx(x):
        if x<=N.FL:return [1.,0.,0.]
        if x>=N.END:return [0.,0.,0.]
        return [G.near(N.I(v),scale) for v,scale in zip(N.S.jets((x-N.FL)/N.L)[:3],(1,7,242))]
    G.xterms=xx
    # The inherited 1.571 suffix bound is valid separately for this real phase sequence.
    b=N.native()
    if b['amax']>Q('1.571') or b['a1']>=Q('5.39') or b['a2']>=169:raise ValueError('column budget')
    source=inspect.getsource(G.proof)
    for a,v in [("Q('.374')","ENDPOINT"),("Q('.108')","FLAT"),("3f95_strong_eight_fourth_order_remainder.cjs","3f95_strong_unequal_packet_fourth.cjs")]:
        if source.count(a)!=1:raise ValueError(('exact material hook',a))
        source=source.replace(a,v)
    ns=dict(vars(G),ENDPOINT=N.END,FLAT=N.FL);exec(compile(source,str(__file__),'exec'),ns);r=ns['proof'](o)
    oldv,oldu,lo=G.extras();dv,du=[list(map(Q.from_float,row)) for row in r['derivative_bounds']]
    if max(sum(dv)+sum(oldv)+Q('.01'),sum(du)+sum(oldu)+Q('.05'))>=Q('.3'):raise ValueError('radius transfer')
    up=Q(r['whole_upper'],r['units'])+(6*eps+eps**2)/lo
    r.pop('beats_bare_point')
    return dict(r,whole_upper=N.I(up).h,approx=float(up),literal_y_asymmetry=n,derivative_parity_upper=float(eps),consumer=N.J.filehash(__file__))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('files',type=Path,nargs='+');p.add_argument('--sub',type=int,default=1);p.add_argument('--phase',type=int,default=64);o=p.parse_args();print(json.dumps(run(o)),flush=True)
