"""Directly change the true fixed-tensor peaks in the attained quartic world and material chart."""
from pathlib import Path
import json
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from harmonic_world import grid
from density_mob import data
from normal_density import transform
import geometry as E
import simultaneous_positive_material_and_disjoint_cartesian_quartic_world as joint
import disjoint_full_linear_world_jets_on_the_actual_quartic_torus as reach
from accepted_complete_quartic_anchor_world_for_local_changes import ID,ZIP

old=joint.prior;op=joint.op;mat=joint.mat
OUT='full_first_jet_world_repairs_of_the_true_quartic_tensor_peaks.json'
PAR='attained_disjoint_ambient_first_jets_at_the_registered_quartic_metric_peaks.npz'


def load(p):
    i,z=joint.ID,joint.ZIP
    try:
        joint.ID,joint.ZIP=ID,ZIP
        T,C,parent,oldrow,controls,fam,nodes,base,ci,chosen,earlier=joint.recover(p)
    finally:joint.ID,joint.ZIP=i,z
    rec=json.loads((p/joint.OUT).read_text());a=rec['choice'] or 0
    if not rec['finished'] or rec['source']!=i or rec['parent_physical']!=chosen:raise ArithmeticError('different physical parent')
    with np.load(p/joint.PAR,allow_pickle=False) as f:
        if (not np.array_equal(nodes,f['clock']) or not np.array_equal(C,f['initial_pole_clock']) or int(f['world_den'])!=op.DEN
            or int(f['material_den'])!=mat.DEN or not np.array_equal(f['centers'],ci)):raise ArithmeticError('different material and physical basis')
        W=f['world'][a].copy();M=f['material'][a].copy();labels=f['labels'].copy()
    return T,C,controls,fam,nodes,W,M,ci,mat.FixedMarks(labels),rec['endpoint'][a],oldrow,int(a)


class Phase:
    def __init__(self,s,p,ci,W0,clock,ms,world,fs):
        self.s=s;self.t=s.t;self.p=p;self.ci=ci;self.chart=ms[0]
        self.co=joint.interp(s.t,clock,world/op.DEN);self.cm=joint.interp(s.t,clock,ms[1]/mat.DEN)
        self.extra=s.at(p)['scale'];self.oldworld=op.World(s,p,ci,old.R,s.ref[2],fs,0.)
        w=self.oldworld.changed(self.co);ar=np.linalg.norm(np.cross(w[:,1],w[:,2]),axis=1).mean()
        self.scale=np.sqrt(s.ref[1]/ar);self.w=self.scale*w
        self.refx=W0 if W0 is not None else lambda q:reference(s,q)
    def registered(self,q):
        x,J=self.chart.warp(q,self.cm);w=self.scale*joint.eval_at(self.s,self.p,self.extra,self.ci,self.co,x)
        return w,J,self.refx(q)


def reference(s,q):
    w=E.Basis(q+s.material_shift,81,89,2).jets(s.original_spline)
    t=(transform(w@s.return_matrix.T,s.old_pole)*s.old_scale)[:,1:3]
    return t@t.swapaxes(1,2)


def load_time(t,kn,bank,W):
    pieces=[];ix=[]
    for j,h in reach.knots(t,kn):
        if h:
            b=h*reach.basis(W,*bank[j]);pieces.append(b)
            ix.extend(j*b.shape[2]+np.arange(b.shape[2]))
    return np.concatenate(pieces,axis=2),np.asarray(ix)


def support(total,rows,trust,mu,strict_end):
    cap=total+5;b=[];r=[];c=[];v=[]
    baseline=rows[0][1];span=np.maximum(np.ptp(np.array([x[1] for x in rows]),axis=0),[.002,.001,.001,.003,.003])
    def add(ids,coeff,k,offset):
        j=len(b);mask=coeff!=0
        r.extend([j]*int(mask.sum()));c.extend(ids[mask]);v.extend(coeff[mask])
        r.append(j);c.append(total+k);v.append(-1.);b.append(float(offset))
    for ids,val,der,cuts in rows:
        for A,y,k in cuts:
            for a,z in zip(A,y):add(ids,a,k,(.9996 if k==4 else 0.)-z)
        for j in range(5):
            k=1 if j<2 else 2 if j==2 else 3
            for sg in (-1.,1.):add(ids,sg*der[j]/span[j],k,-sg*(val[j]-baseline[j])/span[j])
    roots=2*reach.SITES
    bounds=[(0.,0.) if i<roots or (strict_end and i>=total-roots) else (-trust,trust) for i in range(total)]
    sol=linprog(np.r_[np.zeros(total),1.,mu,.4*mu,.4*mu,50.],A_ub=coo_matrix((v,(r,c)),shape=(len(b),cap)).tocsr(),b_ub=b,
                bounds=bounds+[(0,None)]*4+[(0.,.004)],method='highs')
    return (sol.x[:total].reshape(-1,roots) if sol.success else None),dict(status=int(sol.status),rows=len(b),weight=mu,trust=trust,fixed_terminal=strict_end)


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    T,C,controls,fam,clock,W,M,ci,mk,ep,oldrow,ix=load(p)
    kn=np.unique(np.r_[clock,T[::5],T[-1]]);sh=(33,39);need=np.unique(np.r_[kn,(kn[1:]+kn[:-1])/2])
    q=grid(39,45,.291).reshape(-1,2);refx=None;bank=[];qs=[]
    for s,b in old.frames(fam,controls,T,C,kn,sh):
        phase=Phase(s,b,ci,refx,clock,(mk,M),W,sh)
        if refx is None:refx=phase.refx
        world,J,G=phase.registered(q);cc,L,ids=reach.sites(world,J@world[:,1:3],G)
        bank.append((cc,L));qs.extend(q[ids])
    q=np.vstack((q,np.array(qs),mk.q));rows=[];rho=np.nextafter(ep['D_upper']/10,np.inf)
    fd=[];target=refx(q)
    for s,b in old.frames(fam,controls,T,C,need,sh):
        st=Phase(s,b,ci,refx,clock,(mk,M),W,sh);world,J,_=st.registered(q);V,ids=load_time(s.t,kn,bank,st.w)
        Vr,ids2=load_time(s.t,kn,bank,world)
        if not np.array_equal(ids,ids2):raise ArithmeticError('different time supports')
        law,d,dl,geometry=reach.loads(st.w,V,sh,rho)
        metric=reach.normal_load(world,Vr,target,J,1.,dl)
        rows.append((ids,law,d,metric+geometry))
        if len(rows) in (2,9):
            u=np.cos(np.arange(len(ids))+.19);u/=np.linalg.norm(u);vv=reach.contract(V,u);eps=2.**-15
            delta=(op.moments_and_loads(st.w+eps*vv,sh,False)[0]-op.moments_and_loads(st.w-eps*vv,sh,False)[0])/(2*eps)
            err=float(max(abs(delta-d@u)));fd.append([s.t,err])
            if err>3.e-6:raise ArithmeticError(('world derivative',s.t,err))
    # Original terminal sup from its complete raw support, followed by the resolved world displacement.
    marks=old.marks;raw=old.first.bounds_for_old_parent()[-1][-1];b=marks.upper_sqrt(sum(F(int(x),old.first.DEN)**2 for x in C[-1]))
    radius=F(oldrow['scale_bounds'][3])*raw/(1-raw*b)+F(ep['terminal_motion_upper'])
    def lower(x):return float(np.nextafter(float(x),-np.inf))
    def proof(coeff):
        m=[reach.sup_bound(c,L) for c,(_,L) in zip(coeff,bank)]
        a=max(m);end=m[-1];r=F(ep['guaranteed_reach'])
        if a>=1:return None
        motion=(end*reach.R/4+end*radius)/(1-end)
        sign=[[sg,lower(F(v)-motion/F(ep['D_lower']))] for sg,v in ep['signed']]
        out=dict(D_upper=ep['D_upper'],D_lower=ep['D_lower'],signed=sign,image=lower(F(ep['image'])-motion),
                 R=lower(r*(1-a)**2/((1+a)*(1+a+12*a*r/reach.R))),terminal_shift=float(np.nextafter(float(motion),np.inf)))
        out['valid']=min(v for _,v in sign)>.3 and out['image']>0
        return out
    shape=(len(kn),2*reach.SITES);candidates=[np.zeros(shape,np.int64)];pr=[proof(candidates[0])];des=['base'];lp=[]
    for trust,mu,endfreeze in [(.018,.018,True),(.045,.045,True),(.04,.025,False),(.12,.012,False)]:
        z,rec=support(np.prod(shape),rows,trust,mu,endfreeze);lp.append(rec)
        if z is None:continue
        for h in (1.,.5,.25):
            c=np.rint(h*reach.DEN*z).astype(np.int64)
            if any(np.array_equal(c,y) for y in candidates):continue
            e=proof(c)
            if e is not None and e['valid']:pr.append(e);candidates.append(c);des.append((len(lp)-1,h))
    Cp=np.stack([a for a,_ in bank]);Lp=np.stack([b for _,b in bank])
    np.savez_compressed(o/PAR,bank=candidates,centers=Cp,operators=Lp,knots=kn,den=reach.DEN,source=ID,original=ix)
    fs=(49,55);points=np.vstack((grid(61,67,.475).reshape(-1,2),q,grid(31,37,.717).reshape(-1,2),mk.q))
    fine=np.unique(np.r_[T,kn,need,(np.arange(73)+.219)/73]);cost=np.zeros((len(candidates),10));ref=refx(points)
    S=dict(finished=False,choice=None,source=ID,zip=ZIP,parent_index=ix,proof=pr,grids=[len(fine),len(points),*fs],programs=lp,fd=fd,labels=des)
    for k,(s,b) in enumerate(old.frames(fam,controls,T,C,fine,fs)):
        phase=Phase(s,b,ci,refx,clock,(mk,M),W,fs);A,J,_=phase.registered(points)
        V,ids=load_time(s.t,kn,bank,phase.w);Vr,ids2=load_time(s.t,kn,bank,A)
        L=np.linalg.inv(np.linalg.cholesky(ref));z=[]
        for i,c in enumerate(candidates):
            u=c.ravel()[ids]/reach.DEN;phys=phase.w+reach.contract(V,u)
            measure,N,G,cur,_=data(phys);scale=np.sqrt(s.ref[1]/measure.mean())
            Treg=L@(J@(A[:,1:3]+reach.contract(Vr[:,1:3],u)))*scale;e=np.linalg.eigvalsh(Treg@Treg.swapaxes(1,2))
            feet=op.extrema(phys[:,0],N,cur).max(0);value=op.moments_and_loads(phys,fs,False)[0]
            z.append(np.r_[1-e[:,0].min(),e[:,1].max()-1,rho*abs(cur).max()/scale,(rho/scale)*feet,value])
        z=np.asarray(z)
        if k==0:start=z[:,5:].copy()
        cost[:,:5]=np.maximum(cost[:,:5],z[:,:5]);cost[:,5:]=np.maximum(cost[:,5:],abs(z[:,5:]-start))
        if (k+1)%12==0:S.update(priced=k+1,maxima=cost.tolist());(o/OUT).write_text(json.dumps(S))
    feasible=[i for i in range(1,len(cost)) if max(cost[i,2:5])<1 and max(cost[i,:2])<max(cost[0,:2])-1.e-9]
    j=min(feasible,key=lambda i:max(cost[i,:2]),default=None);best=min(range(len(cost)),key=lambda i:max(cost[i,:2]))
    S.update(finished=True,choice=j,best=best,maxima=cost.tolist(),end_errors=abs(z[:,5:]-start).tolist(),feasible=feasible)
    (o/OUT).write_text(json.dumps(S))
    print('true disjoint first-jet world repairs for the closed quartic movie',ix,S['grids'],fd,'original',cost[0].tolist(),
          'accepted',j,None if j is None else [cost[j].tolist(),pr[j]],'best fixed tensor',best,cost[best].tolist(),flush=True)


if __name__=='__main__':main()
