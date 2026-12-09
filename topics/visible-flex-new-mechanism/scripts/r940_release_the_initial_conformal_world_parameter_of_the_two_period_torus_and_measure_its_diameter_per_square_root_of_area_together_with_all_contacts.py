"""Release the initial Mobius parameter. Measure the physical scale-invariant diameter and all tube tests together, with actual common signed endpoint witnesses."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import minimize
from scipy.spatial import ConvexHull,distance
from period_return_before_conformal_area import ReturnedWorld
from conformal_equal_area_physical_family import qval,move
from period_focal_repair import Bank,CAP,mix
from physical_ridge_work import signed
from canonical_joint_normal import report

def diameter(X):
    v=ConvexHull(X).vertices
    K=distance.cdist(X[v],X[v]);i,j=np.unravel_index(np.argmax(K),K.shape)
    return float(K[i,j]),int(v[i]),int(v[j])

def raw_initial_pairs(X):
    n=1500;j=np.arange(n);a=2*np.pi*j/((1+np.sqrt(5))/2);z=1-(2*j+1)/n
    u=np.column_stack((np.sqrt(1-z*z)*np.cos(a),np.sqrt(1-z*z)*np.sin(a),z));pairs=[]
    for b in (np.zeros(3),np.array([.05,0,0]),np.array([-.05,0,0]),np.array([0,.05,0]),np.array([0,-.05,0]),np.array([0,0,.05]),np.array([0,0,-.05])):
        y=move(X,b,1.)
        for i in range(0,n,100):
            h=y@u[i:i+100].T
            pairs.extend(zip(np.argmin(h,axis=0).tolist(),np.argmax(h,axis=0).tolist()))
    return np.unique(np.sort(pairs,axis=1),axis=0)

class Prices:
    def __init__(self,w,bank,z,power):
        self.bk=bank;self.old=z;self.power=power;self.X=bank.banks[0][0];self.pairs=raw_initial_pairs(self.X)
        self.x0,self.x1=bank.marks;self.t=bank.ts;self.base=np.stack([mix(t,z['knots'],z['mob']) for t in self.t])
        self.lam=np.maximum(0,1-self.t/power)**3
        self.active=[]
        for X,N,rho,k,ball,e in bank.banks:
            # One fixed index set per true time, containing different current
            # curvature signs, both signed balls and all directional extrema.
            cols=np.c_[k,-k,ball,-ball,e,-e,X,-X,N,-N]
            self.active.append(np.unique(np.argsort(cols,axis=0)[-8:].ravel()))
        self.baseD=diameter(self.X)[0];self.bound_gap=CAP-self.baseD
        if self.bound_gap < -1e-8:raise ArithmeticError('initial mesh conflicts with predecessor diameter')
        self.probes=[]
        for i,(X,N,rho,k,ball,e) in enumerate(bank.banks):
            R=np.sum(X*X,axis=1);c=self.base[i];q=1-2*X@c+R*(c@c);self.probes.append((R,q,-2*X+2*R[:,None]*c))
    def eval(self,beta,allpoints=False):
        X=self.X;ii,jj=self.pairs.T;den=qval(X,beta)[0]
        dist=np.linalg.norm(X[ii]-X[jj],axis=1)/np.sqrt(den[ii]*den[jj])
        if allpoints:
            d,i,j=diameter(move(X,beta,1.));self.pairs=np.unique(np.vstack((self.pairs,np.sort([i,j]))),axis=0)
        else:d=float(max(dist))
        # One regression allowance. The proof of the old diameter upper
        # bound is special to beta=0 and does not transfer to this estimate.
        tentative=d+max(0.,self.bound_gap)
        A0=(self.bk.banks[0][2][:self.bk.count]/den[:self.bk.count]**2).mean()
        result=[];mark=[]
        for i,(X,N,rho,k,ball,e) in enumerate(self.bk.banks):
            b=self.base[i]+self.lam[i]*beta
            R,q0,dq=self.probes[i];l=self.lam[i];q=q0+l*(dq@beta)+l*l*R*(beta@beta) if l else q0
            A=(rho[:self.bk.count]/q[:self.bk.count]**2).mean();s=np.sqrt(A0/A)
            ids=slice(None) if allpoints else self.active[i]
            shift=2*N[ids]@b-2*(b@b)*np.sum(N[ids]*X[ids],axis=1)
            f=np.max(abs(q[ids,None]*k[ids]-shift[:,None]))*tentative/(10*s)
            l=np.max(abs(q[ids,None]*ball[ids]-shift[:,None]))*tentative/(10*s)
            g=np.max(abs(e[ids]*(s/q[ids])[:,None]**2-1))
            result.append([self.t[i],s,g,f,l])
            if self.t[i] in (0.,1.):mark.append(move(self.bk.marks[len(mark)],b,s))
        sig=np.array([signed(*mark,r)[0]/tentative for r in self.bk.meas])
        return np.array(result),sig,d,tentative,A0
    def optimize(self):
        b=np.zeros(3);hist=[]
        for rep in range(4):
            before,_,_,_,_=self.eval(b,True);goal=max(.415,before[:,2].max()+.002)
            def con(z):
                v,s,d,cap,A=self.eval(z[:3]);return np.r_[z[3]-v[:,3:5].ravel(),(s-.3004)*3,(goal-v[:,2]),.078**2-z[:3]@z[:3]]
            rs=minimize(lambda v:v[3],np.r_[b,before[:,3:5].max()+.001],constraints=[dict(type='ineq',fun=con)],
                bounds=[(-.077,.077)]*3+[(.94,1.08)],method='SLSQP',options={'maxiter':70,'ftol':2e-10,'disp':False})
            proposal=np.rint(rs.x[:3]*2**38)/2**38
            # Add the real attaining points, then re-evaluate on the full bank.
            vals,sg,d,dc,A=self.eval(proposal,True);r=vals[:,3:5].max()
            hist.append(dict(iteration=rep,b=proposal.tolist(),ratio=float(r),spectrum=float(vals[:,2].max()),
                signed=sg.tolist(),diameter=d,effective_diameter_estimate=dc,area=A,feasible=bool(rs.success),solver=rs.message))
            if r<before[:,3:5].max() and sg.min()>.3003:b=proposal
            for i,(X,N,rho,k,ball,e) in enumerate(self.bk.banks):
                c=self.base[i]+self.lam[i]*proposal;q=qval(X,c)[0];off=2*N@c-2*(c@c)*np.sum(N*X,axis=1)
                values=np.abs(q[:,None]*np.c_[k,ball]-off[:,None]);ids=np.argsort(values,axis=0)[-10:].ravel()
                self.active[i]=np.unique(np.r_[self.active[i],ids])
        return b,hist

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);w=ReturnedWorld(p)
    z=np.load(p/'initial_diameter_preserving_period_return_with_focal_recovery_and_new_feet.npz')
    w.saved.update({float(t):c.copy() for t,c in zip(z['tref'],z['affine'])})
    rec=json.loads((p/'two-stronger-registered-witnesses-on-the-actual-canonical-physical-parent.json').read_text())['measures']
    feet=np.vstack((z['independent_focal_feet'],z['work_focal_feet']))
    ts=np.unique(np.r_[0,1,feet[:,0],(np.arange(23)+.539)/23]);verts=feet[:,2:4]
    work=Bank(w,(67,73),ts,.373,verts,rec);allrows=[];optimal=None
    for cut in (.28,.60,1.30):
        P=Prices(w,work,z,cut);b,h=P.optimize();v,s,d,cap,A=P.eval(b,True);score=v[:,3:5].max()
        allrows.append(dict(cut=cut,history=h,b=b.tolist(),peak=float(score)))
        if optimal is None or score<optimal[0]:optimal=(score,cut,b)
    _,cut,b=optimal;del work,P
    qp=np.unique(np.r_[0,1,feet[:,0],(np.arange(42)+.233)/42]);held=Bank(w,(91,101),qp,.691,verts,rec)
    P=Prices(w,held,z,cut);base,m0,di,dc0,A0=P.eval(np.zeros(3),True)
    after,m1,d,dc,A=P.eval(b,True);ans=dict(work=allrows,cut=cut,parameter=b.tolist(),
        initial_observed_diameter=[di,d],initial_area_quadrature=[A0,A],observed_diameter_over_root_area=[di/np.sqrt(A0),d/np.sqrt(A)],
        same_grid_parent_contact=base[:,2:5].max(axis=0).tolist(),same_grid_new_contact=after[:,2:5].max(axis=0).tolist(),held_signed=m1.tolist(),
        held_probe_diameter_allowance=P.bound_gap,held_candidate_diameter_upper_estimate=dc,realized_material_areas_equal_by_integral=True,
        directed_diameter_status='only beta zero has previously proved CAP; current changed initial shape still requires a directed full diameter bound')
    np.savez_compressed(o/'released_initial_world_conformal_diameter_area_tube_repricing.npz',beta=b,cut=cut,held=after,parent=base,physical_initial=move(P.X,b,1.))
    report(o,'release-initial-world-conformal-parameter-under-the-actual-diameter-area-and-focal-gauge.json',ans);print('initial world release and complete preliminary new gauge',ans,flush=True)
if __name__=='__main__':main()
