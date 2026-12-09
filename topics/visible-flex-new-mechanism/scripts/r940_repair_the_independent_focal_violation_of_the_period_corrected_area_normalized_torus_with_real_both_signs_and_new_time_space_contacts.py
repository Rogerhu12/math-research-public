"""Repair the independent focal failure on the physically returned family using its actual between-grid curvature, normal-ball and motion data."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from period_return_before_conformal_area import ReturnedWorld
from conformal_equal_area_physical_family import Set,bank,qval,move
from physical_ridge_work import signed
from wide_physical_endpoints import time_pair
from registered_wide_world import gfield
from canonical_joint_normal import material,report
from coordinate_accepted_torus import fullchart
from geometry import Basis

CAP=2.634433801231
RAD=float(np.nextafter(CAP/10.,np.inf))

def mix(t,tk,c):
    i,h=time_pair(t,tk)
    return (1-h)*c[i]+h*c[i+1]

def focal(W,b,s):
    X=W[:,0];T=W[:,1:3];N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    Q=np.linalg.inv(np.linalg.cholesky(T@T.transpose(0,2,1)))
    B=np.einsum('pijd,pd->pij',W[:,[3,4,4,5]].reshape(-1,2,2,3),N)
    k=np.linalg.eigvalsh(Q@B@Q.transpose(0,2,1))
    shift=2*N@b-2*(b@b)*np.sum(N*X,axis=1)
    val=(qval(X,b)[0][:,None]*k-shift[:,None])*RAD/s
    return np.max(abs(val),axis=1)

def refine(w,t,b,s,points,length):
    search=points.copy();delta=np.indices((3,3)).reshape(2,-1).T-1
    for i in range(6):
        trial=(search[:,None,:]+length*delta[None,:,:])%1
        raw=w.physical(t,trial.reshape(-1,2));v=focal(raw,b,s).reshape(len(points),9)
        k=np.argmax(v,axis=1);search=trial[np.arange(len(k)),k];length*=.36
    return search,v.max(axis=1)

class Bank(Set):
    def __init__(self,w,shape,times,off,extras,meas):
        self.ts=np.array(times);self.r=RAD;self.meas=meas;self.cap=CAP
        z=material(shape,off);self.count=len(z);self.q=z;self.banks=[];self.marks=[]
        pts=self.q
        if len(extras):
            from scipy.spatial import cKDTree
            tree=cKDTree(z,boxsize=1.)
            chosen=[]
            for x in extras:
                if tree.query(x)[0]>2e-5 and all(np.linalg.norm((x-a+.5)%1-.5)>2e-5 for a in chosen):chosen.append(x)
            pts=np.vstack((z,np.array(chosen).reshape(-1,2)))
        self.q=pts
        cache=w.chart(pts),[h.toarray() for h in Basis(pts,*w.shape,2).b]
        mx=fullchart(np.array(w.base.f.raw_marks),w.base.f.layers)[0]
        for t in self.ts:
            W=w.physical(t,pts,cache)
            y,J,_=w.yjet(t,pts);G,_=gfield(y,w.target['deviation'],w.gpar,False)
            Q=np.linalg.inv(np.linalg.cholesky(J.transpose(0,2,1)@G@J))
            self.banks.append(bank(W,J,Q,RAD))
            if t in (0.,1.):self.marks.append(w.physical(t,mx)[:,0])
        self.A0=self.banks[0][2][:self.count].mean()
    def hotspots(self,w,C,tk,count):
        pool=[]
        for i,t in enumerate(self.ts):
            X,N,_,K,_,_=self.banks[i];b=mix(t,tk,C)
            q,_,s,_=self.scales(i,b);off=2*N@b-2*(b@b)*np.sum(N*X,axis=1)
            v=np.max(abs((q[:,None]*K-off[:,None])*RAD/s),axis=1)
            k=np.argsort(v)[-5:]
            pool.append((np.max(v),i,k,s))
        out=[]
        for peak,i,k,s in sorted(pool,reverse=True,key=lambda row:row[0])[:count]:
            z,v=refine(w,self.ts[i],mix(self.ts[i],tk,C),s,self.q[k],.004)
            out.extend([[self.ts[i],float(u),*q] for q,u in zip(z,v)])
        return np.array(out)

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    original=np.load(p/'physically_returned_five_step_torus_with_independent_conformal_area_and_contact_response.npz')
    w=ReturnedWorld(p);w.saved.update({float(t):c.copy() for t,c in zip(original['tref'],original['affine'])})
    info=json.loads((p/'two-stronger-registered-witnesses-on-the-actual-canonical-physical-parent.json').read_text())['measures']
    old_knots=original['knots'];oldC=original['mob'];oo=original['held']
    tk=np.sort(np.unique(np.r_[old_knots,oo[np.argsort(oo[:,3])[-5:],0]]))
    # Inserting a smoothstep knot changes the in-between curve. The receiver
    # compares this new predictor to the previous physical family explicitly.
    C=np.stack([mix(t,old_knots,oldC) for t in tk])
    ix=np.argsort(oo[:,3])[-6:];oldbad=oo[ix,0]
    ts=np.unique(np.clip(np.r_[0,1,tk,oo[:,0],(np.arange(25)+.631)/25,oldbad-.004,oldbad+.004],0,1))
    origbank=Bank(w,(73,83),ts,.621,[],info)
    capture=origbank.hotspots(w,oldC,old_knots,12);parent,_m,_=origbank.evaluate(oldC,old_knots)
    del origbank
    # Add the actual worst interpolated feet as well as the saved competing
    # near-contact point pairs of the same five-step world.
    old=np.load(p/'between-grid-focal-and-ordered-ball-foot-search-on-the-five-step-physical-world.npz')['rows']
    ii=np.argsort(old[:,4])[-15:];extra=np.vstack((capture[:,2:4],old[ii,5:7],old[ii,7:9]))
    work=Bank(w,(67,77),ts,.118,extra,info)
    events=[];trust=.004;target=.99925
    def merit(r):
        return max(r[1:])+max(0,r[0]-.411)*4
    start,marks,_=work.evaluate(C,tk)
    for it in range(14):
        tab,marks,(a,b)=work.evaluate(C,tk,True);peaks=tab[:,2:5].max(axis=0);oldcost=merit(peaks)
        is_metric=a[:,-1]<-.5;rows=len(b)-len(marks);geom=(~is_metric)&(np.arange(len(b))<rows)
        rhs=b.copy();rhs[geom]+=target-.99993;rhs[is_metric]+=.411
        M=np.c_[a[:,:-1],-geom.astype(float)]
        v=linprog(np.r_[np.zeros(C.size),1.],A_ub=M,b_ub=rhs,bounds=[(0,0)]*3+
            [(max(-trust,-.04-x),min(trust,.04-x)) for x in C.ravel()[3:]]+[(0,.05)],method='highs')
        if not v.success:events.append(dict(iteration=it,lp=v.message));break
        used=False
        for h in (1,.5,.25,.125,.0625,.03125):
            c=np.rint((C+h*v.x[:-1].reshape(C.shape))*2**39)/2**39
            t,m,_=work.evaluate(c,tk);r=t[:,2:5].max(axis=0)
            if merit(r)<oldcost-1e-7 and min(m)>.30036:
                C=c;events.append(dict(iteration=it,scale=h,peaks=r.tolist(),marks=m.tolist()));used=True;break
        if not used:trust*=.52;events.append(dict(iteration=it,accepted=False))
        if used and max(events[-1]['peaks'][1:])<target-1e-5:break
    after,marks,_=work.evaluate(C,tk);newhot=work.hotspots(w,C,tk,12)
    ht=np.unique(np.r_[0,1,(np.arange(51)+.471)/51,newhot[:,0],oldbad])
    held=Bank(w,(101,109),ht,.764,np.vstack((extra,newhot[:,2:4])),info)
    end,ew,_=held.evaluate(C,tk);heldhot=held.hotspots(w,C,tk,12)
    jr=int(np.argmax(end[:,3]));hr=heldhot[np.argmax(heldhot[:,1])]
    print('geometry on independent localized feet',hr.tolist(),flush=True)
    np.savez_compressed(o/'initial_diameter_preserving_period_return_with_focal_recovery_and_new_feet.npz',tref=sorted(w.saved),
        affine=np.stack([w.saved[t] for t in sorted(w.saved)]),mob=C,knots=tk,work=after,held=end,
        original_focal_feet=capture,work_focal_feet=newhot,independent_focal_feet=heldhot)
    ans=dict(original_loaded_held_peak=oo[:,2:5].max(axis=0).tolist(),original_new_grid=parent[:,2:5].max(axis=0).tolist(),
        worst_original_localized=capture[np.argmax(capture[:,1])].tolist(),training_before=start[:,2:5].max(axis=0).tolist(),
        training_after=after[:,2:5].max(axis=0).tolist(),independent=end[:,2:5].max(axis=0).tolist(),independent_time_of_focal=float(ht[jr]),
        largest_localized_focal=hr.tolist(),signed=ew.tolist(),time_knots=tk.tolist(),working_times=len(ts),held_times=len(ht),
        added_material_feet=len(extra),events=events,frozen_initial=np.all(C[0]==0).item(),diameter_upper=CAP,radius=RAD)
    report(o,'repair-the-first-independent-period-returned-focal-violation-on-the-whole-torus.json',ans);print('true geometry recovery on the H-returned family',ans,flush=True)
if __name__=='__main__':main()
