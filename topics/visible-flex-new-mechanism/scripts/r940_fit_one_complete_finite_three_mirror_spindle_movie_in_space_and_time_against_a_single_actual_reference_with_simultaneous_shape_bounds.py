"""Fit a single polynomial in physical bending amplitude to all actual shape and metric observations on a whole four-piece elliptic-capped spindle."""
import json
import math
import sys
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.optimize import brentq,minimize
from scipy.sparse.linalg import splu

import r939_solve_for_the_complete_finite_spindle_amplitudes_under_the_binding_principal_curvatures_and_interpolate_the_whole_mirror_equivariant_movie as active
import r940_change_the_entire_intermediate_cap_profile_while_preserving_the_poles_and_test_three_orders_on_each_closed_reference as meridian

old=active.old


class Motion:
    def __init__(self,D,nodes):
        self.D=D;self.nodes=np.array(nodes)
        self.odd=np.concatenate([np.full(b-a,n//2%2,dtype=bool)
                                 for n,a,b in zip(old.MODES,D.offsets[:-1],D.offsets[1:])])
        self.anchor=sparse.block_diag([sparse.csr_matrix(D.ang[None,:])]*len(nodes),format='csr')

    def basis(self,t):
        out=[]
        for i,q in enumerate(self.nodes):
            lag=np.prod([(t*t-x*x)/(q*q-x*x) for j,x in enumerate(self.nodes) if i!=j])
            out.append(np.where(self.odd,t/q,(t/q)**2)*lag)
        return np.array(out)

    def embed(self,M,t):
        w=self.basis(t)
        return sparse.hstack([M@sparse.diags(row) for row in w],format='csr')


def state(D,motion,c,t,B,details):
    w=motion.basis(t);v=np.sum(w*c,axis=0)
    if details:
        f,l,h,J=D.relative(v,True)
    else:
        f,l,h=D.relative(v)
    if l.min()<=.12 or not np.isfinite(f).all():
        return {'invalid':True}
    P=active.Principal(D,v)
    pk=np.maximum(1-l,h-1)
    out=dict(peak=float(pk.max()),rms=float(np.mean(f*f)**.5),curv=float(abs(P.values).max()))
    if details:
        C,bb,ids=P.constraints(B)
        choose=np.argsort(bb)[:12]
        out.update(res=f,pk=pk,J=J,C=C[choose],bb=bb[choose])
    return out


def score(states,B):
    if any(v.get('invalid',False) for v in states):return (1e6,1e6,1e6,1e6)
    pk=max(v['peak'] for v in states);rm=np.mean([v['rms']**2 for v in states])**.5
    bk=max(v['curv'] for v in states)
    return (pk+1.2*rm+.12*max(0.,bk-B),pk,float(rm),bk)


def correct(D,motion,c,times,Amax,B,cfg,checkpoint):
    exact=lambda a:np.stack([old.constraint(v,D.ang,Amax*t) for v,t in zip(a,motion.nodes)])
    c=exact(c);rec=[]
    for iteration in range(cfg['iterations']):
        sts=[state(D,motion,c,t,B,True) for t in times]
        sc=score(sts,B);hist=dict(score=sc);rec.append(hist)
        if sc[0]>=1e6:break
        if sc[1]<1e-8 and sc[3]<B:break
        L=[];rhs=[];C=[];bb=[]
        for t,st in zip(times,sts):
            w=np.sqrt(.1+.9*np.minimum(1.,st['pk']/max(1e-14,.36*sc[1]))**2)
            wr=np.tile(w,3)
            L.append(motion.embed(sparse.diags(wr)@st['J'],t))
            rhs.append(-wr*st['res'].ravel())
            if len(st['bb']):
                C.append(motion.embed(st['C'],t));bb.append(st['bb'])
        L=sparse.vstack(L,format='csr');rhs=np.concatenate(rhs)
        gram=(L.T@L).tocsc();scale=np.maximum(np.sqrt(gram.diagonal()),1e-5)
        H=sparse.diags(1/scale);gram=H@gram@H;eq=motion.anchor@H
        constraints=sparse.vstack(C).tocsc()@H if C else None
        hist['active']=sum(map(len,bb))
        for damping in (2e-10,1e-7,2e-5):
            K=sparse.bmat([[gram+sparse.eye(gram.shape[0])*damping,eq.T],[eq,None]],format='csc')
            fac=splu(K);n=len(motion.nodes)
            y=fac.solve(np.r_[np.asarray(L.T@rhs).ravel()/scale,np.zeros(n)])[:-n]
            if C:
                ch=constraints.toarray();norm=np.maximum(np.linalg.norm(ch,axis=1),1e-13)
                ch/=norm[:,None];m=np.concatenate(bb)/norm
                z=fac.solve(np.vstack((ch.T,np.zeros((n,len(ch))))))[:-n]
                W=ch@z;W=(W+W.T)/2+1e-8*np.eye(len(m))
                off=m-ch@y
                def dual(v):return .5*v@W@v+off@v,W@v+off
                v=minimize(dual,np.zeros(len(m)),jac=True,method='L-BFGS-B',
                           bounds=[(0,None)]*len(m),options={'maxiter':260,'ftol':2e-14}).x
                y-=z@v
            step=(y/scale).reshape(c.shape)
            if not np.isfinite(step).all():continue
            best=None
            for alpha in (1.,.65,.4,.23,.11,.045):
                cc=exact(c+alpha*step);st2=[state(D,motion,cc,t,B,False) for t in times]
                s=score(st2,B)
                if s[0]<sc[0]*(1-2e-8) and (best is None or s[0]<best[0]):
                    best=(s[0],cc,alpha)
            if best is not None:
                _,c,hist['gain']=best
                checkpoint(c,rec)
                break
        else:break
    return c,rec


def interval_budget(D,motion,c,lo,hi,B,r,depth=2):
    # Direct finite Bernstein construction on each selected spatial site. The
    # polar basis and the normalization E,R of the reference are fixed in t.
    d=2*len(motion.nodes)
    ts=np.arange(d+1)/d
    tab=np.array([[math.comb(d,i)*t**i*(1-t)**(d-i) for i in range(d+1)] for t in ts])
    J=np.stack([D.jets(np.sum(motion.basis((1-t)*lo+t*hi)*c,axis=0)) for t in ts])
    b=np.einsum('ik,k...->i...',np.linalg.inv(tab),J)
    spans=[b]
    for _ in range(depth):spans=[x for v in spans for x in active.half_time(v)]
    def dot(x,y):return np.sum(x*y,axis=-1)
    Vlo=np.inf;Vhi=-np.inf;curv=np.inf;support=np.inf
    def eig(g):
        m=.5*(g[...,0]+g[...,2]);h=np.hypot(.5*(g[...,0]-g[...,2]),g[...,1])
        return float((m-h).min()),float((m+h).max())
    for a in spans:
        X=a[:,0];T=a[:,1]/D.E[None,:,None];U=a[:,2]/D.R[None,:,None]
        pr=active.time_product
        G=np.stack((pr(T,T,dot),pr(T,U,dot),pr(U,U,dot)),axis=-1)
        v,w=eig(G);Vlo=min(Vlo,v);Vhi=max(Vhi,w)
        C=pr(U,T,np.cross)
        unit=sum(math.comb(2*d,j)*q/2**(2*d) for j,q in enumerate(C))
        unit/=np.linalg.norm(unit,axis=1)[:,None]
        ell=dot(C,unit)
        support=min(support,float(np.min(pr(C,X,dot).min(axis=0)-r*np.linalg.norm(C,axis=-1).max(axis=0))))
        bg=B*pr(ell,G,lambda x,y:x[:,None]*y)
        S=[a[:,3]/D.E[None,:,None]**2,a[:,4]/(D.E*D.R)[None,:,None],a[:,5]/D.R[None,:,None]**2]
        h=active.elevate(np.stack([pr(C,s,dot) for s in S],axis=-1),4*d)
        curv=min(curv,float(ell.min()),eig(bg+h)[0],eig(bg-h)[0])
    return dict(t=[lo,hi],spectrum=[Vlo,Vhi],curvature_matrix_lower=curv,radial_comparison=support)


def initial(B,arc,D,targets):
    with np.load(arc) as data:
        init=old.initialise(B,data)
    def curve(x):return sum(x**j*init[j] for j in init)
    guess=[];roots=[]
    for a in targets:
        z=max(.015,a)
        while D.ang@curve(z)<a and z<min(4.,3*a+1.):z*=1.4
        if D.ang@curve(z)<a:raise ValueError('the physical amplitude of the predictor failed to bracket')
        x=brentq(lambda e:D.ang@curve(e)-a,0.,z,xtol=1e-15)
        roots.append(x);guess.append(old.constraint(curve(x),D.ang,a))
    return np.stack(guess),roots


def run(cfg,out):
    out.mkdir(exist_ok=True)
    o=meridian.Surface(cfg['seam'],.018,cfg['tau'],cfg['aspect'],cfg['bulge'],cfg['skew'])
    o.tb=o.cap(o.right)[0]/(o.S*(1+(o.right-o.center)/o.H))
    br,ends=o.material_partition(cfg['cells']);B=old.base.Basis(br,ends,5)
    qw,_=old.base.samples(br,3);qh,_=old.base.samples(br,5)
    q=np.unique(np.r_[0.,qw,np.arcsin(np.sqrt(ends[1:-1]))])
    D=old.Surface(o,B,q,np.linspace(0,np.pi/2,13),True)
    V=old.Surface(o,B,qh,np.linspace(0,np.pi/2,23),True)
    motion=Motion(D,cfg['time_nodes']);radius=cfg['radius'];Bmax=1/radius
    times=np.array(cfg['working_times']);A=cfg['amplitude']
    c,roots=initial(B,cfg['layer'],D,A*motion.nodes)
    rnd=np.random.default_rng(881999).normal(size=c.shape);rnd/=np.linalg.norm(rnd)
    w=motion.basis(.481);v=np.sum(w*c,axis=0);direction=np.sum(w*rnd,axis=0)
    ff,l,h,J=D.relative(v,True);pred=motion.embed(J,.481)@rnd.ravel()
    eps=1e-6
    actual=(D.relative(v+eps*direction)[0]-D.relative(v-eps*direction)[0]).ravel()/(2*eps)
    validation=float(abs(pred-actual).max()/(1+abs(pred).max()))
    if validation>1e-6:raise ValueError(('joint time-space tangent derivative',validation))
    initial_scores=score([state(D,motion,c,t,Bmax,False) for t in times],Bmax)
    def checkpoint(values,iterations):
        k=len(iterations)
        np.savez_compressed(out/f'accepted-complete-time-polynomial-{k}.npz',coef=values,knots=B.knots,
                            modes=old.MODES,t=motion.nodes)
        (out/'accepted-progress.json').write_text(json.dumps(iterations,allow_nan=False)+'\n')
        print('RETAINED_WHOLE_SPACETIME_POLYNOMIAL',k,iterations[-1] if k else initial_scores,flush=True)
    checkpoint(c,[])
    c,iterations=correct(D,motion,c,times,A,Bmax-cfg['curvature_guard'],cfg,checkpoint)
    held=[]
    XX=V.world(np.zeros_like(D.ang))[0].reshape(-1,3)
    for timeslot in np.linspace(0,1,17)[1:]:
        cc=np.sum(motion.basis(timeslot)*c,axis=0)
        b=V.report(cc);arr=V.world(cc);X=arr[0].reshape(-1,3)
        N=np.cross(arr[2],arr[1]).reshape(-1,3);N/=np.linalg.norm(N,axis=1)[:,None]
        measured=np.max(np.linalg.norm(abs(X)-abs(XX),axis=1))
        held.append(dict(t=float(timeslot),actual_waist_half_difference=float(D.ang@cc),
                    report=b,minimum_support=float((X*N).sum(axis=1).min()),material_orbit_lower=float(measured),
                    origin_radius=float(np.linalg.norm(X,axis=1).max()),pole=old.pole(o,B,cc,D.offsets),
                    ordered_balls=active.reflected_ball_test(X,N,radius)))
    blocks=[interval_budget(V,motion,c,lo,hi,Bmax,radius) for lo,hi in zip([0.,.25,.5,.75],[.25,.5,.75,1.])]
    final=dict(joint_differential_check=validation,initial_scores=initial_scores,physical_predictor_roots=roots,active_steps=iterations,
               independent=held,whole_time_polynomial_on_finite_spatial_layout=blocks)
    np.savez_compressed(out/'complete-fixed-metric-spacetime-polynomial.npz',coef=c,knots=B.knots,modes=old.MODES,
                        t=motion.nodes,q=V.q,phi=V.az,positions=V.world(np.sum(motion.basis(1.)*c,axis=0))[0])
    (out/'final.json').write_text(json.dumps(final,allow_nan=False)+'\n')
    print('FINITE_SPACETIME_FIXED_METRIC',json.dumps(final),flush=True)


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_bytes()),Path(sys.argv[2]))
