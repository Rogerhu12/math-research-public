"""Continue the saved unresolved first-contact boxes with direct cofactor normals and simultaneous unit-vector intersections."""
import json,os,pathlib,time
from fractions import Fraction
from functools import lru_cache
import numpy as np
import r940_exclude_remote_double_normal_chords_of_the_actual_repaired_torus_using_both_tangent_planes_and_stationary_squared_distance as rem
from r940_resolve_the_saved_initial_double_normal_rectangles_of_the_repaired_torus_in_small_exact_blocks import descend,volume
from r940_bound_the_bishop_rotation_of_the_moving_spine_in_a_single_regular_spherical_chart import NorthBoundary
fc=rem.fc;ar=rem.ar;A=fc.A;mark=fc.mark;Q=rem.Q

def direct_normal(src,oc,rows,nx,nu):
    s,u=rows.T
    x,t,_=([ar.quant(l[s,k],h[s,k],q) for k in range(3)] for l,h,q in src.ranges(nx))
    cc,ss=rem.angles(nu,False)
    co=ar.quant(cc[u,0],cc[u,1],fc.Q);si=ar.quant(ss[u,0],ss[u,1],fc.Q)
    e=ar.normalized(ar.cross(t,[ar.I(1),ar.I(0),ar.I(0)]));f=ar.cross(t,e)
    tr=lambda zz:mark.transform(zz,oc%2,oc//2,False)
    N=tr(ar.add(ar.mul(e,co),ar.mul(f,si)));X=ar.add(tr(x),N)
    cf=src.c;C=[[cf[3*j+i]/4 for j in range(3)] for i in range(3)]
    for j,p in enumerate(src.centers):
        d=ar.sub(X,p);b=ar.mul(d,-ar.gauss(ar.ss(d)/(2*fc.w2))/fc.w2)
        z=cf[9+3*j:12+3*j]
        C=[[C[i][k]+z[i]*b[k] for k in range(3)] for i in range(3)]
    co=ar.cof(C);dec=sum(C[i][i] for i in range(3))
    dc=[[co[i][j]-C[j][i]+(dec if i==j else 0) for j in range(3)] for i in range(3)]
    dn=ar.mv(dc,N);W=ar.add(N,dn);sq=1+2*ar.dot(N,dn)+ar.ss(dn)
    # For wide boxes the noncancelling pointwise cofactor singular-value guard
    # is not required: the whole unit sphere is a valid fallback.
    ok=sq.l>0
    safe=ar.I(np.where(ok,sq.l,1),np.where(ok,sq.u,1)).sqrt()
    V=[v/safe for v in W]
    return rem.pack([ar.I(np.where(ok,np.maximum(-1,q.l),-1),np.where(ok,np.minimum(1,q.u),1)) for q in V])
def filter_pairs(src,nx,nu,a,b,Lu):
    ids=np.unique(np.r_[a,b]);C=rem.cloud(src,ids,nx,nu)
    oc=ids//(nx*nu);r=ids%(nx*nu);rows=np.column_stack((r//nu,r%nu))
    z=[direct_normal(src,k,rows[oc==k],nx,nu) for k in range(8) if np.any(oc==k)]
    lo=np.vstack([k[0] for k in z]);hi=np.vstack([k[1] for k in z])
    yl,yu=C[:2];idx=np.searchsorted(ids,a);jdx=np.searchsorted(ids,b);keep=np.zeros(len(a),bool)
    for k in range(0,len(a),48000):
        i=idx[k:k+48000];j=jdx[k:k+48000];dl=yl[i]-yu[j];du=yu[i]-yl[j]
        nlo=np.maximum(lo[i],-hi[j]);nhi=np.minimum(hi[i],-lo[j])
        take=np.zeros(len(i),bool)
        for sign in (-1,1):
            v=np.maximum(237*nlo,125*(dl if sign==1 else -du))
            w=np.minimum(237*nhi,125*(du if sign==1 else -dl))
            ok=(v<=w).all(1);idx0=np.flatnonzero(ok)
            if len(idx0):
                # After the interval intersection, surviving components have
                # magnitude <=237(Q+1), hence all integer sums fit signed 64 bits.
                L=v[idx0];H=w[idx0];mn=np.maximum(0,np.maximum(L,-H));mx=np.maximum(abs(L),abs(H))
                good=(np.sum(mn*mn,axis=1)<=(237*Q)**2)&(np.sum(mx*mx,axis=1)>=(237*Q)**2)
                take[idx0[good]]=True
        survivors=np.flatnonzero(take)
        if len(survivors):take[survivors]=rem.tests(i[survivors],j[survivors],C,C,Lu)
        keep[k:k+48000]=take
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
    part=int(os.environ['TIME_PART'])
    prior=np.load(next(pathlib.Path('.').rglob('first-remote-remaining-%d.npz'%part)))
    raw=prior['pairs'];work=[]
    for j,d,nx,nu,start,n in prior['metadata']:
        j,d,nx,nu,start,n=map(int,(j,d,nx,nu,start,n))
        a,b=raw[start:start+n].T
        for i in range(0,n,48000):work.append((j,d,nx,nu,a[i:i+48000],b[i:i+48000]))
    initial=sum((volume(nx,nu,a,b)/d for j,d,nx,nu,a,b in work),Fraction())
    initial_count=sum(len(g[4]) for g in work)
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
    assert closed+left==initial
    metadata=[];pairs=[];at=0
    for j,den,nx,nu,a,b in pending:
        pairs.append(np.column_stack((a,b)).astype(np.int32));metadata.append([j,den,nx,nu,at,len(a)]);at+=len(a)
    np.savez_compressed('cofactor-remaining-%d.npz'%part,metadata=np.asarray(metadata,dtype=np.int64).reshape(-1,6),
                        pairs=np.vstack(pairs) if pairs else np.empty((0,2),dtype=np.int32),history=np.asarray(history,dtype=np.int64))
    out=dict(part=part,previously_pending_boxes=initial_count,previously_pending_measure=str(initial),closed=str(closed),remaining=str(left),remaining_boxes=at,tests=sum(r[4] for r in history),elapsed=time.monotonic()-t0)
    with open('cofactor-remote-part-%d.json'%part,'w') as fp:json.dump(out,fp)
    print('RESULT '+json.dumps(out,separators=(',',':')))
if __name__=='__main__':main()
