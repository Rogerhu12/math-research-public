"""Certified endpoint and label transfer, followed by finite intrinsic-path and off-grid curvature tests."""
import json
import sys
from fractions import Fraction as F
from pathlib import Path

import numpy as np
from flint import arb, ctx
from scipy import sparse
from scipy.optimize import minimize
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree

import r939_change_the_true_offgrid_principal_bending_and_both_angular_and_radial_labels_of_the_complete_explicit_spindle_sphere as previous


def rational(x):
    return F.from_float(float(x))


def ar(x):
    x = F(x)
    return arb(x.numerator) / x.denominator


def directed(X, rows, weights, coefficient, plan):
    ctx.prec = 144
    bound = rational(X.pole) - rational(X.inner) * rational(X.S)
    delta = [arb(0), arb(0)]
    for raw, weight in zip(rows, weights):
        s,u,t,ws,wu,wt,ls,lu,nx,ny,nz,_ = map(rational, raw)
        assert abs(s) + ws <= bound and min(ws,wu,wt) > 0
        n = ar(nx*nx+ny*ny+nz*nz).sqrt()
        norm = n * ar(F(1,10)*F(4,5)**4*abs(rational(weight))*((ls*ws)**2+(lu*wu)**2))
        for j in (0,1):
            delta[j] += norm * ar(max(F(0),1-((j-t)/wt)**2)**4)
    # At t=1/2 the seven cubic clamped controls have weights 0,0,1/6,2/3,1/6,0,0.
    W=[F(0),F(0),F(1,6),F(2,3),F(1,6),F(0),F(0)]
    nr,na=plan['radial'],plan['angular']
    assert plan['temporal']==7 and coefficient.shape==(6,(nr+3)*na,2)
    c=np.vectorize(rational,otypes=[object])(coefficient).reshape(6,nr+3,na,2)
    c=np.concatenate((c,np.full((1,nr+3,na,2),F(0),dtype=object)))
    c-=sum((v*a for v,a in zip(W,c)),np.full(c.shape[1:],F(0),dtype=object))[None]
    k=[-bound]*4+[-bound+2*bound*F(i,nr) for i in range(1,nr)]+[bound]*4
    den=np.array([k[j+4]-k[j+1] for j in range(nr+2)],dtype=object)
    f=c[:,:,:,0];g=c[:,:,:,1]
    fs=max(abs(3*np.diff(f,axis=1)/den[None,:,None]).ravel())+F(15,8)/rational(.35)*max(abs(f.ravel()))
    gu=ar(na*max(abs(g-np.roll(g,1,axis=2)).ravel()))/(2*arb.pi())
    jac=(1-ar(fs))*(1-gu)
    assert ar(fs)<1 and gu<1 and jac>ar(F(94,100))
    # Conservative directed decimals in the corrected 474949 result.
    old0=ar(F('7.126511247'));old1=ar(F('8.446609430'))
    D0=old0+2*delta[0];D1=old1-2*delta[1];move=ar(F('2.288903164'))
    assert D0<ar(F('7.127098')) and (D1-D0)/2>ar(F('.65903')) and move-ar(F(3,10))*D0>0
    return dict(endpoint_displacement=list(map(str,delta)),radial_slope=str(ar(fs)),
                angular_slope=str(gu),min_det=str(jac),upper_initial_D=str(D0),lower_final_D=str(D1),
                lower_Hausdorff=str((D1-D0)/2),lower_material=str(move),margin=str(move-ar(F(3,10))*D0))


def read(X,rows,weights,t,s,u):
    s=np.atleast_1d(s);u=np.atleast_1d(u)
    pieces=[]
    for start in range(0,len(s),1536):
        a=s[start:start+1536];b=u[start:start+1536]
        j=previous.shape.paired(X,float(t),a,b)
        pieces.append(previous.shape.apply(j,float(t),a,b,rows,weights))
    return np.concatenate(pieces,axis=1)


def make_graph(X,nr,na):
    # Both poles are single nodes. Each of their incident radial paths has its own meridian angle.
    lat=np.linspace(-X.pole,X.pole,nr+2)[1:-1]
    ang=(np.arange(na)+.413)*(2*np.pi/na)
    s=np.r_[np.repeat(lat,na),-X.pole,X.pole]
    u=np.r_[np.tile(ang,nr),0.,0.]
    block=np.arange(nr*na).reshape(nr,na)
    src=[];dst=[];az0=[];azd=[]
    for dr,du in [(0,1),(1,0),(1,1),(1,-1),(2,1),(2,-1),(1,2),(1,-2)]:
        a=block[:nr-dr].ravel()
        b=np.roll(block[dr:],-du,axis=1).ravel()
        src.extend(a);dst.extend(b);az0.extend(u[a]);azd.extend(np.full(len(a),du*2*np.pi/na))
    for pole,ids in [(nr*na,block[0]),(nr*na+1,block[-1])]:
        src.extend(np.full(na,pole));dst.extend(ids);az0.extend(u[ids]);azd.extend(np.zeros(na))
    src,dst=np.array(src),np.array(dst)
    return s,u,src,dst,np.array(az0),np.array(azd)


def one_graph(X,rows,weights,t,g,r,B,margins):
    s,u,i,j,au,du=g
    ds=s[j]-s[i];total=np.zeros(len(ds))
    for x,w in zip(*np.polynomial.legendre.leggauss(3)):
        p=(x+1)/2
        D=read(X,rows,weights,t,s[i]+p*ds,au+p*du)
        total+=w/2*np.linalg.norm(D[1]*ds[:,None]+D[2]*du[:,None],axis=1)
    graph=sparse.csr_matrix((np.tile(total,2),(np.r_[i,j],np.r_[j,i])),shape=(len(s),len(s)))
    J=read(X,rows,weights,t,s[:-2],u[:-2])
    P=np.concatenate([J[0],X.pole_data(t)[0]])
    close=cKDTree(P).query_pairs(2*r+max(margins),output_type='ndarray')
    chord=np.linalg.norm(P[close[:,1]]-P[close[:,0]],axis=1)
    lstar=(2*np.pi-2*np.arcsin(B*r))/B
    length=np.empty(len(close))
    for first in range(0,len(s),72):
        ids=np.flatnonzero((close[:,0]>=first)&(close[:,0]<first+72))
        if not len(ids):continue
        indices=np.unique(close[ids,0])
        D=dijkstra(graph,indices=indices,directed=False)
        length[ids]=D[np.searchsorted(indices,close[ids,0]),close[ids,1]]
    result=[]
    for margin in margins:
        active=np.flatnonzero(chord<=2*r+margin)
        ix=active[np.argmax(length[active])]
        result.append(dict(inflation=margin,pairs=int(len(active)),
                           difficult=int(np.sum(length[active]>lstar)),max_path=float(length[ix]),
                           chord=float(chord[ix]),nodes=close[ix].tolist()))
    a=np.max(abs(previous.shape.principal(J)[0]),axis=1)
    q=np.argsort(a)[-20:][::-1]
    return dict(t=float(t),max_k=float(a[q[0]]),lstar=float(lstar),sweeps=result),[
         (float(a[k]),float(t),float(s[k]),float(u[k])) for k in q]


def refine(X,rows,weights,seeds,n):
    selected=[]
    for k,t,s,u in sorted(seeds,reverse=True):
        if any(((t-x[1])/.13)**2+((s-x[2])/.26)**2+
               2*(1-np.cos(u-x[3]))/.49**2<1 for x in selected):continue
        selected.append((k,t,s,u))
        if len(selected)>=n:break
    results=[]
    for k,t,s,u in selected:
        def objective(z):
            j=read(X,rows,weights,z[0],np.array([z[1]]),np.array([z[2]]))
            return -float(abs(previous.shape.principal(j)[0]).max())
        bounds=[(max(0.,t-.115),min(1.,t+.115)),
                (max(-X.pole+.02,s-.30),min(X.pole-.02,s+.30)),(u-.35,u+.35)]
        ans=minimize(objective,[t,s,u],method='Powell',bounds=bounds,
                     options=dict(maxfev=125,xtol=.0002,ftol=2e-8))
        if -ans.fun>k:kf,st=-float(ans.fun),ans.x.tolist()
        else:kf,st=k,[t,s,u]
        results.append(dict(initial=k,initial_point=[t,s,u],achieved=kf,point=st,evaluations=int(ans.nfev)))
    return results


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2])
    previous.mod.native.fit.f.wide.setup(.048)
    X=previous.shape.base.Movie.load(Path('input/movie-0.npz'))
    with np.load('repaired/normal-fields.npz') as z:
        rows,weights=z['rows'],z['coefficients']
    with np.load('repaired/used-labels.npz') as z:
        coeff=z['coefficients']
    report=dict(parent=cfg['source_run'],certificate=directed(X,rows,weights,coeff,cfg['label_plan']),frames=[])
    def save():
        (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    save();print('END_AND_LABEL',json.dumps(report['certificate']),flush=True)
    grid=make_graph(X,cfg['rings'],cfg['angles'])
    seeds=[]
    times=np.r_[0.,(np.arange(cfg['interior_times'])+.397)/cfg['interior_times'],1.]
    for t in times:
        rec,more=one_graph(X,rows,weights,float(t),grid,cfg['target_reach'],
                           cfg['assumed_B'],cfg['spatial_inflations'])
        report['frames'].append(rec);seeds.extend(more)
        save();print('NEAR_GRAPH',json.dumps(rec),flush=True)
    report['extrema']=refine(X,rows,weights,seeds,cfg['extrema'])
    save();print('REFINED_EXTREMA',json.dumps(report['extrema']),flush=True)


if __name__=='__main__':
    main()
