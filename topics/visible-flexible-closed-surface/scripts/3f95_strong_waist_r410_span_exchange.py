"""Real closed waist refinement on the separately frozen angular-mean metric.

All native radial knot spans, both endpoints and shifted subspan interiors
enter the search. Each active signed eigenvalue prices a physical Cartesian
quintic/Fourier increment. Corrections at the outer equator are free.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.linalg import cholesky_banded, cho_solve_banded


def mod(name):
    path=Path(__file__).with_name(name+'.py')
    spec=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


N=mod('3f95_short_waist_direct_metric_newton')
W=mod('3f95_short_waist_complete_metric_jets')
G=mod('3f95_strong_99958_sobolev_exchange')
Witness=mod('3f95_short_waist_material_rigid_witness')


def emit(stage, **kw):
    print(json.dumps(dict(stage=stage,**kw),allow_nan=False),flush=True)


def qpos(s,j,x):
    if j==4: return (s.m.flat*x-(s.m.ri-1))/s.L
    if j==5: return (s.arc.length(j,x)-s.arc.edges[5]+s.core)/s.L
    if j==0: return s.arc.length(j,x)/s.L+.5
    return (s.L-s.core+s.m.flat*x)/s.L


def dd(a,b):
    return np.einsum('...i,...i->...',a,b)


def evaluate(Y, E, G):
    p,v,u,a,b,d=np.moveaxis(Y,-2,0)
    x=v/np.sqrt(E)[...,None]
    y=u/np.sqrt(G)[...,None]
    e=dd(x,x)-1
    f=dd(x,y)
    g=dd(y,y)-1
    angle=.5*np.arctan2(2*f,e-g)
    trace=(e+g)/2
    rad=np.hypot(e-g,2*f)/2
    signed=np.stack((trace+rad,-trace+rad),axis=-1)
    area=np.cross(v,u)
    sn=np.linalg.norm(area,axis=-1)
    n=-area/sn[...,None]
    vnorm=np.sqrt(dd(v,v))
    c1=1/vnorm
    c2=-dd(v,u)/(vnorm*sn)
    c3=vnorm/sn
    aa,bb,cc=dd(n,a),dd(n,b),dd(n,d)
    k0=aa*c1**2
    k1=c1*(aa*c2+bb*c3)
    k2=aa*c2**2+2*bb*c2*c3+cc*c3**2
    curve=(abs(k0+k2)+np.hypot(k0-k2,2*k1))/2
    rho=np.linalg.norm(p[...,:2],axis=-1)
    support=dd(p,n)-.8625*np.sum(p[...,:2]*n[...,:2],axis=-1)/rho
    turn=p[...,0]*n[...,1]-p[...,1]*n[...,0]
    offset=.8625*turn**2/(rho-.370)**3
    return signed,angle,curve,support,offset,rho


class Grid:
    def __init__(self,family,s,physics,ns,nu,off):
        self.s=s
        targets=np.unique(np.r_[0.,.5,1.,(np.arange(ns)+off)/ns])
        self.records=[]
        self.u=np.unique(np.r_[0.,np.pi/3,np.pi/3*(np.arange(nu)+off)/nu])
        self.harm=[physics.angular(self.u,b) for b in range(3)]
        for j in (4,5,0,1):
            ends=qpos(s,j,np.array([0.,1.]))
            qq=targets[(targets>=ends[0])&(targets<=ends[1])]
            qq=np.clip(np.unique(np.r_[qq,np.clip(ends,0,1)]),0,1)
            lo=np.zeros_like(qq)
            hi=np.ones_like(qq)
            for _ in range(52):
                mid=(lo+hi)/2
                left=qpos(s,j,mid)<qq
                lo=np.where(left,mid,lo)
                hi=np.where(left,hi,mid)
            x=(lo+hi)/2
            x=np.unique(np.r_[x, [1.] if j in (4,5) else [0.]])
            for start in range(0,len(x),32):
                t=x[start:start+32]
                q=np.clip(qpos(s,j,t),0,1)
                data=family._data(j,t)
                vt,zt,vtt,ztt=data[4],data[5],data[8],data[9]
                sp=np.hypot(vt,zt)
                spp=(vt*vtt+zt*ztt)/sp
                rb=[s.bs(q),s.bs(q,1)*(sp/s.L)[:,None],
                    s.bs(q,2)*(sp/s.L)[:,None]**2+s.bs(q,1)*(spp/s.L)[:,None]]
                base=family._jets(j,t,self.u,0.,None,False)
                # Exactly enough angles for the reference finite Fourier degree;
                # these mean observables are independent of the search angles.
                m=max(4,len(family.reference[0].ks))
                angles=2*np.pi*np.arange(2*m+3)/(2*m+3)
                ref=family._jets(j,t,angles,0.,family.reference,False)
                E=dd(ref[...,1,:],ref[...,1,:]).mean(axis=1)[:,None]
                G=dd(ref[...,2,:],ref[...,2,:]).mean(axis=1)[:,None]
                self.records.append((j,t,rb,base,E,G))

    def score(self,c,pricing=False):
        summary=dict(peak=0.,K=0.,support=9.,offset=0.,rho=9.,D=0.)
        sites=[]
        for j,t,rb,base,E,G in self.records:
            Y=np.stack([base[...,k,:]+np.einsum('xk,ukd->xud',rb[a]@c,self.harm[b],optimize=True)
                        for k,(a,b) in enumerate(W.JET)],axis=-2)
            signed,theta,K,support,offset,rho=evaluate(Y,E,G)
            im=np.unravel_index(signed.argmax(),signed.shape)
            if signed[im]>summary['peak']:
                summary.update(peak=float(signed[im]),at=[j,float(t[im[0]]),float(self.u[im[1]]),int(im[2])])
            summary['K']=max(summary['K'],float(K.max()))
            summary['support']=min(summary['support'],float(support.min()))
            summary['offset']=max(summary['offset'],float(offset.max()))
            summary['rho']=min(summary['rho'],float(rho.min()))
            summary['D']=max(summary['D'],float(2*np.linalg.norm(Y[...,0,:],axis=-1).max()))
            if pricing:
                for sign in (0,1):
                    # Retain local true extremes from disjoint small radial/angular bins.
                    for i in range(0,len(t),3):
                        for k in range(0,len(self.u),8):
                            block=signed[i:i+3,k:k+8,sign]
                            ii,kk=np.unravel_index(block.argmax(),block.shape)
                            ii+=i;kk+=k
                            a=theta[ii,kk]+sign*np.pi/2
                            p,q=np.cos(a)/np.sqrt(E[ii,0]),np.sin(a)/np.sqrt(G[ii,0])
                            vec=p*Y[ii,kk,1]+q*Y[ii,kk,2]
                            fac=(1-2*sign)*2*vec
                            sites.append((float(signed[ii,kk,sign]),j,float(t[ii]),float(self.u[kk]),sign,
                                         rb[1][ii],rb[0][ii],p*(self.harm[0][kk]@fac),q*(self.harm[1][kk]@fac)))
        return summary,sites


def inverse(s,ell):
    nodes,weights=np.polynomial.legendre.leggauss(6)
    x=((np.arange(s.spans)[:,None]+(nodes+1)/2)/s.spans).ravel()
    w=np.tile(weights,s.spans)/(2*s.spans)
    rows=[s.bs(x,i)/s.L**i for i in range(3)]
    bands=[]
    for r in rows:
        m=r.T@(w[:,None]*r)
        h=np.zeros((6,s.nr))
        for k in range(6):
            h[k,:s.nr-k]=np.diag(m,-k)
        bands.append(h)
    result=[]
    for k in range(len(s.ks)+1):
        a=1+(ell*k)**2
        h=bands[0]*a*a+2*ell**2*a*bands[1]+ell**4*bands[2]
        result.append((cholesky_banded(h,lower=True),True))
    return result


def priced(s,cases,factors,trusts):
    b=np.array([x[0] for x in cases])
    r1,r0,ang,dang=[np.stack([x[i] for x in cases]) for i in range(5,9)]
    H=np.zeros((len(b),len(b)))
    def row(k):
        return ang[:,k,None]*r1+dang[:,k,None]*r0
    for k,f in enumerate(factors):
        mat=row(k)
        H+=mat@cho_solve_banded(f,mat.T,check_finite=False)
    scale=max(np.median(np.diag(H)),1e-15)
    peak=b.max()
    for trust in trusts:
        weights,info=G.pairwise_simplex(H/scale,b/peak,trust)
        z=np.stack([cho_solve_banded(f,weights@row(k),check_finite=False) for k,f in enumerate(factors)],axis=1)
        yield -trust*peak/scale*z,info


def unpack(physics,raw):
    out=raw.reshape(physics.S.nr,physics.S.nu,3)
    return np.stack([out[:,k,2 if typ=='z' else 0] for k,typ in physics.desc],axis=1)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--parent',type=Path,required=True)
    p.add_argument('--reference',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--spans',type=int,default=256)
    p.add_argument('--degree',type=int,default=85)
    p.add_argument('--steps',type=int,default=12)
    p.add_argument('--sites',type=int,default=96)
    p.add_argument('--angles-sector',type=int,default=81)
    p.add_argument('--curvature',type=float,default=2.700)
    o=p.parse_args()
    o.out.mkdir(parents=True,exist_ok=True)
    F=W.Waist(o.parent,o.reference)
    s=N.Eq.space(N.A,F.m,o.spans,np.arange(1,o.degree+1),3)
    physics=N.Physical(s)
    lifted=N.Eq.load(o.parent,s)
    if np.max(abs(N.D.Active(s).sym(lifted)-lifted))>3e-15:
        raise ValueError('the symmetry-sector observer requires a threefold parent')
    c=unpack(physics,lifted)
    if not np.array_equal(physics.pack(c),lifted):
        raise ValueError('literal parent transfer lost a reflected component')
    grids=[Grid(F,s,physics,o.spans+(12 if h==2 else 0),o.angles_sector+3*h,off)
           for h,off in enumerate((0.,.5,.217))]
    factors=[(ell,inverse(s,ell)) for ell in (.045,.014,.100)]
    start=[g.score(c)[0] for g in grids]
    emit('actual-separated-fixed-problem',parent=F.field_id,metric=F.metric_id,rows=start,
         candidate_unknowns=int(c.size),curvature_search=o.curvature,
         tensor_archive_parent=hashlib.sha256(o.parent.read_bytes()).hexdigest(),
         tensor_archive_reference=hashlib.sha256(o.reference.read_bytes()).hexdigest())
    def save(path,coeff):
        np.savez(path,c=physics.pack(coeff),spans=s.spans,ks=s.ks,eps=F.m.eps,roots=F.m.bs,equator_multiplicity=3)
    save(o.out/'lifted-parent.npz',c)
    accepted=0
    for it in range(o.steps):
        pairs=[g.score(c,True) for g in grids]
        old=[z[0]['peak'] for z in pairs]
        pool=sorted([a for z in pairs for a in z[1]],key=lambda z:-z[0])
        cases=[]
        occupied=set()
        for row in pool:
            key=(row[1],round(row[2]*140),round(row[3]*55),row[4])
            if key not in occupied:
                occupied.add(key);cases.append(row)
            if len(cases)>=o.sites:break
        best=None
        for ell,fs in factors:
            for d,stats in priced(s,cases,fs,(.4,1.6,5.,14.)):
                for a in (1.,.5,.25,.125,.05):
                    y=c+a*d
                    rows=[]
                    for g,threshold in zip(grids,old):
                        snew=g.score(y)[0]
                        if (snew['peak']>=threshold or snew['K']>=o.curvature or snew['support']<=.370 or
                            snew['rho']<=.40 or snew['D']>=3.7 or snew['offset']>=1.8):
                            break
                        rows.append(snew)
                    if len(rows)==len(old) and (best is None or max(v['peak'] for v in rows)<best[0]):
                        save(o.out/'candidate.npz',y)
                        witness=Witness.compute(o.out/'candidate.npz')
                        if witness['decimal_lower_down']>.1852:
                            best=(max(v['peak'] for v in rows),y,rows,ell,a,stats,witness['decimal_lower_down'])
                if best and best[0]<.90*max(old):break
            if best:break
        if best is None:
            emit('no-accepted-expanded-span-step',iteration=it+1,old=old,contact_max=cases[0][0])
            break
        peak,c,rows,ell,a,stats,delta=best
        accepted+=1
        save(o.out/f'position-{accepted}.npz',c)
        save(o.out/'field.npz',c)
        emit('accepted-expanded-span-step',iteration=it+1,rows=rows,field=hashlib.sha256(physics.pack(c).tobytes()).hexdigest(),
             smoothing=ell,line_scale=a,dual=stats,material_lower=delta,continuous=False)
    save(o.out/'field.npz',c)
    emit('expanded-span-terminal',accepted=accepted,field=hashlib.sha256(physics.pack(c).tobytes()).hexdigest(),
         metric=F.metric_id,rows=[g.score(c)[0] for g in grids],continuous=False)


if __name__=='__main__':
    main()
