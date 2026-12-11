"""A polynomial material movie with the exact signed endpoints of the twelve-step physical sphere."""
import json,sys
from pathlib import Path
import numpy as np
from flint import arb,ctx
from scipy.spatial.transform import Rotation

import r940_enclose_the_complete_quadratic_physical_time_path_between_the_two_freely_changed_spherical_endpoints_and_its_signed_material_marks as parent
angular=parent.angular;movie=parent.movie;core=movie.core;cert=angular.cert;mass=parent.mass;dy=parent.dy


def spatial_fields(st,old):
    first=st['chart'];end=first@st['rotation']+st['material_end']
    L=int(np.sqrt(len(first)))-1
    start=np.zeros_like(first);v=1/np.sqrt(3.0)
    start[1,2]=v;start[2,0]=-v;start[3,1]=-v
    model=core.joint.Model(6);model.centers=list(np.split(st['axes'],np.cumsum([2*k+1 for k in range(6)])))
    _,base,_=next(movie.rigid_seed(st['axes'],old['physical'][-1],first,model,[np.zeros(3)],st['rotation']))
    def fit_clock(t):
        return base(t)+t*st['material_end']+4*t*(1-t)*st['material_mid']
    count=9
    zz=np.cos((np.arange(count)+.5)*np.pi/count)
    yy=[]
    for x in zz:
        t=(1+x)/2;yy.append((fit_clock(t)-((1-t)*start+t*end))/(t*(1-t)))
    raw=np.array(yy);coef=np.polynomial.chebyshev.chebfit(zz,raw.reshape(count,-1),count-1).reshape(count,*end.shape)
    def clock(t):
        return (1-t)*start+t*end+t*(1-t)*np.einsum('i,ijk->jk',np.cos(np.arange(count)*np.arccos(2*t-1)),coef)
    assert np.max(abs(clock(0)-start))==0 and np.max(abs(clock(1)-end))==0
    difference=max(np.max(abs(fit_clock(t)-clock(t))) for t in np.linspace(0,1,513))
    return np.concatenate((start[None],end[None],coef)),clock,L,float(difference)


def all_frequencies(fields,L):
    count=len(fields)-2;degree=count+1
    limits=[3*degree,3*L,3*L];node=64
    assert max(limits)<node//2
    table=np.array([cert.table(L,v) for v in fields])
    # Each input scalar is the directed Arb value of a spatial jet rounded by mass.sm.
    denom=2*arb.pi()/node
    ts=[(1+(k*denom).cos())/2 for k in range(node)]
    weights=np.array([[mass.sm(1-t),mass.sm(t)]+[mass.sm(t*(1-t)*(j*k*denom).cos()) for j in range(count)] for k,t in enumerate(ts)])
    v=np.einsum('tr,rabv->tabv',weights,table,optimize=True)
    accumulated=np.einsum('tr,rabv->tabv',abs(weights),abs(table),optimize=True).max()
    assert np.max(abs(table))<15 and accumulated<60 and np.max(abs(v))<8
    # With at most 11 weight products, directed table inputs rounded to <2e-15,
    # and total absolute products <60, each result has absolute error <2e-13.
    A,B,C=np.split(v,3,axis=3)
    scalar=np.sum(A*np.cross(B,C),axis=3)
    true_error=6*(3*8.000001**2*2e-13+12*8**3*2.3e-16)
    assert true_error<2.5e-10 and np.max(abs(scalar))<400
    trig=np.array([complex(mass.sm((k*denom).cos()),mass.sm((k*denom).sin())) for k in range(node)])
    frequencies=[np.arange(-s,s+1) for s in limits]
    transforms=[trig[(-kk[:,None]*np.arange(node))%node]/node for kk in frequencies]
    a=np.einsum('ri,ijk->rjk',transforms[0],scalar,optimize=True)
    b=np.einsum('sj,rjk->rsk',transforms[1],a,optimize=True)
    co=np.einsum('uk,rsk->rsu',transforms[2],b,optimize=True)
    # Three normalized length-64 complex dot products and rounded twiddles cost
    # less than 3*64*16 machine unit roundoffs times the supremum 400.
    delta=5e-10
    assert true_error+3*64*16*1.12e-16*400<delta
    mag=abs(co)+delta
    moments=np.array([np.sum(mag*k.reshape(tuple(len(k) if i==j else 1 for i in range(3)))**2) for j,k in enumerate(frequencies)])*(1+2e-10)+1e-7
    return co,frequencies,delta,moments


def certify(co,ks,delta,moments,nt,n):
    def grid(count,half,k):
        angles=[2*arb.pi()*i/count for i in range(count)]
        q=np.array([complex(mass.sm(x.cos()),mass.sm(x.sin())) for x in angles])
        ids=np.arange(count//2+1) if half else np.arange(count)
        return q[(ids[:,None]*k[None])%count]
    C0,C1,C2=grid(nt,True,ks[0]),grid(2*n,True,ks[1]),grid(2*n,False,ks[2])
    err=delta*co.size+1e-7+(np.pi**2/8)*(4*moments[0]/nt**2+(moments[1]+moments[2])/n**2)*(1+2e-12)
    # Synthesis uses three unnormalized complex dot products. At each stage the
    # absolute sum is at most the Fourier coefficient l1 norm, up to roundoff.
    assert np.sum(abs(co))<10000 and 3*70*16*1.12e-16*10000<1e-7
    mini=1e50;address=None
    for start in range(0,len(C0),4):
        tmp=np.einsum('ik,kjl->ijl',C0[start:start+4],co,optimize=True)
        tmp=np.einsum('pj,ijl->ipl',C1,tmp,optimize=True)
        values=np.einsum('ql,ipl->ipq',C2,tmp,optimize=True).real
        p=np.unravel_index(np.argmin(values),values.shape)
        if values[p]<mini:mini=values[p];address=(start+p[0],p[1],p[2])
    return [nt,n,float(mini),float(err),float(mini-err),list(map(int,address))]


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=176
    st=np.load(next(root.rglob('both-physical-ends-interior-and-the-complete-material-path.npz')))
    old=np.load(next((root/'object').rglob('actual-material-map-and-surface-on-the-connected-two-integral-sphere.npz')))
    fields,clock,L,diff=spatial_fields(st,old)
    np.savez_compressed(out/'all-time-smooth-material-volume-map-with-the-two-strict-endpoints.npz',field=fields,axes=st['axes'])
    co,ks,d,m=all_frequencies(fields,L);records=[]
    for nt,n in cfg['levels']:
        rec=certify(co,ks,d,m,nt,n);records.append(rec)
        print('ALL MATERIAL TIMES AND SPHERICAL ANGLES',rec,'angular and temporal second derivative bounds',m,'old coefficient difference sampled',diff,flush=True)
        if rec[4]>0:break
    (out/'directed-all-time-spherical-coordinate-determinant.json').write_text(json.dumps(dict(degree=L,records=records,second=m.tolist(),difference=diff)))
    assert records[-1][4]>0
if __name__=='__main__':main()
