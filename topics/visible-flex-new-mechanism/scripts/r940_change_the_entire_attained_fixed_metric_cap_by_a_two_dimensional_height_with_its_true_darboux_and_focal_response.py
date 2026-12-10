"""Move the complete attained cap vertically with a genuine angularly nonconstant height and the physical Darboux response."""
from pathlib import Path
from fractions import Fraction
import json
import sys
import numpy as np
from r940_release_the_two_horizontal_tangent_directions_of_the_attained_macro_cap_by_complete_height_dependent_plane_maps import (
    Parent,Map,Table,step,audit,test_columns,inverse_frame,err,report)
class Source(Parent):
    def __init__(self,root,aux):
        super().__init__(root,aux)
        h=report(aux,'horizontal-section-whole-world-audits.json')
        q=list(aux.rglob('selected-horizontal-section-movie.npz'))
        if len(q)!=1 or not h['selected']:raise ValueError('missing physically admitted horizontal field')
        a=np.load(q[0]);self.oldmap=Map(a['time'],a['spline'][-1]);self.C=a['coeff']
        if not np.array_equal(self.oldmap.knots,a['spline']) or bool(a['height_parent'])!=(self.height is not None):
            raise ValueError('wrong attained section geometry')
        self.hot=sum((v['extrema'] for j,v in h['records']),[])
    def evaluate(self,t,y,u):return self.oldmap.at(super().evaluate(t,y,u),t,self.C)

class Vertical(Map):
    def __init__(self,times,high):
        super().__init__(times,high)
        self.wave=np.array([[2.,0.],[2.,0.],[0.,2.],[0.,2.],[3.,2.],[3.,-2.],[-2.,3.],[-2.,-3.]])
        self.phase=np.array([0.,np.pi/2,0.,np.pi/2,.41,.78,1.13,1.61])
        self.shape=(len(self.t)-1,self.shape[1],len(self.wave));self.size=int(np.prod(self.shape));self.darboux_weight=.0012
    def pieces(self,X):
        b,d,h=self.basis(X[:,0,2]);sign=np.sign(X[:,0,2])[:,None];b,d,h=b*sign,d*sign,h*sign;angle=X[:,0,:2]@self.wave.T+self.phase
        phase=X[:,1:,:2]@self.wave.T
        f=np.cos(angle);g=-np.sin(angle);tang=phase[:,:2];xx=tang[:,0]**2;xy=tang[:,0]*tang[:,1];yy=tang[:,1]**2
        f1=g[:,None,:]*tang;f2=g[:,None,:]*phase[:,2:]-f[:,None,:]*np.stack((xx,xy,yy),1)
        Z=X[:,1:3,2];Z2=X[:,3:,2];zz=np.stack((Z[:,0]**2,Z[:,0]*Z[:,1],Z[:,1]**2),1)
        b1=Z[:,:,None]*d[:,None,:];b2=zz[:,:,None]*h[:,None,:]+Z2[:,:,None]*d[:,None,:]
        F=b[:,:,None]*f[:,None,:]
        T=b1[:,:,:,None]*f[:,None,None,:]+b[:,None,:,None]*f1[:,:,None,:]
        S=b2[:,:,:,None]*f[:,None,None,:]+b[:,None,:,None]*f2[:,:,None,:]
        for k,(i,j) in enumerate(((0,0),(0,1),(1,1))):
            S[:,k]+=b1[:,i,:,None]*f1[:,j,None,:]+b1[:,j,:,None]*f1[:,i,None,:]
        return np.concatenate((F[:,None],T,S),axis=1)
    def local(self,X,c,jet=None):
        out=np.zeros_like(X);out[:,:,2]=np.einsum('ntkf,kf->nt',self.pieces(X),c);return out
    def columns(self,X):
        q=self.pieces(X).reshape(len(X),6,-1);a=np.zeros((len(X),6,3,q.shape[-1]));a[:,:,2]=q;return a
    def monotonic(self,c,directed=False):
        co=np.zeros((len(self.t)-1,self.shape[1]+6,len(self.wave)));co[:,3:-3]=c
        width=self.knots[4:-1]-self.knots[1:-4]
        if not directed:return 1-np.max(np.sum(abs(3*np.diff(co,axis=1)/width[None,:,None]),axis=2))
        best=Fraction(0)
        for full in co:
            for i in range(len(full)-1):
                den=Fraction.from_float(float(self.knots[i+4]))-Fraction.from_float(float(self.knots[i+1]))
                rate=sum(3*abs(Fraction.from_float(float(b))-Fraction.from_float(float(a)))/den for a,b in zip(full[i],full[i+1]))
                best=max(best,rate)
        return float(np.nextafter(float(1-best),-np.inf))
def sym(H):return np.stack((H[:,0],H[:,1],H[:,1],H[:,2]),axis=1).reshape((len(H),2,2)+H.shape[2:])

class Equations(Table):
    def __init__(self,M,P,n,m,times,shift):
        super().__init__(M,P,n,m,times,shift)
        A=self.base[0];T=A[:,1:3];G=T@T.swapaxes(1,2)
        self.gamma=(A[:,3:]@T.swapaxes(1,2))@np.linalg.inv(G)
        N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
        B=sym((A[:,3:]*N[:,None,:]).sum(axis=2));self.K=np.linalg.det(self.L@B@self.L.swapaxes(1,2))
    def darboux(self,j,ids,Y,cols=None):
        L=self.L[ids];K=self.K[ids];A=self.gamma[ids];dz=Y[:,1:3,2];g=np.einsum('nij,nj->ni',L,dz)
        H=sym(Y[:,3:,2]-np.einsum('nsi,ni->ns',A,dz));H=L@H@L.swapaxes(1,2)
        w=np.maximum(1.,abs(K));res=(np.linalg.det(H)+K*((g*g).sum(axis=1)-1))/w
        if cols is None:return res
        J=cols[:,:,2,:];dH=sym(J[:,3:]-np.einsum('nsi,nik->nsk',A,J[:,1:3]))
        dH=np.einsum('nai,nijk,nbj->nabk',L,dH,L)
        adj=H.trace(axis1=1,axis2=2)[:,None,None]*np.eye(2)-H
        dg=np.einsum('nij,njk->nik',L,J[:,1:3])
        grad=(np.einsum('nij,nijk->nk',adj,dH)+2*K[:,None]*np.einsum('ni,nik->nk',g,dg))/w[:,None]
        return res,grad
    def equations(self,C):
        ids=np.arange(len(self.y));return np.stack([self.darboux(j,ids,self.P.at(x,t,C)) for j,(x,t) in enumerate(zip(self.base,self.ts))])
    def add_rows(self,C,active):
        rs=self.equations(C)
        for i,(x,q) in enumerate(zip(self.base,rs)):
            moving=np.flatnonzero((abs(x[:,0,2])>self.P.lo+.002)&(abs(x[:,0,2])<self.P.hi-.002))
            active[i].update(moving[np.argsort(abs(q[moving]))[-3:]].tolist())
        return rs


def main(root,aux,out):
    out.mkdir(exist_ok=True);M=Source(root,aux);P=Vertical(M.oldmap.t,M.oldmap.hi);C=np.zeros(P.shape)
    knots=P.t;ts=np.unique(np.r_[knots,(knots[:-1]+knots[1:])/2,.15975,.160194809375,.16125,.16248,.1631])
    W=Equations(M,P,18,29,knots,.319);H=Equations(M,P,24,37,ts,.671)
    gate=test_columns(M,P,W.base[-1][::max(1,len(W.y)//27)])
    idx=np.arange(0,len(W.y),max(1,len(W.y)//47));X=W.base[-1][idx];J=P.columns(X)
    dz=np.random.default_rng(617).normal(size=P.shape[1:])*.0007;V=P.local(X,dz)
    ep=1e-4;r,jac=W.darboux(-1,idx,X,J)
    check=(W.darboux(-1,idx,X+ep*V)-W.darboux(-1,idx,X-ep*V))/(2*ep);pred=jac@dz.ravel()
    dgate=float(np.max(abs(check-pred))/max(1.,np.max(abs(pred))))
    if dgate>2e-6:raise ValueError(('full covariant Darboux differential',dgate))
    h1=W.extrema(C,5);h2=H.extrema(C,3);W.add_rows(C,h1);H.add_rows(C,h2)
    def combine(A,B):
        a=W.peak(A);b=H.peak(B);return [max(a[0],b[0]),max(a[1],b[1]),min(a[2],b[2])]
    base=combine(W.price(C),H.price(C));cur=base;trust=.0035;series=[C.copy()];hist=[]
    print('ACTUAL COMPLETE HEIGHT PARENT FROM SECTION STEP',M.oldmap.shape,base,'RESPONSE',gate,dgate,flush=True)
    for it in range(12):
        P.darboux_weight=[.0004,.0011,.00004][it%3];d=step(P,C,[(W,h1),(H,h2)],trust)
        if d is None:
            trust*=.6
            continue
        best=None
        for k in range(7):
            trial=C+2.**-k*d
            if P.monotonic(trial)<.10:continue
            A=W.price(trial);B=H.price(trial);v=combine(A,B)
            for rows,q in ((h1,A),(h2,B)):
                for ss,a,b,c in zip(rows,*q):ss.update([int(a.argmax()),int(b.argmax()),int(c.argmin())])
            if v[1]>=max(base[1],.99991)+2e-9 or v[2]<=0 or v[0]>=cur[0]-3e-8:continue
            if best is None or v[0]<best[0][0]:best=v,k,trial
        if best is None:
            trust*=.55
            if trust<.000035:break
            continue
        cur,k,C=best;series.append(C.copy());trust=min(.014,trust*1.23)
        W.add_rows(C,h1);rs=H.add_rows(C,h2)
        hist.append([it,k,*cur,float(np.max(abs(rs))),float(P.monotonic(C))])
        np.savez_compressed(out/('complete-angular-height-step-%02d.npz'%(len(series)-1)),coeff=C,time=P.t,spline=P.knots,wave=P.wave,phase=P.phase)
        print('PHYSICAL FIXED-METRIC SURFACE AND DARBOUX',hist[-1],flush=True)
    times=np.unique(np.r_[ts,np.linspace(0.,M.end,27),.15831,.16008,.16168,.16248,.1631])
    F=Equations(M,P,49,69,times,.497)
    values=[F.peak(F.price(c)) for c in series]
    order=sorted(range(1,len(series)),key=lambda i:values[i][0])
    chosen=None;old=None;audits=[];hot=list(M.hot);zero=float(np.max(abs(F.darboux(0,np.arange(len(F.y)),F.base[0]))))
    for i in [0]+order[:5]:
        c=series[i];entry=audit(M,P,c,F,hot);hot+=entry['extrema'];guard=P.monotonic(c,True)
        entry['vertical_derivative_lower']=guard;entry['whole_Darboux']=float(np.max(abs(F.equations(c))))
        audits.append([i,entry]);print('INDEPENDENT ANGULAR HEIGHT TWO SIDES AND FULL METRIC',i,entry,flush=True)
        if not i:old=entry['peak']
        if i and guard>0 and entry['accepted'] and entry['support']>M.r and entry['peak']<old-2e-8 and (chosen is None or entry['peak']<chosen[1]):
            chosen=[i,entry['peak']];np.savez_compressed(out/'selected-angular-height-whole-world.npz',coeff=c,time=P.t,spline=P.knots,wave=P.wave,phase=P.phase)
    data=dict(world_parent='horizontal section step nine',parent_height=M.height is not None,
              finite_sites=len(F.y),finite_phases=len(times),work=hist,values=values,selected=chosen,
              audits=audits,zero_time_Darboux=zero,Darboux_six_jet_gate=dgate,full_geometry_gate=gate)
    (out/'angular-height-Darboux-and-fixed-first-world-physical-audits.json').write_text(json.dumps(data))
    print('COMPLETE ANGULAR HEIGHT CANDIDATE',chosen,len(times),len(F.y),'EXACT INITIAL HEIGHT IDENTITY',zero,flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
