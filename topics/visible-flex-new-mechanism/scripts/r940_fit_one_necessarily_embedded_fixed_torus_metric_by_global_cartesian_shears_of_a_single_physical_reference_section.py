"""Change one embedded comparison surface by globally invertible Cartesian shears and exact area normalization."""
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack
from affine_conformal_rows import Basis,SH,DEN,rational_jets,coordinates,time_row,mix,points
from selected_embedded_reference import load_world,material,bank,costs,old_reference
from embedded_affine_candidate import eigs
from pathlib import Path
from constant_area_parallel_repair import report

NS=9
CD=2**32
WIDTH=4

def spatial(K,ts,g,rec,q,A):
    t=float(rec['time']);i=int(rec['section'])
    if ts[i]!=t:raise ArithmeticError('actual fixed material section')
    y,J=material(q,t,g);S=K[i]/DEN
    j,beta=time_row(g['maps']['knots'],t)
    b=beta@(g['maps']['centers'][j:j+2]/int(g['maps']['denominator']))
    ZA=rational_jets(A.jets(S),b);area0=np.linalg.norm(np.cross(ZA[:,1],ZA[:,2]),axis=1).mean()
    # Build the reference from the raw true transformed world. Intermediate
    # quadrature scales do not enter any shear argument.
    M=rec['physical_tensor'].astype(float)/int(rec['denominator'])
    L=np.linalg.cholesky(M)
    Z=rational_jets(Basis(y,*SH,1).jets(S),b)
    sample=(Z[:,0]@L,J@(Z[:,1:3]@L));area=(ZA[:,0]@L,ZA[:,1:3]@L)
    return sample,area,g['astar'],area0

def info(pair):
    _,T=pair;v=np.cross(T[:,0],T[:,1]);dens=np.linalg.norm(v,axis=1);return dens,v/dens[:,None]

def advance(pair,k,coeff):
    x,T=pair;axes=[j for j in range(3) if j!=k];B=Basis((x[:,axes]/WIDTH)%1.,NS,NS,1)
    w=B.jets(coeff.astype(float).reshape(NS,NS,1)/CD)[:,:,0]
    X=x.copy();U=T.copy();X[:,k]+=w[:,0]
    U[:,:,k]+=np.einsum('nij,nj->ni',T[:,:,axes],w[:,1:]/WIDTH)
    return X,U

def normalized(sample,area,Astar):
    den,_=info(area);scale=Astar/den.mean()
    T=sample[1];return scale*(T@T.swapaxes(-1,-2)),scale

def prepare(pair,k):
    x,T=pair;axes=[j for j in range(3) if j!=k]
    B=Basis((x[:,axes]/WIDTH)%1.,NS,NS,1)
    return axes,[b/WIDTH for b in B.b[1:3]]

def direction(sample,area,Astar,bank,k,trust):
    x,T=sample;H,sc=normalized(sample,area,Astar);den,N=info(area)
    ax,Ds=prepare(sample,k);_,Da=prepare(area,k)
    # Off-diagonal entries of the tangent projection are -N_k N_j.
    a=np.asarray(sum(b.T@(-den*N[:,k]*N[:,j]/den.sum()) for j,b in zip(ax,Da))).ravel()
    pars=[];lo,hi=eigs(bank,H)
    for values,side in ((1-lo,-1),(hi-1,1)):
        t=np.argmax(values,axis=0);m=np.arange(len(t));err=values[t,m]
        for j in np.argsort(-err)[:156]:
            val,w=eigh(bank[t[j],j],H[j]);m0=int(side>0);v=w[:,m0]@T[j]
            dh=2*sc*v[k]*sum(v[l]*b.getrow(j).toarray().ravel() for l,b in zip(ax,Ds))-a
            pars.append((-side*val[m0]*dh,-err[j]))
    R=np.vstack([u[0] for u in pars]);rhs=[u[1] for u in pars]
    A=np.column_stack((R,-np.ones(len(R))))
    # A constant profile is exactly a translation and can be gauged away.
    z=linprog(np.r_[np.zeros(NS*NS),1.],A_ub=A,b_ub=rhs,A_eq=[np.r_[np.ones(NS*NS),0.]],b_eq=[0.],
        bounds=[(-trust,trust)]*(NS*NS)+[(0,None)],method='highs')
    if not z.success:raise ArithmeticError(z.message)
    return z.x[:-1].reshape(NS,NS),z.fun

def main():
    o=Path('world');o.mkdir(exist_ok=True);p=Path('previous')
    K,ts,g,oldtimes=load_world();rec=np.load(p/'one_equal_area_physical_reference_for_the_selected_true_quadratic_torus.npz')
    q=points((33,39),.591);A=Basis(points((67,73),.281),*SH,1)
    t=np.unique(np.r_[ts[::3],np.linspace(0,1,61),ts[[0,139,140,168,-1]]]);G=bank(K,ts,g,q,A,t)
    sam,ar,Astar,_=spatial(K,ts,g,rec,q,A)
    qv=np.vstack((g['q'],points((39,43),.751)));Av=Basis(points((85,93),.519),*SH,1)
    tv=np.unique(np.r_[ts[::2],oldtimes[::3],(np.arange(79)+.123)/79,0,1]);Gv=bank(K,ts,g,qv,Av,tv)
    sv,av,Avstar,_=spatial(K,ts,g,rec,qv,Av)
    base=float(costs(Gv,normalized(sv,av,Avstar)[0]).max());cur=base;hist=[];layers=[]
    for it in range(12):
        proposals=[];tar,_=normalized(sam,ar,Astar);wc=float(costs(G,tar).max())
        for k in range(3):
            C,linear=direction(sam,ar,Astar,G,k,.055 if it<5 else .025)
            for h in (1.,.5,.25,.125):
                c=np.rint(h*CD*C).astype(np.int64);x=advance(sam,k,c);z=advance(ar,k,c);H,_=normalized(x,z,Astar)
                err=float(costs(G,H).max())
                if err<wc-1e-6:proposals.append((err,k,h,c,linear))
        chosen=None
        for err,k,h,c,linear in sorted(proposals,key=lambda item:item[0]):
            xx=advance(sv,k,c);zz=advance(av,k,c);H,_=normalized(xx,zz,Avstar);val=float(costs(Gv,H).max())
            if val<cur-1e-6:
                sam,ar=advance(sam,k,c),advance(ar,k,c);sv,av=xx,zz
                layers.append((k,c));chosen=dict(axis=k,gain=h,linear=float(linear),train=err,held=val)
                cur=val;break
        hist.append(dict(prior_train=wc,selected=chosen))
        if chosen is None:break
    qf=np.vstack((g['q'],points((53,61),.217)));Af=Basis(points((101,109),.381),*SH,1)
    tf=np.unique(np.r_[ts,oldtimes,(np.arange(113)+.337)/113]);Gf=bank(K,ts,g,qf,Af,tf)
    x,z,astar,_=spatial(K,ts,g,rec,qf,Af);H0,_=normalized(x,z,astar)
    for k,c in layers:x,z=advance(x,k,c),advance(z,k,c)
    H,scale=normalized(x,z,astar);before=costs(Gf,H0);after=costs(Gf,H);old=costs(Gf,old_reference(g,qf))
    np.savez_compressed(o/'one_fixed_nonlinearly_sheared_equal_area_embedded_torus_metric.npz',
        section=rec['section'],time=rec['time'],affine=rec['physical_tensor'],affine_den=rec['denominator'],
        axes=np.array([k for k,_ in layers],dtype=int),coefficients=np.array([c for _,c in layers],dtype=np.int64),
        coefficient_den=CD,profile_period=WIDTH,material=qf,times=tf,affine_comparison=before,nonlinear_comparison=after,old_h16=old)
    report(o,'full_registered_grams_at_one_nonlinearly_sheared_static_embedded_torus_metric.json',
        dict(steps=len(layers),history=hist,selection_before=base,selection_after=cur,held_times=len(tf),material_count=len(qf),section=int(rec['section']),
             independent_affine=float(before.max()),independent_nonlinear=float(after.max()),old_fixed_h16=float(old.max()),true_area_scale_quadrature=scale))
    print('nonlinear static embedded target on the same moving physical world',len(layers),float(old.max()),float(before.max()),float(after.max()),flush=True)
if __name__=='__main__':main()
