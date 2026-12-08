"""Exclude first contact at r=.948 in the complete time/foot/foot domain.
Local curvature control is supplied by the independent full focal certificate."""
import json,os,pathlib,time
from fractions import Fraction
from functools import lru_cache
import numpy as np
import r940_exclude_remote_double_normal_chords_of_the_actual_repaired_torus_using_both_tangent_planes_and_stationary_squared_distance as rem
from r940_resolve_the_saved_initial_double_normal_rectangles_of_the_repaired_torus_in_small_exact_blocks import descend,volume
from r940_bound_the_bishop_rotation_of_the_moving_spine_in_a_single_regular_spherical_chart import NorthBoundary
fc=rem.fc;ar=rem.ar;A=fc.A;mark=fc.mark;Q=rem.Q

def actual_cloud(src,ids,nx,nu):
    C=rem.cloud(src,ids,nx,nu)
    yl,yu,tl,tu,el,eu,*rest=C
    T=[ar.quant(tl[:,j],tu[:,j],Q) for j in range(3)]
    E=[ar.quant(el[:,j],eu[:,j],Q) for j in range(3)]
    # T x E = -n before the octant's orthogonal symmetry. Every swap and
    # quarter-turn has determinant -1. The ambient deformation is direct.
    W=ar.cross(T,E);norm=ar.ss(W).sqrt()
    ok=norm.l>0;safe=ar.I(np.where(ok,norm.l,1),np.where(ok,norm.u,1))
    octant=ids//(nx*nu);sign=(-1.)**(1+octant%2+octant//2)
    wn=[]
    for v in W:
        e=(v/safe)*sign
        wn.append(ar.I(np.where(ok,np.maximum(-1,e.l),-1),np.where(ok,np.minimum(1,e.u),1)))
    return C,rem.pack(wn)
def filter_pairs(src,nx,nu,a,b,Lu):
    ids=np.unique(np.r_[a,b])
    C,N=actual_cloud(src,ids,nx,nu);idx=np.searchsorted(ids,a);jdx=np.searchsorted(ids,b)
    lo,hi=N;yl,yu=C[:2];keep=np.zeros(len(a),bool)
    for k in range(0,len(a),48000):
        i=idx[k:k+48000];j=jdx[k:k+48000];dl=yl[i]-yu[j];du=yu[i]-yl[j]
        span=np.maximum(abs(dl),abs(du))
        active=(span*span).sum(1)>=(1896*Q//1000)**2
        active&=((lo[i]+lo[j]<=0)&(hi[i]+hi[j]>=0)).all(1)
        l=lo[i]-hi[j];u=hi[i]-lo[j]
        plus=((250*dl+237*l<=0)&(250*du+237*u>=0)).all(1)
        minus=((250*dl-237*u<=0)&(250*du-237*l>=0)).all(1)
        active&=plus|minus
        survivors=np.flatnonzero(active)
        if len(survivors):
            active[survivors]=rem.tests(i[survivors],j[survivors],C,C,Lu)
        keep[k:k+48000]=active
    return keep

def main():
    t0=time.monotonic();budget=float(os.environ.get('BUDGET','1320'))
    data=np.load(next(pathlib.Path('.').rglob('geometry-only-repaired-whole-torus.npz')))
    coeff=data['parent'];blend=mark.r(data['blend']);sc=[mark.r(x) for x in data['scale']]
    P=fc.pa.bsh.prep(384,12288);model=mark.mov.PeriodicMovie([fc.pa.RegularOracle(P,0.,0.,6)],24,12,P[3])
    @lru_cache(8)
    def enclosure(j,den):
        n=2048 if den<=64 else 4096
        q=fc.Enclosure(j,j+1,den,n,coeff,blend,sc,model,boundary_type=NorthBoundary)
        x=mark.bx(j,j+1,den);cc=fc.geom.polynomial(model,coeff,x);f=1-blend*(1-x)**2
        aa=fc.geom.ambient([c*f for c in cc[:39]])
        if not mark.r(q.scale.u)*A(aa[1][1])/mark.Q<A(3)/2:raise ArithmeticError('need narrower world slope bracket')
        return q,mark.proof.endpoints(q.b.L,Q)
    part=int(os.environ['TIME_PART']);a,b=np.triu_indices(8*4*8)
    work=[(j,32,4,8,a,b) for j in range(4*part,4*part+4)]
    pending=[];history=[];closed=Fraction()
    while work and time.monotonic()-t0<budget:
        j,den,nx,nu,a,b=work.pop()
        try:
            src,Lu=enclosure(j,den);good=filter_pairs(src,nx,nu,a,b,Lu)
        except ArithmeticError:
            if den<2048:work.extend((2*j+c,2*den,nx,nu,a,b) for c in (0,1))
            else:pending.append((j,den,nx,nu,a,b))
            continue
        before=volume(nx,nu,a,b);count=len(a);a=a[good];b=b[good]
        closed+=(before-volume(nx,nu,a,b))/den;history.append([j,den,nx,nu,count,len(a)])
        if not len(a):continue
        if nx>=min(512,max(32,den)):
            if den<2048:work.extend((2*j+c,2*den,nx,nu,a,b) for c in (0,1))
            else:pending.append((j,den,nx,nu,a,b))
        else:
            for k in range(0,len(a),42000):
                aa,bb=descend(a[k:k+42000],b[k:k+42000],nx,nu)
                work.append((j,den,2*nx,2*nu,aa,bb))
    pending+=work
    left=sum((volume(nx,nu,a,b)/den for j,den,nx,nu,a,b in pending),Fraction())
    assert closed+left==Fraction(1,8)
    metadata=[];pairs=[];at=0
    for j,den,nx,nu,a,b in pending:
        pairs.append(np.column_stack((a,b)).astype(np.int32));metadata.append([j,den,nx,nu,at,len(a)]);at+=len(a)
    np.savez_compressed('first-remote-remaining-%d.npz'%part,metadata=np.asarray(metadata,dtype=np.int64).reshape(-1,6),
                        pairs=np.vstack(pairs) if pairs else np.empty((0,2),dtype=np.int32),history=np.asarray(history,dtype=np.int64))
    out=dict(part=part,closed=str(closed),remaining=str(left),remaining_boxes=at,tests=sum(r[4] for r in history),elapsed=time.monotonic()-t0)
    with open('first-remote-part-%d.json'%part,'w') as fp:json.dump(out,fp)
    print('RESULT '+json.dumps(out,separators=(',',':')))
if __name__=='__main__':main()
