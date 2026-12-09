"""Move the actual five-step torus in world space by a special conformal map, then normalize by its physical area. Recompute every governing quantity on that same surface."""
from pathlib import Path
from fractions import Fraction
import numpy as np
from scipy.spatial import cKDTree
from scipy.optimize import linprog
from physical_ridge_work import Surface,Ridge,signed
from wide_physical_endpoints import time_pair
from registered_wide_world import gfield
from canonical_joint_normal import material,report
from coordinate_accepted_torus import fullchart
from geometry import Basis
import json


def qval(x,b):
    n=np.sum(x*x,axis=1)
    return 1-2*x@b+n*(b@b),-2*x+2*n[:,None]*b

def move(x,b,s):
    q,_=qval(x,b)
    return s*(x-np.sum(x*x,axis=1)[:,None]*b)/q[:,None]


def bank(W,J,Q,r):
    X=W[:,0];T=W[:,1:3];n=np.cross(T[:,0],T[:,1]);rho=np.linalg.norm(n,axis=1);n=n/rho[:,None]
    g=T@T.transpose(0,2,1);V=np.linalg.inv(np.linalg.cholesky(g))
    B=np.einsum('pijd,pd->pij',W[:,[3,4,4,5]].reshape(-1,2,2,3),n)
    k=np.linalg.eigvalsh(V@B@V.transpose(0,2,1))
    tree=cKDTree(X);old=[]
    for sign in (-1,1):
        _,ids=tree.query(X+sign*r*n,k=18)
        diff=X[ids]-X[:,None];d2=np.sum(diff*diff,axis=2)
        cr=np.sum(n[:,None]*diff,axis=2)*2/np.maximum(d2,1e-20)
        cr[ids==np.arange(len(X))[:,None]]=sign*(-np.inf)
        old.append((np.min if sign<0 else np.max)(cr,axis=1))
    A=Q@T;e=np.linalg.eigvalsh(A@A.transpose(0,2,1))
    return X,n,rho,k,np.stack(old,axis=1),e


class Set:
    def __init__(self,p,shape,times,off,mgrid,world,ridge,tc,coeff,measure):
        self.ts=times;self.r=float(np.nextafter(2634433801231/10**13,np.inf));self.meas=measure
        self.cap=2634433801231/1e12
        high=np.load(p/'between-grid-focal-and-ordered-ball-foot-search-on-the-five-step-physical-world.npz')['rows']
        ix=np.unique(np.r_[np.argsort(high[:,1])[-10:],np.argsort(high[:,4])[-8:]])
        raw=material(shape,off);self.count=len(raw)
        # Nearby generated points can numerically coincide. Keep one entry
        # from each tiny periodic cell before paying two-point tests.
        extra=np.vstack((high[ix,2:4],high[ix,5:7],high[ix,7:9]))
        xy=list(raw)
        for q in extra:
            if np.linalg.norm((np.array(xy)-q+.5)%1-.5,axis=1).min()>2e-5:xy.append(q)
        x=np.asarray(xy);self.banks=[]
        ac=(world.chart(x),[h.toarray() for h in Basis(x,*world.shape,2).b])
        marks=fullchart(np.array(world.base.f.raw_marks),world.base.f.layers)[0]
        self.marks=[];self.sqrtA0=None
        for t in times:
            j,h=time_pair(t,tc);c=(1-h)*coeff[j]+h*coeff[j+1]
            W=ridge.transformed(world.physical(t,x,ac),c)
            y,J,_=world.yjet(t,x);G,_=gfield(y,world.target['deviation'],world.gpar,False)
            Q=np.linalg.inv(np.linalg.cholesky(J.transpose(0,2,1)@G@J))
            self.banks.append(bank(W,J,Q,self.r))
            if t in (0.,1.):self.marks.append(ridge.transformed(world.physical(t,marks),c)[:,0])
        self.A0=self.banks[0][2][:self.count].mean()
    def scales(self,i,b):
        X,_,rho,_,_,_=self.banks[i];q,g=qval(X,b)
        if np.min(q)<.35:raise ArithmeticError('near conformal pole')
        a=rho[:self.count]/q[:self.count]**2;A=a.mean();s=np.sqrt(self.A0/A)
        dlog=(a[:,None]*g[:self.count]/q[:self.count,None]).sum(axis=0)/a.sum()
        return q,g,s,dlog
    def evaluate(self,C,tk,rows=False):
        M=[];rhs=[];rows_obj=[];table=[];end=[]
        for i,t in enumerate(self.ts):
            j,h=time_pair(t,tk);b=(1-h)*C[j]+h*C[j+1]
            X,N,rho,k,v,e=self.banks[i];q,g,s,ds=self.scales(i,b);bn=b@b
            nshift=2*(N@(b))-2*bn*np.sum(N*X,axis=1)
            ng=2*N-4*np.sum(N*X,axis=1)[:,None]*b
            val=e*(s/q)[:,None]**2
            geom=[];lbl=[]
            for A in (k,v):
                value=(q[:,None]*A-nshift[:,None])*self.r/s
                geom.append(abs(value).max())
                if rows:
                    for col in (0,1):
                        sg=(-1.,1.)[col];x=sg*value[:,col];ids=np.argsort(x)[-12:]
                        d=sg*(A[ids,col,None]*g[ids]-ng[ids])*self.r/s-x[ids,None]*ds
                        for idx,dd in zip(ids,d):lbl.append((dd,.99993-x[idx],0.))
            if rows:
                for col in (0,1):
                    sg=(-1.,1.)[col];x=sg*(val[:,col]-1);ids=np.argsort(x)[-16:]
                    d=2*sg*val[ids,col,None]*(ds-g[ids]/q[ids,None])
                    for idx,dd in zip(ids,d):lbl.append((dd,-x[idx],-1.))
                mm=np.zeros((len(lbl),C.size));v0=np.stack([row[0] for row in lbl])
                mm[:,3*j:3*j+3]=(1-h)*v0;mm[:,3*j+3:3*j+6]=h*v0
                M.extend(mm);rhs.extend(row[1] for row in lbl);rows_obj.extend(row[2] for row in lbl)
            table.append([t,s,np.max(abs(val-1)),*geom,float(rho[:self.count].mean()),float(q.min())])
            if t in (0.,1.):end.append(move(self.marks[len(end)],b,s))
        marks=np.array([signed(*end,r)[0]/self.cap for r in self.meas])
        if rows:
            X,Y=end;b=C[-1];_,_,s,ds=self.scales(len(self.ts)-1,b);Z=self.marks[-1];q,g=qval(Z,b)
            for row,r in enumerate(self.meas):
                v,c,d=signed(X,Y,r);col=[]
                for j in range(3):
                    D=Y*(ds[j]-g[:,j]/q)[:,None]
                    D[:,j]-=s*np.sum(Z*Z,axis=1)/q
                    col.append(-np.sum(d*D)/self.cap)
                m=np.zeros(C.size);m[-3:]=col;M.append(m);rhs.append(marks[row]-.3004);rows_obj.append(0.)
        return np.array(table),marks,(np.c_[np.array(M),rows_obj],np.array(rhs)) if rows else None


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);w=Surface(p)
    z=np.load(p/'coupled-nonuniform-world-strains-on-both-registered-torus-endpoints.npz');ridge=Ridge(z['normals'],z['levels'],z['widths'])
    coeff=z['control'][0]-z['control'][1];meas=json.loads((p/'two-stronger-registered-witnesses-on-the-actual-canonical-physical-parent.json').read_text())['measures']
    f=np.load(p/'between-grid-focal-and-ordered-ball-foot-search-on-the-five-step-physical-world.npz')['rows']
    tm=np.unique(np.r_[np.linspace(0,1,35),(np.arange(19)+.47)/19,f[np.argsort(f[:,1])[-20:],0],f[np.argsort(f[:,4])[-14:],0]])
    train=Set(p,(59,67),tm,.371,None,w,ridge,z['times'],coeff,meas)
    tk=np.linspace(0,1,9);C=np.zeros((len(tk),3));history=[];trust=.004
    t,m,_=train.evaluate(C,tk);before=t.copy()
    for it in range(12):
        v,m,(A,b)=train.evaluate(C,tk,True);old=v[:,2:].max(axis=0);focal=max(old[1:3]);weight=20.
        # Phase I also accepts a smaller geometric violation of the normalized
        # parent, explicitly recorded until all measured constraints pass.
        mask=A[:,-1]==0;extra=np.zeros(len(b));extra[mask]=-1
        extra[-len(m):]=0
        M=np.c_[A,extra];cost=np.r_[np.zeros(C.size),1.,weight]
        bounds=[(0,0)]*3+[(max(-trust,-.035-a),min(trust,.035-a)) for a in C.ravel()[3:]]+[(0,old[0]+.03),(0,.05)]
        fit=linprog(cost,A_ub=M,b_ub=b,bounds=bounds,method='highs')
        if not fit.success:history.append(dict(step=it,failure=fit.message));break
        accepted=False
        value=old[0]+weight*max(0,focal-.99993)
        for a in (1,.5,.25,.125,.0625,.03125):
            D=np.rint((C+a*fit.x[:C.size].reshape(C.shape))*2**39)/2**39
            vv,mm,_=train.evaluate(D,tk);vmax=vv[:,2:5].max(axis=0);geo=max(vmax[1:])
            y=vmax[0]+weight*max(0,geo-.99993)
            if min(mm)>.30039 and y<value-2e-6 and geo<=max(.99997,focal+5e-6):
                C=D;accepted=True;history.append(dict(step=it,fraction=a,metric=vmax[0],focal=vmax[1],ball=vmax[2],signed=mm.tolist()))
                print('exact-total-area conformal physical proposal',history[-1],flush=True);break
        if not accepted:trust*=.48;history.append(dict(step=it,accepted=False))
    after,mm,_=train.evaluate(C,tk);ts=np.unique(np.r_[0,1,(np.arange(47)+.331)/47])
    held=Set(p,(101,113),ts,.569,None,w,ridge,z['times'],coeff,meas);dense,hm,_=held.evaluate(C,tk)
    q0,d0,_=held.evaluate(np.zeros_like(C),tk)
    np.savez_compressed(out/'moving_conformal_physical_maps_with_whole_area_integral_normalization.npz',time=tk,parameter=C,training=after,
        initial_train=before,independent=dense,independent_base=q0)
    ans=dict(material_definition='X new = sqrt(area0 / integral J/q_b^2) times (X-|X|^2 b)/q_b, b(0)=0',
        area_quadrature=[train.A0,held.A0],working_times=len(tm),work_points=train.count,held_times=len(ts),held_points=held.count,
        before=before[:,2:5].max(axis=0).tolist(),after=after[:,2:5].max(axis=0).tolist(),held=dense[:,2:5].max(axis=0).tolist(),
        independent_normalization_only=q0[:,2:5].max(axis=0).tolist(),signed=hm.tolist(),events=history,
        independent_scale_range=[float(dense[:,1].min()),float(dense[:,1].max())],max_b=float(np.linalg.norm(C,axis=1).max()))
    report(out,'exact-total-area-world-correction-and-actual-three-gram-contact-tests.json',ans)
    print('actual area-normalized complete torus family and its geometry/metric audit',ans,flush=True)


if __name__=='__main__':main()
