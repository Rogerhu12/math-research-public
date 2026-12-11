"""Use both extremes of the fixed registered metric to change an already accepted spatial cubic torus."""
import json
from pathlib import Path
import numpy as np
from scipy.sparse import diags, hstack, vstack, kron, eye
from scipy.sparse.linalg import lsmr
import fit_trivariate_world_fields_to_the_attained_first_jet_quartic_torus as parent

PARENT=48886532622
ZIP='4f2377bc8dbbb183dea03ddb33113f78005a517ce0341c8e949179bcab051d8a'
OLD_REPORT=parent.OUT
OLD_FIELD=parent.PAR
REPORT='fixed_metric_and_signed_geometry_after_spectral_exchange_on_the_changed_spatial_quartic.json'
FIELDS='second_trivariate_quartic_world_fields_from_active_registered_eigenvectors.npz'
original_body=parent.prior.Actual
original_read=parent.read
saved={}

def restored(path):
    current=json.loads((path/'bound_complete_physical_parent.json').read_text())
    if (current['run'],current['sha256'])!=(PARENT,ZIP):
        raise ValueError('wrong trivariate physical parent')
    v=original_read(path)
    rec=json.loads((path/OLD_REPORT).read_text())
    choice=rec['selected'][1]
    if not rec['finished'] or choice!=5 or rec['selected'][0]!=choice:
        raise ValueError('both physical reference targets must have selected the fifth candidate')
    track,amplitude,material=rec['choices'][choice]
    with np.load(path/OLD_FIELD,allow_pickle=False) as z:
        if int(z['source'])!=48880777507 or int(z['den'])!=parent.volume.DEN:
            raise ValueError('wrong input field or physical control units')
        saved['knots']=z['knots'].copy()
        saved['field']=np.rint(amplitude*z['fields'][track]/16).astype(np.int64)
        saved['clock']=z['clock'].copy();saved['material']=z['material'].copy()
    values,kn,bank,coeff,selected,_,ct,clks,shape,labels,chart_id,earlier=v
    saved['use_chart']=material;saved['map']=parent.mat.FixedMarks(labels,tuple(map(int,shape)))
    return values,kn,bank,coeff,selected,rec['proof'][choice],ct,clks,shape,labels,chart_id,earlier

class Body:
    def __init__(self,*args):
        self.old=original_body(*args);self.base=self.old.base
        self.t=self.old.s.t;self.c=parent.mix(self.t,saved['knots'],saved['field'])/parent.volume.DEN
        self.raw=parent.volume.Trace(self.old.raw).add(self.old.raw,self.c)
    def registered(self,q):
        J0=None
        if saved['use_chart'] and self.t not in (0.,1.):
            a=4*self.t*(1-self.t)*parent.mix(self.t,saved['clock'],saved['material'])/parent.mat.DEN
            q,J0=saved['map'].warp(q,a)
        W,J,G=self.old.registered(q)
        return parent.volume.Trace(W).add(W,self.c),J if J0 is None else J0@J,G

def fit(W,L,t,smooth,penalty):
    vol=parent.volume
    if t==0:return np.zeros((vol.N,vol.N,vol.N,3),np.int64),[0.,0.]
    T=np.linalg.solve(L,W[:,1:3]);G=T@T.swapaxes(1,2)
    eig,vec=np.linalg.eigh(G);P=W.copy();P[:,1:3]=T
    grad=vol.Trace(P).rows[1:3]
    err=np.max(np.abs(eig-1),axis=1)
    peak=max(.001,float(err.max()))
    def row(a,b):
        basis=diags(a)@grad[0]+diags(b)@grad[1]
        d=a[:,None]*T[:,0]+b[:,None]*T[:,1]
        return hstack([diags(2*d[:,j])@basis for j in range(3)]).tocsr()
    ops=[];rhs=[]
    weights=np.sqrt((.008+(err/peak)**8)/len(W))
    directions=[(vec[:,0,0],vec[:,1,0]),(vec[:,0,1],vec[:,1,1]),
                ((vec[:,0,0]+vec[:,0,1])/np.sqrt(2),(vec[:,1,0]+vec[:,1,1])/np.sqrt(2))]
    for a,b in directions:
        K=row(a,b);e=1.-np.sum((a[:,None]*T[:,0]+b[:,None]*T[:,1])**2,axis=1)
        ops.append(diags(weights)@K);rhs.append(weights*e)
    A=vstack(ops).tocsr();rhs=np.concatenate(rhs)
    H=kron(eye(3),penalty,format='csr')
    K=vstack([A,np.sqrt(smooth)*H]).tocsr()
    c=lsmr(K,np.r_[rhs,np.zeros(H.shape[0])],damp=.003,atol=2e-7,btol=2e-7,maxiter=150)[0]
    return vol.cap(c.reshape(3,-1).T,t),[peak,float(np.sqrt(np.mean((A@c-rhs)**2)))]

if __name__=='__main__':
    parent.ID,parent.ZIP=PARENT,ZIP
    parent.read=restored;parent.prior.Actual=Body;parent.volume.fit=fit
    parent.OUT,parent.PAR=REPORT,FIELDS
    parent.run()
