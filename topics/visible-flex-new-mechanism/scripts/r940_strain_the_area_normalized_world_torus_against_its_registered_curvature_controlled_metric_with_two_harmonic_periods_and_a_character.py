"""Move the already area-normalized, twice reshaped torus against its
fifteen-step registered target and three actual harmonic invariants.
The initial raw world and the target metric are held fixed in this experiment.
"""
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import csr_matrix,hstack
from scipy.optimize import linprog
from actual_coupled_area_physics import (Whole,AreaGauge,patches_at,frame,material,
    chart,mix,spatial,CAP,RADIUS,time_pair,lift_inverse,report,broad_patch,bowl)
from registered_joint_three_metric_rows_and_harmonic_character import measured_intrinsic
from curvature_controlled_registered_area_torus import modes

TWICE='real_area_normalized_bounded_torus_with_fixed_curvature_compatible_intrinsic_tensor.npz'
GAUGED='all_time_anchored_material_and_curvature_controlled_common_density_on_the_exact_area_torus.npz'
SPEC=('kind','center','direction','quadratic_axis','width','axis')

def directional_jet(W,center,direction,support):
    """Complete two-jet of (d.(X-c)) times a compact ambient bump."""
    a=W@direction
    a[:,0]-=center@direction
    h=support
    out=a*h[:,0,None]+h*a[:,0,None]
    out[:,0]=a[:,0]*h[:,0]
    for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
        out[:,k]+=a[:,i]*h[:,j]+a[:,j]*h[:,i]
    return out

class Physical(Whole):
    def __init__(self,p):
        z=np.load(p/TWICE)
        self.oldtime=z['time'];self.physical=z['control'];self.oldspec=list(zip(*(z[v] for v in SPEC)))
        super().__init__(p)
        self.extra=np.unique(np.round(np.vstack((self.extra,z['feet'][:,1:3],z['feet'][:,3:5],z['feet'][:,5:7]))%1,10),axis=0)
        g=np.load(p/GAUGED);self.knots=g['knots'];self.gauge=g['material']+g['common']
        self.gshape=tuple(g['shape']);self.density=g['log_density_increment']
        q=material((229,247),.428)
        self.Ah=np.sqrt(np.linalg.det(self.B))*np.exp(self.logval(q)+modes(q)[0]@self.density).mean()
    def raw(self,t,q):
        return patches_at(super().raw(t,q),mix(t,self.oldtime,self.physical),self.oldspec)
    def target(self,t,q):
        w=self.w
        z,J=chart(q,mix(t,w.f.tp,w.f.R));z=(z-mix(t,w.f.tp,w.f.offset))%1
        for C,sh in ((mix(t,self.cs.tem,self.C),self.cs.shape),(mix(t,self.knots,self.gauge),self.gshape)):
            V,Vx,Vy=spatial(z,sh)
            J=(np.eye(2)+np.stack((Vx@C,Vy@C),axis=-1))@J;z=(z+V@C)%1
        log=self.logval(z)+modes(z)[0]@self.density
        return (J.transpose(0,2,1)@self.B@J)*(self.A0/self.Ah*np.exp(log))[:,None,None]
    def choose(self):
        q=material((33,39),.432);spots=[];peaks=[]
        for t in np.r_[0,1,(np.arange(23)+.317)/23]:
            W=self.raw(t,q);X=W[:,0];T=W[:,1:3];N,rho,G,k,d=frame(W)
            Q=np.linalg.inv(np.linalg.cholesky(self.target(t,q)));A=Q@T
            ev,V=np.linalg.eigh(A@A.transpose(0,2,1));sc=np.sqrt(self.A0/rho.mean())
            for k0 in (0,1):
                score=abs(sc**2*ev[:,k0]-1)
                for i in np.argsort(score)[-8:]:
                    axis=V[i,:,k0]@A[i];axis/=np.linalg.norm(axis)
                    spots.append((float(score[i]),t,X[i],axis,N[i]))
                for i in np.argsort(abs(k[:,k0]))[-6:]:
                    axis=d[i,:,k0]@T[i];axis/=np.linalg.norm(axis)
                    peaks.append((float(abs(k[i,k0])*RADIUS/sc),t,X[i],axis,N[i]))
        modeset=[]
        def distinct(records,count,spacing):
            kept=[]
            for rec in sorted(records,key=lambda z:-z[0]):
                if all(np.linalg.norm(rec[2]-old[2])>spacing for old in kept):kept.append(rec)
                if len(kept)>=count:break
            return kept
        sr=distinct(spots,25,.157);sk=distinct(peaks,18,.082)
        for _,t,c,a,n in sr:
            modeset.extend(((3,c,a,a,.44,0),(3,c,a,a,.76,0),(1,c,n,np.zeros(3),.64,0)))
        for _,t,c,a,n in sk:
            modeset.extend(((2,c,n,a,.165,0),(2,c,n,a,.26,0)))
        self.pc=modeset;self.kt=np.unique(np.r_[np.linspace(0,1,11),[s[1] for s in sr[:3]+sk[:3]]])
        return sr,sk

class Site(AreaGauge):
    def __init__(self,f,t,shape,offset,extra):
        self.t=t;self.shape=shape;q=material(shape,offset);self.n=len(q)
        marks=lift_inverse(f.w.at['anchors']+mix(t,f.w.f.tp,f.w.f.offset),mix(t,f.w.f.tp,f.w.f.R))[0] if t in (0,1) else np.empty((0,2))
        self.q=np.vstack((q,extra,marks));self.mark_ids=np.arange(len(self.q)-len(marks),len(self.q))
        self.W=f.raw(t,self.q);self.Q=np.linalg.inv(np.linalg.cholesky(f.target(t,self.q)))
        tree=cKDTree(self.W[:,0]);self.dr=[]
        for kind,c,n,a,h,_ in f.pc:
            ix=np.array(tree.query_ball_point(c,h),int);sl=self.W[ix]
            v=bowl(sl,c,a,h) if kind==2 else broad_patch(sl,c,h)
            if kind==3:v=directional_jet(sl,c,a,v)
            self.dr.append((ix,v,n))

class Exchange:
    def __init__(self,f,times,shape,offset,extra):
        self.f=f;self.nodes=[Site(f,t,shape,offset,extra) for t in sorted(set(times))]
    def weights(self,t,C):
        j,h=time_pair(t,self.f.kt)
        return (1-h)*C[j]+h*C[j+1],j,h
    def evaluate(self,C,der=False,geometry=False,metric_cap=1.,every=0):
        stat=[];feet=[];ends=[];rows=[];rhs=[];iv=[];n=C.shape[1]
        if not hasattr(self,'center'):
            n0=self.nodes[0];self.center=measured_intrinsic(n0.W[:n0.n,1:3],n0.shape,[],False)[:3]
        for i,s in enumerate(self.nodes):
            c,j,h=self.weights(s.t,C);z=s.eval(c,self.f.A0,der)
            stat.append([s.t,*z[0]]);feet.append([s.t,*z[2]])
            if s.t in (0,1):ends.append(z[1])
            sampled=every and (i%every==0 or i==len(self.nodes)-1)
            if sampled:
                v=measured_intrinsic(s.value(c)[:s.n,1:3],s.shape,s.dr,der)
                vals=v[0] if der else v;iv.append([s.t,*vals[:3]])
            if not der:continue
            local=z[3];b=z[4];k=z[5]
            E=-(k!='metric' if geometry else k=='metric').astype(float)
            bound=np.where(k=='metric',metric_cap if geometry else 0.,0. if geometry else .99994)
            if sampled and hasattr(self,'caps'):
                d=vals[:3]-self.center;Dj=v[1][:3]
                local=np.vstack((local,Dj,-Dj));b=np.r_[b,d,-d]
                E=np.r_[E,np.zeros(6)];bound=np.r_[bound,self.caps,self.caps]
            mat=np.zeros((len(E),C.size+1))
            mat[:,j*n:(j+1)*n]=(1-h)*local;mat[:,(j+1)*n:(j+2)*n]=h*local
            mat[:,-1]=E;rows.append(mat);rhs.append(bound-b)
        return (np.asarray(stat),np.array(feet),ends,np.array(iv),
                csr_matrix(np.vstack(rows)) if rows else None,np.concatenate(rhs) if rhs else None)

def extrema(z):return z[0][:,2:].max(axis=0)
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);f=Physical(p);sr,sk=f.choose()
    C=np.zeros((len(f.kt),len(f.pc)));train=Exchange(f,np.unique(np.r_[f.kt,(np.arange(19)+.337)/19]),(35,43),.369,f.extra)
    tr0=train.evaluate(C,every=4);ft=tr0[1];extra=np.unique(np.round(np.vstack((f.extra,ft[:,1:3],ft[:,3:5],ft[:,5:7]))%1,10),axis=0)
    watch=Exchange(f,np.unique(np.r_[0,1,(np.arange(29)+.767)/29]),(47,53),.681,extra)
    observations=[train,watch];sums=[];trust=1.
    for deck in observations:
        first=deck.evaluate(C,every=4);deck.caps=np.abs(first[3][:,1:]-deck.center).max(axis=0)+[.00006,.00006,.00012]
    for it in range(8):
        cur=[z.evaluate(C,every=4) for z in observations];worst=np.max([extrema(v) for v in cur],axis=0)
        geometry=max(worst[1:])>=.99996;mc=worst[0]+.0015
        zz=[z.evaluate(C,True,geometry,mc,every=4) for z in observations]
        from scipy.sparse import vstack
        mat=vstack([z[4] for z in zz],format='csr');rhs=np.concatenate([z[5] for z in zz])
        a=hstack([mat[:,:-1],-mat[:,:-1],mat[:,-1]],format='csr')
        lim=np.tile([.095 if k==2 else .020 if k==3 else .012 for k,*_ in f.pc],len(f.kt))*trust;lim[:len(f.pc)]=0
        cost=np.tile([1.e-5 if k==2 else .00025 if k==3 else .0006 for k,*_ in f.pc],len(f.kt))
        sol=linprog(np.r_[cost,cost,1],A_ub=a,b_ub=rhs,bounds=[(0,b) for b in np.r_[lim,lim]]+[(.94,1.10) if geometry else (0.,1.5)],method='highs')
        if not sol.success:sums.append(dict(iteration=it,status=sol.message));trust*=.5;continue
        delta=(sol.x[:C.size]-sol.x[C.size:-1]).reshape(C.shape);ok=False;trials=[]
        for h in (1.,.5,.25,.125,.0625,.03125):
            Y=np.rint((C+h*delta)*2**40)/2**40;ret=[z.evaluate(Y,every=4) for z in observations]
            high=np.max([extrema(v) for v in ret],axis=0)
            signs=np.min([f.signed17(v[2]) for v in ret],axis=0)
            cap_violation=max((np.abs(v[3][:,1:]-a.center)-a.caps).max() for v,a in zip(ret,observations))
            trials.append([h,*high,*signs,cap_violation])
            if cap_violation>1.e-7 or signs.min()<.30035:continue
            if (geometry and high[0]<=mc and max(high[1:])<max(worst[1:])-3e-7) or (not geometry and max(high[1:])<1 and high[0]<worst[0]-3e-7):
                C=Y;ok=True;break
        sums.append(dict(iteration=it,geometry=bool(geometry),accepted=ok,trials=trials))
        if not ok:trust*=.47
        if trust<.025:break
    caps=[v.caps.tolist() for v in observations];ft=np.vstack([v.evaluate(C)[1] for v in observations]);del train,watch,observations
    final=Exchange(f,np.r_[0,1,(np.arange(65)+.392)/65],(67,79),.817,np.vstack((extra,ft[:,1:3],ft[:,3:5],ft[:,5:7])))
    start=final.evaluate(C*0,every=3);end=final.evaluate(C,every=3)
    spec={k:np.asarray(v) for k,v in zip(SPEC,zip(*f.pc))}
    np.savez_compressed(o/'physically_strained_equal_area_torus_and_registered_curvature_controlled_reference.npz',time=f.kt,control=C,raw_price=end[0],feet=end[1],intrinsic=end[3],**spec)
    result=dict(accepted=sum(x.get('accepted',False) for x in sums),independent_times=len(end[0]),independent_sites=len(final.nodes[0].q),
      start=extrema(start).tolist(),end=extrema(end).tolist(),signed_terminal=f.signed17(end[2]).tolist(),
      independent_period_character_parent=np.ptp(start[3][:,1:],axis=0).tolist(),independent_period_character_end=np.ptp(end[3][:,1:],axis=0).tolist(),
      working_caps=caps,steps=sums,knots=f.kt.tolist(),physical_modes=len(f.pc),common_area_torus='true initial area used for both target and physical normalization; first world knot fixed')
    report(o,'registered-world-harmonic-and-curvature-exchange.json',result);print('registered-world-and-harmonic-exchange',result,flush=True)
if __name__=='__main__':main()
