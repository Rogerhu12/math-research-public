"""Change the preceding physical matrix itself and the marked material map on one held comparison tensor."""
from pathlib import Path
from fractions import Fraction as F
import json
import numpy as np
from scipy.optimize import linprog
from flint import ctx
import transition_laws as fields

previous=fields.previous
source=previous.source
parent=fields.parent
RUN=48950937552
HASH='7b80a0e48f6d5f2233dc203c8bc0accc4b0aec1469dc5a4dbd183ba88b051621'
OUT='released_physical_tensor_before_the_old_positive_matrix_and_the_full_disjoint_material_transitions.json'
PAR='accepted_or_tested_released_positive_triangles_and_fixed_mark_transition_fields_of_the_actual_two_ridge_surface.npz'
H=np.eye(3)
BASIS=[]
for i,j in ((0,0),(1,1),(2,2),(0,1),(0,2),(1,2)):
    A=np.zeros((3,3));A[i,j]=A[j,i]=1.;BASIS.append(A)
BASIS=np.asarray(BASIS)


def preframe(a,q,t,L):
    return a.frame(q,t)@np.linalg.inv(L)


def harmonic(T,L,W,shape):
    h=parent.PeriodicForms((T@L).reshape(*shape,2,3))
    val=np.linalg.eigvalsh(W@h.H@W.T)
    return np.log(val[-1]),float(h.area),h.H.ravel().tolist()


def contact(a,q,t,L,C,rad,allow):
    W=np.linalg.inv(np.linalg.cholesky(a.target(q)));T=a.frame(q,t);G=T@T.swapaxes(1,2)
    e,V=np.linalg.eigh((W@T)@(W@T).swapaxes(1,2))
    fid=np.unique(np.r_[np.argsort(e[:,0])[:280],np.argsort(-e[:,1])[:280],
        np.argmin(np.linalg.norm((q[:,None]-C+.5)%1-.5,axis=2),axis=0)])
    W=W[fid];T=T[fid];G=G[fid];q=q[fid];V=V[fid];e=e[fid]
    step=2.**-18;dG=[]
    for axis in np.eye(2):
        A=a.frame((q+step*axis)%1,t);B=a.frame((q-step*axis)%1,t)
        dG.append((A@A.swapaxes(1,2)-B@B.swapaxes(1,2))/(2*step))
    rows=[];prices=[];X=T@np.linalg.inv(L)
    for k,sg in ((0,-1),(1,1)):
        v=np.einsum('pi,pij->pj',V[:,:,k],W);raw=np.einsum('pi,pij->pj',v,X);gv=np.einsum('pi,pij->pj',v,G)
        move=np.stack([np.einsum('pi,pij,pj->p',v,d,v) for d in dG],axis=1)
        mat=np.zeros((len(q),len(C),3,2))
        for j,(c,r0,b) in enumerate(zip(C,rad,allow)):
            r=r0/4096;z=(q-c+.5)%1-.5;sel=np.flatnonzero(np.sum(z*z,axis=1)<r*r)
            if not len(sel):continue
            fv,D=fields.local(z[sel],r,b);df=D@v[sel,:,None]
            mat[sel,j]=2*df*gv[sel,None,:]+fv[:,:,None]*move[sel,None,:]
        rows.append(sg*np.column_stack([mat.reshape(len(q),-1),source.coeff(raw)]))
        prices.append(sg*(e[:,k]-1))
    return np.vstack(rows),np.concatenate(prices)


def fit(A,p,P,n,allow,mtrust,ptrust,hrow):
    m=6*n
    # The last two variables are the guaranteed squared singular-value floor and the complete peak.
    B=np.c_[A[:,:m],-A[:,:m],A[:,m:],np.zeros(len(A)),-np.ones(len(A))]
    rows=list(B);rhs=list(-p);maxeig=1.3
    for j in range(n):
        w=np.array([1.,1.,1.,1.,2.,2.]);a=np.zeros(2*m+8)
        a[6*j:6*j+6]=w;a[m+6*j:m+6*j+6]=w;rows.append(a);rhs.append(.25)
    if hrow is not None:
        a=np.zeros(2*m+8);a[2*m:2*m+6]=hrow;rows.append(a);rhs.append(0.)
    bounds=[]
    for b in allow:bounds.extend([(0.,mtrust)]*4+[(0.,mtrust if b else 0.)]*2)
    bounds=bounds+bounds+[(-ptrust,ptrust)]*6+[(1.,maxeig),(0.,3.)]
    obj=np.r_[np.full(2*m,1.e-9),np.zeros(7),1.]
    def cut(v,sg):
        # l I <= P+dP <= (2l-1) I
        a=np.r_[np.zeros(2*m),sg*source.coeff(v),(-2. if sg>0 else 1.),0.]
        rows.append(a);rhs.append((-1. if sg>0 else 0.)-sg*(v@P@v))
    for v in H:cut(v,1);cut(v,-1)
    for k in range(24):
        opt=linprog(obj,A_ub=rows,b_ub=rhs,bounds=bounds,method='highs')
        if not opt.success:raise ArithmeticError(opt.message)
        u=opt.x;dP=np.tensordot(u[2*m:2*m+6],BASIS,axes=1);ev,V=np.linalg.eigh(P+dP)
        if ev[0]>=u[-2]-1.e-8 and ev[-1]<=2*u[-2]-1+1.e-8:break
        cut(V[:,0],-1);cut(V[:,-1],1)
    return u[:m]-u[m:2*m],dP,float(opt.fun)


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);ctx.prec=190
    past=json.loads((p/fields.OUT).read_text());a=previous.World(p)
    if not past['finished'] or past['selected'] is not None or past['source']!=fields.RUN or past['sha256']!=fields.HASH:raise ValueError('different complete transition comparison')
    with np.load(p/fields.PAR,allow_pickle=False) as z:
        if int(z['source'])!=fields.RUN or int(z['unit'])!=fields.UNIT:raise ValueError('incorrect recovered material basis')
        C=z['centers'].copy();rad=z['radii4096'].copy();allow=z['allow_translation'].copy()
    source_radii=a.mt
    if not np.all(np.diff(source_radii)>0) or source_radii[0]!=0 or source_radii[-1]!=1:raise ValueError('different actual matrix clock')
    n=len(C);site=parent.core.parent.points;worst=np.asarray(past['worst'])[:,:,1:].reshape(-1,2)
    angle=2*np.pi*np.arange(35)/35;circle=np.c_[np.cos(angle),np.sin(angle)]
    rings=np.vstack([(c+r/4096*v*circle)%1 for c,r in zip(C,rad) for v in (.12,.36,.58,.76,.91,.985)])
    q=np.unique(np.vstack([site((59,67),.271),site((73,79),.523),site((67,71),.817),site((43,53),.359),C,worst,rings]),axis=0)
    shape=(31,35);qh=site(shape,.611);Wstar=np.linalg.inv(np.linalg.cholesky(np.asarray(a.d['reference_area_periods'][1:]).reshape(2,2)))
    modes=[(.006,.017,False),(.017,.04,False),(.012,.035,True),(.032,.065,True)]
    # The identity candidate reproduces all old matrix controls bit-for-bit.
    tests=[(None,0)]+[(k,f) for k in range(len(modes)) for f in (1.,.5,.125,.03125)]
    tri=[];ctl=[];proof=[];models=[]
    for step,t in enumerate(a.mt):
        L=a.M[step]/source.UNIT;P=L@L.T;c0=np.zeros(6*n);d0=np.zeros((3,3))
        dirs=[];e=[]
        if t>.66:
            A,cost=contact(a,q,t,L,C,rad,allow);pre=preframe(a,qh,t,L);central=[]
            h=2.**-16
            for B in BASIS:
                u=harmonic(pre,np.linalg.cholesky(P+h*B),Wstar,shape)[0]
                v=harmonic(pre,np.linalg.cholesky(P-h*B),Wstar,shape)[0]
                central.append((u-v)/(2*h))
            for mtrust,ptrust,w in modes:
                mat,dP,f=fit(A,cost,P,n,allow,mtrust,ptrust,central if w else None);dirs.append((mat,dP));e.append(f)
        else:dirs=[(c0,d0)]*len(modes)
        tr=[];ww=[];cert=[]
        for k,frac in tests:
            if k is None or t<=.66:
                Z=a.M[step].copy();u=np.zeros(6*n,dtype=np.int64)
                cert.append(None)  # This exact integer control already has the retained parent's rational window.
            else:
                m,dP=dirs[k];Z,z=source.realize(P+frac*dP);cert.append(z)
                u=np.trunc(fields.UNIT*frac*m).astype(np.int64)
            tr.append(Z);ww.append(u.reshape(n,3,2))
        tri.append(tr);ctl.append(ww);proof.append(cert);models.append(e)
    tri=np.asarray(tri,dtype=np.int64).swapaxes(0,1);ctl=np.asarray(ctl,dtype=np.int64).swapaxes(0,1)
    if not np.array_equal(tri[0],a.M) or not np.array_equal(tri[:,0],np.repeat(a.M[0][None],len(tests),axis=0)):raise ValueError('lost actual starting tensor or complete identity baseline')
    if np.any(ctl[:,:,:,2][:,:,~allow]) or np.max(np.sum(abs(ctl[:,:,:,:2]),axis=(3,4))+2*np.sum(abs(ctl[:,:,:,2]),axis=3))>=fields.UNIT:raise ValueError('failed whole registered material map')
    _,_,end=a.endpoint_budget()
    ends=[source.terminal(a.K,a.den,a.cap,a.chart,a.guards,a.A[-1],a.first[-1],a.second[-1],z[-1],end) for z in tri]
    np.savez_compressed(o/PAR,source=RUN,sha256=HASH,nodes=a.mt,triangles=tri,material=ctl,centers=C,radii4096=rad,translation=allow,unit_material=fields.UNIT,unit_world=source.UNIT)
    D=dict(finished=False,source=RUN,zip=HASH,old_choice=previous.CHOICE,target=a.d['static_reference'],radius=a.d['radius'],diameter=a.ep['D_rational'],end=ends,cone_windows=proof,training=models)
    def save():(o/OUT).write_text(json.dumps(D))
    save();qf=np.unique(np.vstack([q,site((79,83),.393),site((61,73),.537),*(g['q'] for g in a.guards)]),axis=0)
    W=np.linalg.inv(np.linalg.cholesky(a.target(qf)));R=tri/source.UNIT;mats=R@R.swapaxes(-1,-2);shape=(41,43);qh=site(shape,.511)
    ts=np.unique(np.r_[a.tk,a.mt,a.st,a.ft,(a.tk[1:]+a.tk[:-1])/2,(np.arange(173)+.423)/173,(np.arange(151)+.649)/151,(np.arange(139)+.271)/139])
    lo=np.full(len(tests),np.inf);hi=-lo.copy();where=np.zeros((len(tests),2,3));hist=[[] for z in tests]
    for h,t in enumerate(ts):
        i,z=parent.at(t,a.mt);P=(1-z)*mats[:,i]+z*mats[:,i+1];Ls=np.linalg.cholesky(P)
        T=a.frame(qf,t);raw=T@np.linalg.inv(Ls[0]);hh=preframe(a,qh,t,Ls[0]) if t in a.mt else None
        for j in range(len(tests)):
            m=((1-z)*ctl[j,i]+z*ctl[j,i+1])/fields.UNIT;x,J,ix=fields.warp(qf,C,rad,allow,m)
            updated=raw.copy()
            if np.any(ix):updated[ix]=J[ix]@preframe(a,x[ix],t,Ls[0])
            lower,upper=previous.metric(W,updated@Ls[j]);l=np.argmin(lower);u=np.argmax(upper)
            if lower[l]<lo[j]:lo[j]=lower[l];where[j,0]=[t,*qf[l]]
            if upper[u]>hi[j]:hi[j]=upper[u];where[j,1]=[t,*qf[u]]
            if hh is not None:hist[j].append([float(t),*harmonic(hh,Ls[j],Wstar,shape)])
        if (h+1)%125==0:D.update(priced=h+1,lower=lo.tolist(),upper=hi.tolist());save()
    peaks=np.maximum(1-lo,hi-1);valid=[j for j in range(1,len(tests)) if ends[j]['valid'] and np.any(tri[j]!=tri[0]) and peaks[j]<peaks[0]-1.e-8]
    pick=min(valid,key=lambda j:peaks[j],default=None)
    D.update(finished=True,selected=pick,grid=[len(ts),len(qf)],lower=lo.tolist(),upper=hi.tolist(),worst=where.tolist(),intrinsic=hist);save()
    print('released preceding physical matrices on the entire two-ridge torus',pick,D['grid'],lo,hi,flush=True)
    for j in ([0,pick] if pick is not None else [0]):print('real selected matrix and material window',j,ends[j],where[j],max(v[1] for v in hist[j]),flush=True)


if __name__=='__main__':main()
