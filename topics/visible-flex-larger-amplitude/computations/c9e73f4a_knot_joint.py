"""Five physical steps from the hash-verified M32 material chart, with moving off-grid witnesses."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.optimize import linprog

import c9e73f4a_first_gram as fg
from c9e73f4a_conformal_exchange import BASE_SHA,WARM_SHA,emit,geometry,transfer
from c9e73f4a_harmonic_guide import Guide
from c9e73f4a_knot_release import Knots,KnotGraph

GUIDE='72206cc453efa3319af6d50e36f9c0928f3ea53037768d6f85e72cf5ac680d3d'
STATE='4d9d84e76180b7d76ae41cf17c37ac7e5bcc7321b6740d8ad3c841eeb080c4fd'
HALF=np.pi/2


def score(r):
    tr=(r[0]+r[2])/2
    spread=np.hypot((r[0]-r[2])/2,r[1])
    eigen=np.array([tr-spread,tr+spread])
    err=np.where(eigen>-.999999999,abs(eigen/(1+eigen)),np.inf)
    return err.max(0),np.mean(err**2,axis=0)


def survey(g,ch,c,shift=False):
    # Both former off-grid rules, all 731 guide stations, their one-sided interiors,
    # both narrow radial jet corrections, every knot of the actual four directions.
    a,u1=fg.grid(g,ch,42,1);b,u2=fg.grid(g,ch,56,3);v=ch.guide.t
    s=np.array([.0035,.006,.045,.18])
    layers=np.unique(np.r_[0.,*[np.linspace(0.,x,13) for x in s]])
    frac=.37 if shift else .5
    t=np.unique(np.r_[a,b,v,v[:-1]+frac*np.diff(v),layers,1-layers])
    u=np.unique(np.r_[u1,u2,np.linspace(0,HALF,80)+0.,(np.arange(79)+frac)*HALF/79])
    peak=energy=0.;where=None;by_ring=[];tiles={}
    mins={k:np.inf for k in ('v_t_min','angle_u_min','det_min','R_min','A_min')}
    for i in range(0,len(t),3):
        tt=t[i:i+3];bank=fg.Bank(g,ch,tt,u)
        r,m,_,_=bank.evaluate(c);op,av=score(r);op=op.reshape(len(tt),-1)
        energy+=float(av.sum());mins={k:min(mins[k],m[k]) for k in mins}
        for x,row in zip(tt,op):
            j=row.argmax();val=float(row[j]);pair=(float(x),float(u[j]))
            by_ring.append((val,*pair))
            if val>peak:peak,where=val,pair
            for group,ids in enumerate(np.array_split(np.arange(len(u)),8)):
                k=ids[row[ids].argmax()];p=(float(row[k]),float(x),float(u[k]))
                tile=min(35,int(x*36)),group
                if tile not in tiles or p[0]>tiles[tile][0]:tiles[tile]=p
    pairs={(x,y) for _,x,y in [*by_ring,*tiles.values()]}
    return dict(radial=len(t),angular=len(u),guide_stations=len(v),peak=peak,rms=np.sqrt(energy/(len(t)*len(u))),
                worst_native=where,**mins),pairs


class Work:
    """Rectangular coverage plus true selected sites, retaining no product-grid filler."""
    def __init__(self,g,ch,pairs,jac=False):
        self.g,self.ch=g,ch
        t,u=fg.grid(g,ch,35)
        self.bank=[(fg.Bank(g,ch,t,u,jac),slice(None))]
        sites=np.array(sorted(pairs))
        for i in range(0,len(sites),12):
            p=sites[i:i+12];t,ii=np.unique(p[:,0],return_inverse=True);u,jj=np.unique(p[:,1],return_inverse=True)
            self.bank.append((fg.Bank(g,ch,t,u,jac),ii*len(u)+jj))

    def evaluate(self,c,der=False,shape=False):
        rr=[];JJ=[[] for _ in range(3)];SS=[[] for _ in range(3)];lo={};low=np.inf;hi=-np.inf
        for bank,ix in self.bank:
            r,m,J,S=bank.evaluate(c,der,shape);rr.append(r[:,ix])
            for k in ('det_min','v_t_min','angle_u_min','R_min','A_min'):
                lo[k]=min(lo.get(k,np.inf),m[k])
            low=min(low,m['latitude_range'][0]);hi=max(hi,m['latitude_range'][1])
            if der:
                for j in range(3):JJ[j].append(J[j][ix])
            if shape:
                for j in range(3):SS[j].append(S[j][ix])
        r=np.concatenate(rr,axis=1);op,av=score(r)
        info=dict(**lo,peak=float(op.max()),rms=float(np.sqrt(av.mean())),latitude_range=[low,hi])
        return r,info,([sparse.vstack(x,format='csr') for x in JJ] if der else None),(list(map(np.concatenate,SS)) if shape else None)


def polish(bank,c):
    # Sparse minimax coordinate/metric correction. At each exchange the real
    # directions are the eigenvectors of the updated three linearized Gram entries.
    r,m,J,_=bank.evaluate(c,True)
    n=len(c);columns=np.max([np.asarray(abs(j).max(axis=0).toarray()).ravel() for j in J],axis=0)
    scale=.003/np.maximum(columns,.05);K=[j.multiply(scale).tocsr() for j in J]
    x=np.zeros(n);bound=0.;seen=set();constraints=[];rhs=[]
    for it in range(12):
        q=r+np.stack([j@x for j in K]);mid=(q[0]+q[2])/2;omega=np.hypot((q[0]-q[2])/2,q[1])
        vals=np.stack([omega+mid,omega-mid]);ids=np.argsort(vals.ravel())[-90:][::-1]
        old=len(rhs)
        for idx in ids:
            branch,station=np.unravel_index(idx,vals.shape)
            if vals[branch,station]<bound+1e-8:continue
            phi=.5*np.arctan2(2*q[1,station],q[0,station]-q[2,station])+branch*HALF
            a,b=np.cos(phi),np.sin(phi);sign=1-2*branch
            key=branch,int(station),round(float(phi),6)
            if key in seen:continue
            seen.add(key);w=sign*np.array([a*a,2*a*b,b*b])
            constraints.append(sum(w[j]*K[j][station] for j in range(3)))
            rhs.append(-float(w@r[:,station]))
        if len(rhs)==old:break
        M=sparse.hstack((sparse.vstack(constraints),-np.ones((len(rhs),1))),format='csr')
        sol=linprog(np.r_[np.zeros(n),1.],A_ub=M,b_ub=rhs,bounds=[(-1,1)]*n+[(0,None)],method='highs')
        if not sol.success:break
        x=sol.x[:-1];bound=sol.x[-1]
    best=c,m
    for step in (1.,.5,.25,.125):
        d=c+step*scale*x;info=bank.evaluate(d)[1]
        if fg.admissible(info) and info['peak']<best[1]['peak']:best=d,info
    return best


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ('source','warm','guide','state','out'):p.add_argument(arg,type=Path)
    p.add_argument('--steps',type=int,default=5)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    _,old=transfer(a.source,a.warm);buf=a.state.read_bytes()
    if hashlib.sha256(buf).hexdigest()!=STATE:raise ValueError('wrong actual M32 state')
    d=json.loads(buf);ch=fg.Chart(old,6,20,True,True);ch.guide=Guide.read(a.guide,GUIDE)
    if (d['fixed_guide_sha256'],d['base_sha256'],d['warm_sha256'],d['world'],d['angular_modes'],d['radial_intervals'],d['reciprocal_profile'])!=(GUIDE,BASE_SHA,WARM_SHA,'archived',6,20,True):
        raise ValueError('wrong source, actual guide, chart or radial metric')
    if not np.array_equal(d['world_shape'],old.z):raise ValueError('differing physical parent')
    c=np.array(d['coordinates_and_fixed_metric']);knots=Knots(old);make=lambda z:KnotGraph(old,knots,z)
    g=make(old.z);t,u=fg.grid(old,ch,35)
    source=fg.Bank(old,ch,t,u).evaluate(c)[1];m,pairs=survey(g,ch,c)
    emit('resumed_offgrid_parent',guide=GUIDE,state=STATE,old_grid=source,full=m,working_extra=len(pairs))
    geo=fg.mobile.ham.state_geometry(g)
    def write(k):
        record=dict(d,world_shape=g.z.tolist(),coordinates_and_fixed_metric=c.tolist(),parent_state_sha256=STATE,
                    curvature_corners=list(knots.centers),corner_width=knots.h,corner_ratios=knots.ratios,waist_width=knots.waist)
        path=a.out/f'joint{k}.json';path.write_text(json.dumps(record,sort_keys=True)+'\n')
        return hashlib.sha256(path.read_bytes()).hexdigest()
    emit('frozen_zero_extension',state=write(0),geometry=geo)
    z=g.z.copy();z[-4:-1]=1.;h=make(z);sg=fg.mobile.ham.state_geometry(h);sm,extra=survey(h,ch,c)
    take=(sg['kD']<geo['kD']-.002 and sg['delta_over_D']>=.2 and
          sg['finite_ratio_upper']>=.1 and sm['peak']<m['peak']+.00025)
    if take:g,geo,m,pairs=h,sg,sm,pairs|extra
    emit('three_corner_preconditioner',accepted=take,measured=sm,world=sg,state=write('release'))
    for it in range(1,a.steps+1):
        bank=Work(g,ch,pairs,True);rr,jj,proj=fg.ray_model(bank,c)
        del bank
        target=min(10.005,max(9.995,geo['kD']-.012))
        trust=np.r_[np.full(g.ordinary_dim,.003),[1.3,1.3,1.3,.12]]
        budget=fg.mobile.Budget(g,rr,jj,geo,trust,target)
        before=fg.world_merit(m,geo);chosen=None
        for retry in range(3):
            budget.trust=trust*.55**retry
            x,model=budget.solve();emit('joint_model',step=it,retry=retry,target=target,**model)
            if x is None:
                if target<geo['kD']:
                    target=geo['kD']+.004;budget=fg.mobile.Budget(g,rr,jj,geo,budget.trust,target);continue
                break
            for alpha in (1.,.5,.25,.125,.0625):
                dz=alpha*x[:g.dim];h=make(g.z+dz);sg=geometry(h)
                if sg['kD']>target+.001:budget.exchange(h,sg,dz)
                if sg['delta_over_D']<.199995 or sg['kD']>max(10.045,geo['kD']+.023):continue
                b=Work(h,ch,pairs);cc=c+proj@dz
                cc,mm=polish(b,cc);del b
                if not fg.admissible(mm) or fg.world_merit(mm,sg)>before+.0001:continue
                sm,extra=survey(h,ch,cc)
                if sm['peak']>=m['peak']-1e-8 or min(sm[k] for k in ('det_min','A_min','R_min','v_t_min','angle_u_min'))<=.001:continue
                sg.update(fg.mobile.screen(h,sg['D_sample'],True))
                if fg.world_merit(sm,sg)<before-1e-8:
                    chosen=h,cc,sm,sg,extra,alpha;break
            if chosen is not None:break
        del rr,jj,budget
        if chosen is None:
            emit('physical_step_stalled',step=it,actual=m);break
        g,c,m,geo,extra,alpha=chosen
        # Keep all current maxima and the frozen parent gates without unbounded growth.
        if it==1:frozen=pairs.copy()
        pairs=frozen|extra
        emit('accepted_joint_world',step=it,alpha=alpha,fit=m,geometry=geo,physical_controls=g.z[-4:],state=write(it))
    fine,_=survey(g,ch,c,True)
    emit('frozen_actual_world',refinement=fine,independent=fg.audit(g,ch,c,35),phases=fg.clock_probes(g,ch,c),
         geometry=fg.mobile.ham.state_geometry(g),cap_waist=fg.cap_and_waist(g,ch,c))


if __name__=='__main__':main()
