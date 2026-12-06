"""Fit finite deformations to a new frozen two-cap reference. The principal-curvature constraints use the complete actual second form and both shape eigenrays."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.interpolate import BPoly
from scipy.optimize import minimize
from scipy.sparse.linalg import splu

import r939_correct_the_entire_finite_ellipsoid_capped_spindle_against_its_single_induced_metric_with_a_fixed_measured_material_chord_amplitude as old


class Principal:
    def __init__(self,D,c):
        self.D=D
        X,T,U,qq,qa,aa=D.jets(c)
        self.P=np.stack((T/D.E[:,None],U/D.R[:,None]),axis=1)
        n=np.cross(self.P[:,1],self.P[:,0])
        self.N=n/np.linalg.norm(n,axis=1)[:,None]
        G=self.P@self.P.transpose(0,2,1)
        V=np.linalg.inv(np.linalg.cholesky(G))
        self.sec=np.stack((qq/D.E[:,None]**2,qa/(D.E*D.R)[:,None],aa/D.R[:,None]**2),axis=1)
        h=np.einsum('nj,nij->ni',self.N,self.sec)
        v,Q=np.linalg.eigh(V@h[:,[0,1,1,2]].reshape(-1,2,2)@V.transpose(0,2,1))
        self.values=v
        self.rays=V.transpose(0,2,1)@Q
        self.Gi=np.linalg.inv(G)

    def constraints(self,B):
        S=self.D;nang=len(S.az);nq=len(S.q)
        # Both eigenvalue signs, physical patch local maxima, then a capped
        # sparse set of distinct contacts. No curvature threshold is assumed
        # between these material locations.
        tag=np.indices((nq,nang))
        tile=(tag[0]//6)*(1+(nang-1)//4)+tag[1]//4
        witnesses=[]
        for sg,j in ((-1,0),(1,1)):
            field=sg*self.values[:,j];perm=np.argsort(field)[::-1];seen=set()
            for i in perm:
                key=tile.ravel()[i]
                if field[i] < B-.16:break
                if key in seen:continue
                seen.add(key);witnesses.append((int(i),j,sg))
                if len(seen)>=32:break
        rows=[];margins=[]
        for i,j,sg in witnesses:
            v=self.rays[i,:,j];k=self.values[i,j];a,b=v;N=self.N[i];E,R=S.E[i],S.R[i]
            Yww=np.einsum('i,ij->j',[a*a,2*a*b,b*b],self.sec[i])
            proj=self.Gi[i]@(self.P[i]@Yww)
            T=v@self.P[i]
            co=[None,(-proj[0]*N-2*k*a*T)/E,(-proj[1]*N-2*k*b*T)/R,
                a*a*N/E**2,2*a*b*N/(E*R),b*b*N/R**2]
            row=sum(co[t][m]*S.M[t][m].getrow(i) for t in range(1,6) for m in range(3))
            rows.append(sg*row);margins.append(B-sg*k)
        return (sparse.vstack(rows,format='csr') if rows else sparse.csr_matrix((0,len(S.ang))),
                np.array(margins),witnesses)


def summary(D,c,B):
    rr,ll,hh=D.relative(c)
    if not np.isfinite(rr).all() or ll.min()<.10:
        return dict(peak=100.,rms=100.,curvature=100.,score=1000.)
    k=float(np.max(abs(Principal(D,c).values)))
    pk=float(max(1-ll.min(),hh.max()-1));rm=float(np.mean(rr*rr)**.5)
    return dict(peak=pk,rms=rm,curvature=k,score=pk+rm+max(0.,k-B)*.16)


def correct(D,c,A,B,iterations):
    c=old.constraint(c,D.ang,A);rows=[]
    for n in range(iterations):
        f,lo,hi,J=D.relative(c,True);gap=np.maximum(1-lo,hi-1)
        state=summary(D,c,B)
        if state['curvature']==100.:break
        shape=Principal(D,c);C,margins,ids=shape.constraints(B)
        state['constraints']=len(ids);rows.append(state)
        if state['peak']<5e-9 and state['curvature']<B:break
        w=np.sqrt(.11+.89*np.minimum(1.,gap/max(1e-14,.35*gap.max()))**2)
        w=np.tile(w,3);L=sparse.diags(w)@J
        gram=(L.T@L).tocsc();d=np.maximum(np.sqrt(gram.diagonal()),1e-6)
        H=sparse.diags(1/d);gram=H@gram@H;eq=D.ang/d
        current=None
        for damp in (2e-10,5e-7,3e-5):
            K=sparse.bmat([[gram+sparse.eye(gram.shape[0])*damp,sparse.csc_matrix(eq[:,None])],
                           [sparse.csc_matrix(eq[None,:]),None]],format='csc')
            factor=splu(K)
            y=factor.solve(np.r_[np.asarray(L.T@(-w*f.ravel())).ravel()/d,0.])[:-1]
            if len(ids):
                ch=(C@H).toarray()
                norms=np.maximum(np.linalg.norm(ch,axis=1),1e-12)
                ch/=norms[:,None];bb=margins/norms
                proj=factor.solve(np.vstack((ch.T,np.zeros(len(ids)))))[:-1]
                W=ch@proj;W=(W+W.T)/2+1e-9*np.eye(len(ids))
                linear=bb-ch@y
                def dual(x):return .5*x@W@x+linear@x,W@x+linear
                xs=minimize(dual,np.zeros(len(ids)),method='L-BFGS-B',jac=True,
                    bounds=[(0,None)]*len(ids),options={'maxiter':300,'ftol':1e-14,'gtol':1e-12}).x
                y-=proj@xs
            step=y/d
            if not np.isfinite(step).all():continue
            for scale in (1.,.6,.32,.15,.07,.03):
                new=old.constraint(c+scale*step,D.ang,A)
                st=summary(D,new,B)
                if st['score']<state['score']*(1-1e-8) and (current is None or st['score']<current[0]):
                    current=(st['score'],new,scale)
            if current is not None:break
        if current is None:break
        _,c,state['scale']=current
    return c,rows


def movie(A,frames,D):
    # Opposite signs of the true waist amplitude are related by the physical
    # and material quarter rotation. Complete the nodes with this symmetry.
    levels=sorted(frames)
    sign=np.concatenate([np.full(b-a,(-1)**(n//2)) for n,a,b in zip(old.MODES,D.offsets[:-1],D.offsets[1:])])
    times=sorted(set(levels+[-v for v in levels]))
    if A in frames:return frames[A]
    k=np.searchsorted(times,A)
    first=max(0,min(len(times)-5,k-2));ts=times[first:first+5]
    x=np.zeros_like(D.ang)
    for t in ts:
        y=frames[abs(t)]*(sign if t<0 else 1.)
        coeff=np.prod([(A-s)/(t-s) for s in ts if s!=t])
        x+=coeff*y
    return old.constraint(x,D.ang,A)


def reflected_ball_test(points,normals,r):
    from itertools import product
    from scipy.spatial import cKDTree
    signs=np.array(list(product((-1.,1.),repeat=3)))
    X=np.concatenate([points*v for v in signs]);N=np.concatenate([normals*v for v in signs])
    tree=cKDTree(X);out=[]
    for side in (-1.,1.):
        dist,idx=tree.query(X+side*r*N,k=8)
        depth=r-float(dist.min());j=int(np.argmin(dist))
        out.append([int(side),max(depth,0.),int(j//8),int(idx.ravel()[j])])
    return out



def time_product(a,b,fn):
    from math import comb
    m=len(a)-1;n=len(b)-1
    out=[]
    for k in range(m+n+1):
        out.append(sum((comb(m,i)*comb(n,k-i)/comb(m+n,k))*fn(a[i],b[k-i])
                    for i in range(max(0,k-n),min(k,m)+1)))
    return np.stack(out)


def elevate(a,n):
    while len(a)<=n:
        d=len(a)
        a=np.stack([a[0]]+[i/d*a[i-1]+(1-i/d)*a[i] for i in range(1,d)]+[a[-1]])
    return a


def half_time(a):
    lo=[a[0]];hi=[a[-1]]
    while len(a)>1:
        a=(a[1:]+a[:-1])*.5;lo.append(a[0]);hi.append(a[-1])
    return np.stack(lo),np.stack(hi[::-1])


def temporal_budget(V,D,frames,a,b,B,r):
    from math import comb
    ts=np.arange(5)/4.
    table=np.array([[comb(4,i)*t**i*(1-t)**(4-i) for i in range(5)] for t in ts])
    F=np.stack([V.jets(movie((1-t)*a+t*b,frames,D)) for t in ts])
    P=np.einsum('ik,k...->i...',np.linalg.inv(table),F)
    lows=[];highs=[];margins=[];supports=[]
    dot=lambda u,v:np.sum(u*v,axis=-1)
    ev=lambda g:(.5*(g[...,0]+g[...,2]),np.hypot(.5*(g[...,0]-g[...,2]),g[...,1]))
    for w in [y for x in half_time(P) for y in half_time(x)]:
        X=w[:,0];T=w[:,1]/V.E[None,:,None];U=w[:,2]/V.R[None,:,None]
        g=np.stack((time_product(T,T,dot),time_product(T,U,dot),time_product(U,U,dot)),axis=-1)
        mid,rad=ev(g);lows.append(float((mid-rad).min()));highs.append(float((mid+rad).max()))
        C=time_product(U,T,np.cross)
        unit=sum(np.array([comb(8,i)*v/256 for i,v in enumerate(C)]))
        unit/=np.linalg.norm(unit,axis=-1)[:,None]
        ell=np.sum(C*unit[None,:,:],axis=-1);XL=time_product(C,X,dot)
        supports.append(float(np.min(XL.min(axis=0)-r*np.linalg.norm(C,axis=-1).max(axis=0))))
        bkg=B*time_product(ell,g,lambda v,y:v[:,None]*y)
        sec=[w[:,3]/V.E[None,:,None]**2,w[:,4]/(V.E*V.R)[None,:,None],w[:,5]/V.R[None,:,None]**2]
        h=elevate(np.stack([time_product(C,v,dot) for v in sec],axis=-1),16)
        if ell.min()<=0:
            margins.append(float(ell.min()))
        for sgn in (-1.,1.):
            v,d=ev(bkg+sgn*h);margins.append(float((v-d).min()))
    return dict(interval=[a,b],quadrants=4,spectrum=[min(lows),max(highs)],
                curvature_polynomial_lower=min(margins),radial_support_comparison_lower=min(supports))

def main(cfg,out):
    out.mkdir(exist_ok=True)
    o=old.high.shooting.Closed(cfg['seam'],cfg['width'],cfg['tau'],cfg['aspect'])
    o.bend=o.left
    o.mu=cfg['mu']
    o.join=BPoly.from_derivatives([o.left,o.right],[o.hyp(o.left),o.cap(o.right)])
    o.join_first=o.join.derivative();o.join_second=o.join.derivative(2)
    o.tb=o.cap(o.right)[0]/(o.S*(1+(o.right-o.center)/o.H))
    br,borders=old.high.material_partition(o,cfg['cells'])
    # The clamped waist factor has its own derivative transition.
    br=np.unique(np.r_[br,(o.bend/o.top)**2])
    B=old.base.Basis(br,borders,5)
    with np.load(cfg['layer']) as data:
        init=old.initialise(B,data)
    qw,_=old.base.samples(br,3);qh,_=old.base.samples(br,5)
    qwork=np.unique(np.r_[0.,qw,np.arcsin(np.sqrt(borders[1:3])),np.arcsin(o.bend/o.top)])
    D=old.Surface(o,B,qwork,np.linspace(0,np.pi/2,15),True)
    V=old.Surface(o,B,qh,np.linspace(0,np.pi/2,23),True)
    anchor_surface=old.Surface(o,B,np.array([0.]),np.array([0.,np.pi/2,np.pi,1.5*np.pi]),False)
    radius=cfg['radius'];bound=1/radius-cfg['curvature_guard']
    frames={0.:np.zeros_like(D.ang)}
    # Check the physical principal derivative in a simple branch at zero
    # without relying on a re-sorted pair at a double eigenvalue.
    shape=Principal(D,frames[0.]);Ccheck,_,ix=shape.constraints(bound)
    validation=None
    if ix:
        rnd=np.random.default_rng(85752274).normal(size=len(D.ang))
        rnd/=np.linalg.norm(rnd)
        pred=np.asarray(Ccheck@rnd)
        eps=1e-8/max(1.,float(abs(pred).max()))
        # Scale against the actual second derivatives while keeping eps large
        # enough for double-precision differences at regular cells.
        eps=max(eps,1e-11)
        plus=Principal(D,eps*rnd).values;minus=Principal(D,-eps*rnd).values
        diff=np.array([sg*(plus[i,j]-minus[i,j])/(2*eps) for i,j,sg in ix])
        validation=float(abs(diff-pred).max()/(1+abs(pred).max()))
        if validation>3e-4:raise ValueError(('true principal differential',validation))
    rec=dict(principal_FD=validation,reference={k:cfg[k] for k in ('tau','seam','aspect','width','mu')},target_radius=radius,states=[],time_checks=[])
    def write():
        (out/'finite-family.json').write_text(json.dumps(rec,indent=2,allow_nan=False)+'\n')
    for a in cfg['amplitudes']:
        seed=sum(a**j*init[j] for j in init)
        last=max(frames)
        if last:
            # Use local retained corrections, with their first-order scaling at
            # the material anchor, without rerunning any Taylor equations.
            seed+=(a/last)*(frames[last]-sum(last**j*init[j] for j in init))
        c,history=correct(D,seed,a,bound,cfg['iterations']);frames[a]=c
        report=V.report(c)
        xx=V.jets(c)[0];x0=V.ref[0]
        az=np.tile(V.az,len(V.q));cs=np.cos(az);ss=np.sin(az)
        to_world=lambda t:np.column_stack((t[:,0]*cs-t[:,1]*ss,t[:,0]*ss+t[:,1]*cs,t[:,2]))
        mapped=to_world(xx);orig=to_world(x0)
        eight=np.linalg.norm(abs(orig)-abs(mapped),axis=1)
        diff=np.linalg.norm(orig-mapped,axis=1)
        N=Principal(V,c).N
        signed_balls=reflected_ball_test(mapped,to_world(N),radius)
        waist=anchor_surface.world(c)[0][0];chords=np.linalg.norm(waist[:2]-waist[2:],axis=1)
        item=dict(A=a,actual_waist_chords=chords.tolist(),measured_signed_A=float((chords[0]-chords[1])/4),work=history,independent=report,pole=old.pole(o,B,c,D.offsets),
                  ordered_balls=signed_balls,min_support=float((N*xx).sum(1).min()),eight_orbit_lower=float(eight.max()),identity_upper_sample=float(diff.max()),
                  largest_origin_radius=float(np.linalg.norm(xx,axis=1).max()))
        rec['states'].append(item)
        print('CORRECTED_TRUE_CLOSED_MU',a,report['peak'],report['principal'],item['eight_orbit_lower'],flush=True)
        np.savez_compressed(out/f'closed-mu-amplitude-{a}.npz',coef=c,knots=B.knots,q=V.q,phi=V.az,W=np.stack(V.world(c)))
        write()
    ordered=sorted(frames)
    for i in range(len(ordered)-1):
        for t in (.125,.25,.375,.5,.625,.75,.875):
            a=(1-t)*ordered[i]+t*ordered[i+1]
            c=movie(a,frames,D)
            rec['time_checks'].append(dict(A=a,independent=V.report(c)))
    rec['Bernstein_time_on_independent_spatial_sites']=[temporal_budget(V,D,frames,a,b,1/radius,radius)
            for a,b in zip(ordered,ordered[1:])]
    rec['status']='complete';write()
    print('CLOSED_MU_FINITE_FAMILY',json.dumps(rec),flush=True)


if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_bytes()),Path(sys.argv[2]))
