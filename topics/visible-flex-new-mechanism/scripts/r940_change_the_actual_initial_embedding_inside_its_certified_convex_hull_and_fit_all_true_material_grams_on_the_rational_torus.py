"""Vary the actual initial embedded torus in its certified convex hull.

Positive weights on translated points of the original initial surface
preserve the diameter upper bound. The free comparison tensor is the
new initial induced metric itself. Independent material labels for both
signed endpoint tests stay fixed under the initial spatial variation.
"""
from pathlib import Path
import json
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import csr_matrix,hstack,vstack
from scipy.optimize import linprog
from geometry import Basis
from new_actual_rational_time_torus import OUTFILE,interpolate_jet,weightjets
from actual_direct_cartesian_density_exchange import orient
from moving_quadratic_world_recovery import frame
from canonical_joint_normal import material,report
from registered_joint_three_metric_rows_and_harmonic_character import measured_intrinsic
from wide_physical_endpoints import time_pair
from registered_period_return import mix

SHIFTS=np.array([(5,0),(-5,0),(0,7),(0,-7),(3,5),(-3,-5),(3,-5),(-3,5)])
ORD=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
COMB=[[(0,0,1)],[(1,0,1),(0,1,1)],[(2,0,1),(0,2,1)],[(3,0,1),(1,1,2),(0,3,1)],
      [(4,0,1),(1,2,1),(2,1,1),(0,4,1)],[(5,0,1),(2,2,2),(0,5,1)]]

class Family:
    def __init__(self,p):
        a=np.load(p/OUTFILE);self.time=a['time'];self.den=int(a['denominator']);self.K=a['controls'].astype(float)/self.den
        self.weights=a['material_weight_controls'];self.shape=self.K.shape[1:3]
        self.rad=int(a['dnum'])/int(a['dden'])/10
        proof=json.loads((p/'globally-bounded-initial-and-terminal-areas-of-the-direct-cartesian-torus.json').read_text())
        self.marks=np.array(proof['exact_material_labels']);self.measures=proof['signed_measures']
        self.chords=a['raw_chord_labels'];self.gshape=(19,23);self.vshape=(11,13)
        center=np.indices(self.gshape).reshape(2,-1).T/self.gshape
        dis=abs((center[:,None]-self.marks[None]+.5)%1-.5)*self.gshape
        self.keep=(dis.max(axis=2)>3.0000001).all(axis=1)
        self.ng=self.keep.sum();self.nv=int(np.prod(self.vshape));self.nt=9;self.tau=np.linspace(0,1,self.nt)
        self.gsize=self.ng*len(SHIFTS);self.vsize=self.nt*self.nv*3
        self.st=a['sampled'];self.z0=np.zeros(self.gsize+self.vsize)
        self.xmark=Basis(self.marks,*self.shape,0).jets(self.K[0])[:,0]
        self.ymark=Basis(self.marks,*self.shape,0).jets(self.K[-1])[:,0]
        a,b=Basis(self.chords,*self.shape,0).jets(self.K[-1])[:,0]
        self.chord=np.linalg.norm(a-b)
        if self.ng<6:raise ArithmeticError('too few free positive controls')
    def unpack(self,x):
        return x[:self.gsize].reshape(len(SHIFTS),self.ng),x[self.gsize:].reshape(self.nt,self.nv,3)

class Deck:
    def __init__(self,f,times,shape,off,extra):
        self.f=f;self.shape=shape;q=material(shape,off);self.n=len(q);self.q=np.vstack((q,extra))
        self.times=np.unique(np.r_[0.,times,1.]);small=Basis(self.q,*f.gshape,2);self.b=[m[:,f.keep] for m in small.b]
        self.p=Basis(self.q,*f.vshape,2).b
        world=Basis(self.q,*f.shape,2);dw=weightjets(self.q,f.weights);initial=world.jets(f.K[0]);self.orig=initial
        self.dd=np.array([Basis((self.q+di/np.array(f.shape))%1,*f.shape,2).jets(f.K[0])-initial for di in SHIFTS])
        self.raw=[]
        for t in self.times:
            j=np.clip(np.searchsorted(f.time,t,side='right')-1,0,len(f.time)-2)
            v=(t-f.time[j])/(f.time[j+1]-f.time[j]);sec=np.array([world.jets(C) for C in f.K[4*j:4*j+5]])
            self.raw.append(interpolate_jet(sec,dw,v))
    def initial_increment(self,G):
        fields=np.stack([m@G.T for m in self.b],axis=-1).transpose(1,0,2)
        return np.stack([sum(v*np.einsum('kn,knc->nc',fields[:,:,i],self.dd[:,:,j]) for i,j,v in terms) for terms in COMB],axis=1)
    def transpose(self,idx,L):
        # L is the world load at one or several points of the same time.
        s=np.zeros((len(SHIFTS),len(idx),6))
        for slot,terms in enumerate(COMB):
            for i,j,v in terms:s[:,:,i]+=v*np.einsum('nc,knc->kn',L[:,slot],self.dd[:,idx,j])
        aa=sum(self.b[i][idx].T@s[:,:,i].T for i in range(6)).T
        bb=sum(self.p[i][idx].T@L[:,i] for i in range(6))
        return aa.ravel(),bb.ravel()
    def scatter(self,t,grow,vrow):
        f=self.f;row=np.zeros(f.vsize).reshape(f.nt,-1);j,w=time_pair(t,f.tau);a=4*t*(1-t)
        row[j]+=a*(1-w)*vrow;row[j+1]+=a*w*vrow
        return np.r_[(1-t)**2*grow,row.ravel()]
    def price(self,x,gradient=False,geometry=False,limit=3.,forced=None,diagnose=False):
        f=self.f;G,V=f.unpack(x);inc=self.initial_increment(G);W0=self.orig+inc
        n=self.n;inds=np.arange(n);_,rho0,G0,_,_=frame(W0);A0=rho0[:n].mean();T0=W0[:,1:3]
        Q=np.linalg.inv(np.linalg.cholesky(G0))
        if gradient:
            wl=np.zeros((n,6,3));wl[:,1:3]=rho0[:n,None,None]*np.linalg.solve(G0[:n],T0[:n])/(n*A0)
            A0row=self.scatter(0,*self.transpose(inds,wl))
        rows=[];rhs=[];feet=[];stats=[];active=[];signed=[];intr=[]
        for it,t in enumerate(self.times):
            vv=mix(t,f.tau,V)
            W=self.raw[it]+(1-t)**2*inc+4*t*(1-t)*np.stack([m@vv for m in self.p],axis=1)
            T=W[:,1:3];X=W[:,0];N,rho,g,k,VV=frame(W);A=rho[:n].mean();s=(A0/A)**.5
            S=Q@T;ev,U=np.linalg.eigh(s*s*(S@S.transpose(0,2,1)));U=Q.transpose(0,2,1)@U
            foc=f.rad/s*k;ball=[];partners=[];tree=cKDTree(X)
            for sg in (-1,1):
                _,ix=tree.query(X+sg*f.rad/s*N,k=16);d=X[ix]-X[:,None];d2=(d*d).sum(axis=-1)
                test=2*sg*f.rad/s*np.einsum('ijk,ik->ij',d,N)/np.maximum(1e-20,d2)
                test[d2<1e-10]=-np.inf;j=test.argmax(axis=1);ball.append(test[np.arange(len(X)),j]);partners.append(ix[np.arange(len(X)),j])
            ball=np.array(ball).T;partners=np.array(partners).T
            stats.append([t,s,ev[:,0].min(),ev[:,1].max(),abs(foc).max(),ball.max(),A0,A])
            fi=np.unravel_index(np.argmax(abs(foc)),foc.shape);bi=np.unravel_index(np.argmax(ball),ball.shape)
            lo=ev[:,0].argmin();hi=ev[:,1].argmax()
            feet.append([t,*self.q[fi[0]],*self.q[bi[0]],*self.q[partners[bi]],*self.q[lo],*self.q[hi]])
            if diagnose and (it%7==0 or it+1==len(self.times)):intr.append([t,*measured_intrinsic(T[:n],self.shape,[],False)[:3]])
            if t==1:
                signed=[orient(f.xmark,s*f.ymark,z)[0]**.5/(10*f.rad) for z in f.measures]+[(s*f.chord-10*f.rad)/2]
            if not gradient:continue
            dual=np.linalg.solve(g,T);wl=np.zeros((n,6,3));wl[:,1:3]=rho[:n,None,None]*dual[:n]/(n*A)
            rel=A0row-self.scatter(t,*self.transpose(inds,wl))
            selector=[]
            if forced is not None:selector=forced[it]
            else:
                region=np.floor(self.q*[11,13]).astype(int)@np.array([13,1])
                for h,sg in ((0,-1),(1,1)):
                    for name,arr in (('focal',sg*foc[:,h]),('ball',ball[:,h]),('gram',sg*(ev[:,h]-1))):
                        if name=='gram' and t==0:continue
                        seen=set()
                        for i in np.argsort(-arr):
                            if region[i] not in seen:
                                selector.append((name,i,h,sg,partners[i,h]));seen.add(region[i])
                            if len(seen)==4:break
            active.append(selector)
            for name,i,h,sg,j in selector:
                ids=np.array([i,j]) if name=='ball' else np.array([i]);ll=np.zeros((len(ids),6,3));W_i=W[i]
                if name=='gram':
                    v=U[i,:,h];a=v@T[i];b=v@T0[i];val=ev[i,h]
                    ll[0,1:3]=2*s*s*v[:,None]*a
                    row=self.scatter(t,*self.transpose(ids,ll))
                    ll[0,1:3]=-2*val*v[:,None]*b
                    row+=self.scatter(0,*self.transpose(ids,ll))+val*rel
                    cur=sg*(val-1);row*=sg
                elif name=='focal':
                    v=VV[i,:,h];qq=np.array([v[0]**2,2*v[0]*v[1],v[1]**2]);val=foc[i,h]
                    ll[0,3:]=qq[:,None]*N[i]
                    ll[0,1:3]=-(dual[i]@(qq@W_i[3:]))[:,None]*N[i]-2*k[i,h]*v[:,None]*(v@T[i])
                    row=sg*(f.rad/s*self.scatter(t,*self.transpose(ids,ll))-.5*val*rel);cur=sg*val
                else:
                    d=X[j]-X[i];sq=d@d;v=2*sg*f.rad/(s*sq);a=N[i]@d;val=v*a
                    ll[1,0]=v*(N[i]-2*a*d/sq);ll[0,0]=-ll[1,0];ll[0,1:3]=-v*(dual[i]@d)[:,None]*N[i]
                    row=self.scatter(t,*self.transpose(ids,ll))-.5*val*rel;cur=val
                if name=='gram':bound=limit if geometry else 0.;slack=0. if geometry else -1.
                else:bound=0. if geometry else .9998;slack=-1. if geometry else 0.
                rows.append(np.r_[row,slack]);rhs.append(bound-cur)
            if t==1:
                for rec in f.measures:
                    sq,ix,ld=orient(f.xmark,s*f.ymark,rec);D2=(10*f.rad)**2
                    row=-.5*np.sum(ld*(s*f.ymark[ix]))*rel/D2
                    rows.append(np.r_[row,0]);rhs.append(sq/D2-.30055**2)
                rows.append(np.r_[-.5*s*f.chord*rel,0]);rhs.append(s*f.chord-10*f.rad-.05)
        return np.array(stats),np.array(feet),signed,csr_matrix(np.array(rows)) if rows else None,np.array(rhs),active,np.array(intr)

def summary(z):
    a=z[0];return np.array([max(1-a[:,2].min(),a[:,3].max()-1),a[:,4].max(),a[:,5].max()])
def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);f=Family(p);x=f.z0.copy()
    # Include the true new worst slice from each of metric and both geometry gates.
    ss=f.st;special=ss[[np.argmin(ss[:,5]),np.argmax(ss[:,6]),np.argmax(ss[:,7]),np.argmax(ss[:,8])],0]
    w1=Deck(f,np.r_[np.arange(11)/10,special],(31,37),.217,np.empty((0,2)))
    base=w1.price(x);feet=base[1][:,1:].reshape(-1,2)
    w2=Deck(f,np.r_[(np.arange(13)+.63)/13,special],(37,41),.733,np.unique(feet,axis=0))
    decks=[w1,w2];hist=[];trust=1.
    # Central derivative check at a nonzero clock and at the true changed initial metric.
    check=Deck(f,[.371],(15,19),.73,np.empty((0,2)));g=check.price(x,True)
    rnd=np.random.default_rng(316);direction=.0002*rnd.normal(size=len(x));h=1.e-5
    def rhs(s):return check.price(x+s*direction,True,forced=g[5])[4]
    fd=abs((rhs(h)-rhs(-h))/(2*h)+g[3][:,:-1]@direction).max()
    if fd>3.e-5:raise ArithmeticError(('physical/initial-induced derivative',fd))
    for step in range(8):
        z=[d.price(x) for d in decks];old=np.max([summary(a) for a in z],axis=0);geo=max(old[1:])>1.00002
        cap=old[0]+.0015 if geo else 0.
        gg=[d.price(x,True,geo,cap) for d in decks]
        J=vstack([g[3] for g in gg],format='csr');r=np.concatenate([g[4] for g in gg])
        amp=trust*np.r_[np.full(f.gsize,.020),np.full(f.vsize,.006)]
        low=np.maximum(-amp,np.r_[np.zeros(f.gsize),np.full(f.vsize,-.05)]-x)
        high=np.minimum(amp,np.r_[np.full(f.gsize,.09),np.full(f.vsize,.05)]-x)
        # Since each positive spline is <=.09 and there are eight shifts,
        # their pointwise sum is <=.72 for any stored iterate.
        A=hstack((J[:,:-1],-J[:,:-1],J[:,-1:]),format='csr')
        cost=np.r_[np.full(f.gsize,.0015),np.full(f.vsize,.00045)]
        sol=linprog(np.r_[cost,cost,1.],A_ub=A,b_ub=r,bounds=[(0,v) for v in np.r_[high,-low]]+[(.94,4.) if geo else (0.,12.)],method='highs')
        if not sol.success:hist.append([step,False,sol.message]);trust*=.5;continue
        dx=sol.x[:len(x)]-sol.x[len(x):-1];ok=False;trials=[]
        for a in (1.,.5,.25,.125,.0625,.03125):
            y=np.rint((x+a*dx)*2**37)/2**37;y[:f.gsize]=np.clip(y[:f.gsize],0,np.floor(.09*2**37)/2**37)
            nz=[d.price(y) for d in decks];val=np.max([summary(b) for b in nz],axis=0);mo=np.min([b[2] for b in nz],axis=0)
            trials.append([a,*val,*mo])
            if min(mo[:2])<.3005 or mo[2]<.045:continue
            if (geo and val[0]<=cap+.00005 and max(val[1:])<max(old[1:])-3e-6) or (not geo and val[0]<old[0]-3e-6 and max(val[1:])<1):
                x=y;ok=True;break
        hist.append([step,ok,bool(geo),trials])
        if not ok:trust*=.55
    feet=np.unique(np.vstack([d.price(x)[1][:,1:].reshape(-1,2) for d in decks]),axis=0)
    del decks,w1,w2
    held=Deck(f,np.r_[f.time,(f.time[:-1]+f.time[1:])/2,(np.arange(37)+.417)/37],(63,73),.829,feet)
    h0=held.price(f.z0,diagnose=True);h1=held.price(x,diagnose=True);g,v=f.unpack(x)
    np.savez_compressed(out/'convex_hull_initial_embedding_and_actual_rational_world_interior_corrections.npz',gamma=g,interior=v,tau=f.tau,gshape=f.gshape,vshape=f.vshape,keep=f.keep,shifts=SHIFTS,
        parent_weights=f.weights,material_marks=f.marks,initial_and_final_stats=[h0[0],h1[0]],initial_and_final_periods_and_mode=[h0[-1],h1[-1]],all_active_sites=h1[1])
    result=dict(accepted=sum(int(i[1]) for i in hist),world_controls=f.vsize,initial_hull_controls=f.gsize,all_nonnegative=bool(g.min()>=0),
        maximum_pointwise_sum_bound=float(g.sum(axis=0).max()),maximum_coefficient=float(abs(x).max()),initial_geometric_change_norm=float(np.linalg.norm(g)),world_interior_change_norm=float(np.linalg.norm(v)),
        fd=float(fd),independent_times=len(held.times),independent_points=len(held.q),initial_target='actual full induced metric of the changed initial surface',
        initial_parent=summary(h0).tolist(),actual_changed=summary(h1).tolist(),endpoint_witness=h1[2],true_initial_diameter_upper='26326432727/1e10 from convex-hull containment',
        two_period_and_mode_ranges_before=np.ptp(h0[-1][:,1:],axis=0).tolist(),two_period_and_mode_ranges_after=np.ptp(h1[-1][:,1:],axis=0).tolist(),history=hist)
    report(out,'joint-changing-embedded-initial-metric-and-hull-diameter-preserving-world-shape.json',result)
    print('actual-initial-hull-joint-world',{k:v for k,v in result.items() if k!='history'},flush=True)
if __name__=='__main__':main()
