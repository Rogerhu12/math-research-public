"""Restore a reserve at every physical time without changing the marked conformal class."""
from pathlib import Path
import json,itertools
import numpy as np
from scipy.optimize import linprog
import geometry as E
from density_mob import Family,grid,data,norm,tr
from mobius import coordinates,image,extrema
from sections import signed_witness
def interp(t,knots,c):return np.array([np.interp(t,knots,q) for q in c.T])
class Fields:
    def __init__(self,W,rr,A0=None):
        self.X=W[:,0];self.J,self.N,_,kul,_=data(W);self.A=self.J.mean() if A0 is None else A0
        self.ext=extrema(self.X,self.N,kul);self.cur=kul;self.r=rr
    def at(self,b,derivative=False):
        X,N=self.X,self.N;D,db=coordinates(b,X);wt=self.J/D**2;s=np.sqrt(self.A/wt.mean());dl=np.average(db/D[:,None],axis=0,weights=wt)
        B=2*((b@b)*X-b);sign=np.array([1.,-1.]);rn=(B*N).sum(1)
        q=self.r*(self.ext*D[:,None]+rn[:,None]*sign)/s
        fc=self.r*abs(self.cur*D[:,None]+rn[:,None])/s
        if not derivative:return float(q.max()),float(fc.max()),s
        idx,j=np.unravel_index(np.argpartition(q.ravel(),-180)[-180:],q.shape)
        dn=2*(2*(X[idx]*N[idx]).sum(1)[:,None]*b-N[idx]);dq=(self.ext[idx,j,None]*db[idx]+sign[j,None]*dn)*self.r/s-q[idx,j,None]*dl
        return q[idx,j],dq
def repair(st,b,minimum):
    q0=st.at(b)[0];events=[];trust=.006
    for k in range(10):
        q,dq=st.at(b,True)
        if q.max()<minimum:break
        # Minimal coordinate displacement beyond the indicated geometry reserve. The epigraph also permits unpayable stations to report their optimum.
        cost=np.r_[np.zeros(3),1.,.025*np.ones(3)]
        AA=np.block([[dq,-np.ones((len(q),1)),np.zeros((len(q),3))],
                     [np.eye(3),np.zeros((3,1)),-np.eye(3)],[-np.eye(3),np.zeros((3,1)),-np.eye(3)]])
        lp=linprog(cost,A_ub=AA,b_ub=np.r_[-q,np.zeros(6)],bounds=[(max(-trust,-.048-v),min(trust,.048-v)) for v in b]+[(minimum-.0001,1.02)]+[(0,None)]*3,method='highs')
        if not lp.success:trust*=.6;continue
        for alpha in (1.,.5,.25,.125,.06):
            z=b+alpha*lp.x[:3];q1=st.at(z)[0]
            if q1<q.max()-1e-8:b=z;events.append([k,alpha,q1]);break
        else:trust*=.58
    return b,[q0,st.at(b)[0],len(events)]
def marked(fam,t,shift,b,scale,z):return scale*image(E.Basis(z+shift,81,89,0).jets(fam.at(t))[:,0],b)
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);fam=Family(p)
    prev=np.load(p/'physical-conformal-and-harmonic-translation-every-control.npz')
    oldt=prev['times'];oldc=prev['coeff'];cap=float(prev['diameter_cap']);r=cap/10
    prior=np.array(json.loads((p/'actual-physical-conformal-regional-area-controls-and-tube.json').read_text())[1])
    bad=prior[:,1]>.9965
    tt=np.unique(np.r_[oldt,prior[bad,0],np.arange(65)/64]);dst=[]
    B=E.Basis(grid(127,137,.231).reshape(-1,2),81,89,2);A0=None;desc=[]
    for i,t in enumerate(tt):
        C=fam.at(t);q=interp(t,oldt,oldc);st=Fields(B.jets(C),r,A0)
        if A0 is None:A0=st.A
        if t==0:stat=[st.at(q[:3])[0]]*2+[0]
        else:
            b,stat=repair(st,q[:3],.9956);q[:3]=b
        dst.append(q);desc.append([t,*stat])
        if i%24==0:print('restore actual all-period physical shape',i,t,stat,flush=True)
    dst=np.array(dst);np.savez_compressed(o/'geometry-reserved-canonical-conformal-controls.npz',times=tt,coeff=dst,diameter_cap=cap)
    ht=np.unique(np.r_[tt,(tt[:-1]+tt[1:])/2,prior[:,0],np.arange(121)/120])
    B=E.Basis(grid(169,179,.378).reshape(-1,2),81,89,2);A0=None;z=grid(51,57,.323).reshape(-1,2);rows=[];density=[]
    for i,t in enumerate(ht):
        C=fam.at(t);q=interp(t,tt,dst);st=Fields(B.jets(C),r,A0)
        if A0 is None:A0=st.A
        bo,fc,sc=st.at(q[:3]);W=E.Basis(z+q[3:],81,89,1).jets(C);X=W[:,0];D,_=coordinates(q[:3],X)
        rho=sc**2*norm(np.cross(W[:,1],W[:,2]))/D**2;density.append(np.log(rho))
        rows.append([t,bo,fc,sc])
        if t==0:first=sc*image(X,q[:3])
        if t==1:
            last=sc*image(X,q[:3]);w=[signed_witness(first,last,sg) for sg in (1,-1)]
    a=np.array(rows);dd=np.ptp(np.array(density),axis=0)
    out=dict(work=np.array(desc)[:,1:3].max(0).tolist(),held_times=len(ht),held_max=a[:,1:3].max(0).tolist(),held_worst=a[a[:,1:3].argmax(0),0].tolist(),
        max_parameter=float(norm(dst[:,:3]).max()),active_repair_times=int(sum(d[-1]>0 for d in desc)),signed=[v['lower']/cap for v in w],
        logdensity_range=float(dd.max()),density_relative=float(np.tanh(.5*dd.max())),r=r)
    print('complete distinct physical conformal reserve before true Newton transfer',out,flush=True)
    np.savez_compressed(o/'retained-canonical-witness-labels.npz',labels=z,source=first,terminal=last)
    (o/'independent-canonical-reserve-tube-and-physical-marks.json').write_text(json.dumps([out,rows,desc,w],default=lambda x:x.item()))
if __name__=='__main__':main()
