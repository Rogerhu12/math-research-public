"""Reprice the saved eighteen-step physical field using a single radial metric on all grids."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from r940_continue_the_changed_elliptic_meridians_directly_from_the_true_shoulder_with_focal_support_and_full_angular_metric_cuts import Ellipse,Developed,ShoulderEnd,Bank,scores,summary,bestA

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());d=np.load(sys.argv[2]);old=np.load(sys.argv[3]);out=Path(sys.argv[4]);out.mkdir(exist_ok=True,parents=True)
    E=Ellipse(d['shape']);S=ShoulderEnd(E,Developed(d['meridian_arclength'],d['angle'],d['position_radial_jet']))
    P=old['base_coefficients'];hard=S.hard();cnt=cfg['radial_count'];nmode=cfg['angle_modes']
    # Both banks use this same fixed quadrature, defining one tensor at every continuous latitude.
    angles=np.linspace(0.,np.pi/2,65)
    au=np.unique(np.r_[angles,np.linspace(0,np.pi/2,39),(.227+np.arange(59))*np.pi/118])
    kk=np.arange(1,cnt+4)/(cnt+4)
    ss0=np.unique(np.r_[np.linspace(0,1,57),np.linspace(0,1,102),(.341+np.arange(98))/98,kk,
                        (kk[:,None]+np.array([-.002,.002,-.006,.006])[None,:]).ravel()])
    ss1=np.unique(np.r_[ss0,(.593+np.arange(207))/207])
    au1=np.unique(np.r_[au,(.733+np.arange(107))*np.pi/214])
    def bank(s,u):
        b=Bank(E,S,P,s,u,cnt,nmode);b.wgt[:]=0.;ids=np.searchsorted(u,angles)
        if np.max(abs(u[ids]-angles))>1.e-14:raise ValueError('missing angular tensor node')
        b.wgt[ids]=1/64;b.wgt[ids[[0,-1]]]=1/128
        return b
    b=bank(ss0,au);fine=bank(ss1,au1)
    x=old['physical_coefficients'].copy();D=float(old['D']);A=old['A'].copy()
    if len(x)!=len(b.cols):raise ValueError('source basis changed')
    records=[];hist=0;seen=[set() for _ in range(7)]
    def save(i,factor,reason):
        checks=[]
        for name,bank in [('including_all_previously_measured_feet',b),('independent_finer',fine)]:
            wf=bank.eval(x);v,ar=scores(wf,bank,D,A,hard);z=summary(v)
            checks.append(dict(bank=name,focal=max(z[:2])+.985,center_D=(z[2]+.999)*D,
                            support=.025-z[3],gram=max(z[4:6]),meridian_diff=z[6],area=ar))
        rec=dict(new_steps=i,factor=factor,reason=reason,D=D,A=A.tolist(),checks=checks)
        records.append(rec);print('ELLIPTIC_COMPLETE_KNOT_BANK',json.dumps(rec),flush=True)
        np.savez_compressed(out/'latest-complete-knot-checked-elliptic-sphere.npz',base_coefficients=P,
               physical_coefficients=x,D=D,A=A,shape=d['shape'],width=d['width'],radial_count=cnt,
               modes=nmode,quadrature_angles=angles,actual_radius_nodes=fine.s,angle_nodes=fine.u)
        (out/'summary.json').write_text(json.dumps(records,indent=2))
    save(0,0.,'restored actual eighteen-step field and increased the physical bank')
    hist=0
    for j in range(cfg['iterations']):
        w=b.eval(x);obs,ar=scores(w,b,D,A,hard);peaks=summary(obs)
        # Each shape direction is repriced on all original rows after a linear proposal.
        Id=[]
        for k,item in enumerate(obs):
            n=min(len(item),cfg['rows'] if k!=6 else 2)
            ind=np.argpartition(item,-n)[-n:]
            if seen[k]:ind=np.union1d(ind,np.fromiter(seen[k],int))
            Id.append(ind)
        val=np.concatenate([z[idx] for z,idx in zip(obs,Id)])
        def compressed(W,d,a):
            o,_=scores(W,b,d,a,hard)
            return np.concatenate([z[idx] for z,idx in zip(o,Id)])
        jac=[];delta=1.e-6
        for ix,(axis,col) in enumerate(b.cols):
            ww=w.copy();ww[:,:,:,axis]+=delta*col
            jac.append((compressed(ww,D,A)-val)/delta)
        for d0,da in [(delta,np.zeros(3)),(0.,np.array([delta,0,-delta])),(0.,np.array([0,delta,-delta]))]:
            jac.append((compressed(w,D+d0,A+da)-val)/delta)
        J=np.stack(jac,axis=1)
        rows=[];rhs=[];start=0
        cost=[16.,2.,1.]
        for k,idx in enumerate(Id):
            n=len(idx);block=np.zeros((n,3));block[:,0 if k<=3 else 1 if k<=5 else 2]=-1.
            rows.append(np.c_[J[start:start+n],block]);rhs.append(-val[start:start+n]-(.022 if k<2 else 0.));start+=n
        edge=np.zeros(J.shape[1]+3);edge[len(x)+1:len(x)+3]=1
        rows.append(edge[None,:]);rhs.append(np.array([A[2]-.04]))
        bound=[(-.025,.025)]*len(x)+[(max(-.035,9.38-D),min(.035,10.04-D)),
                     (max(-.22,.04-A[0]),.22),(max(-.22,.04-A[1]),.22)]+[(0,None)]*3
        objective=np.r_[np.zeros(J.shape[1]),cost]
        fit=linprog(objective,A_ub=np.vstack(rows),b_ub=np.concatenate(rhs),bounds=bound,method='highs')
        if not fit.success:
            print('ACTUAL_SOLVER_OUTCOME',fit.message,flush=True);break
        dx=fit.x[:len(x)];dd,da,db=fit.x[len(x):len(x)+3]
        def price(pp):return 16*max(0,pp[0]+.022,pp[1]+.022,*pp[2:4])+2*max(pp[4:6])+pp[6]
        base=price(peaks);accepted=False;before=sum(map(len,seen))
        for fac in .85,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625:
            trial=x+fac*dx;W=b.eval(trial);Di=D+fac*dd;Ai=A+fac*np.array([da,db,-da-db])
            nv,na=scores(W,b,Di,Ai,hard)
            if na<=.08 or price(summary(nv))>=base-1.e-7:
                for k in range(6):
                    ex=np.argpartition(nv[k],-4)[-4:]
                    seen[k].update(map(int,ex))
                continue
            x=trial;D=Di;A=bestA(W,hard,D);hist+=1;accepted=True;save(hist,fac,'physical line search');break
        if not accepted:
            print('NO_ACCEPTED_PHYSICAL_TRIAL',j,peaks,flush=True);
            if sum(map(len,seen))>before and j+1<cfg['iterations']:continue
            break
if __name__=='__main__':main()
