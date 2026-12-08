"""Change the physical images while constraining both marked conformal periods, total area and the actual moving diameter scale."""
from pathlib import Path
import json
import numpy as np
from scipy.spatial import ConvexHull
from scipy.spatial.distance import cdist
from scipy.sparse import csr_matrix,vstack,hstack,eye
import osqp
import geometry as E
import joint_all as old
from harm_world import Periods

BaseRaw=E.Raw

class BudgetRaw(BaseRaw):
    def geometry(self,g,r=None,rows=False):
        return super().geometry(g,self.family.radius,rows)

def cap_diameter(w,C):
    g=E.grid(193,211,.231)
    c=C[0,:E.NW].reshape(E.NU,E.NV,3)
    X=w.at_grid(0.,g)[:,0]+g.b[0]@c.reshape(-1,3)
    ids=ConvexHull(X).vertices
    best=-1.
    for a in range(0,len(ids),300):
        dd=cdist(X[ids[a:a+300]],X[ids],metric='sqeuclidean')
        i,j=np.unravel_index(np.argmax(dd),dd.shape)
        if dd[i,j]>best:best=dd[i,j];pair=(ids[a+i],ids[j])
    i,j=pair
    D=np.sqrt(best);v=(X[i]-X[j])/D
    row=(g.b[0].getrow(i)-g.b[0].getrow(j)).toarray().ravel()[:,None]*v
    err=0.
    for axis,nodes,q in ((0,193,E.NU),(1,211,E.NV)):
        v0=w.w[0]
        second=lambda z:np.roll(z,1,axis)-2*z+np.roll(z,-1,axis)
        B=v0.shape[axis]**2*np.linalg.norm(second(v0),axis=-1).max()
        z=second(c);mag=np.linalg.norm(z,axis=-1)
        a,b=np.unravel_index(np.argmax(mag),mag.shape);B+=q*q*mag[a,b]
        scale=1./(4*nodes**2)
        if mag[a,b]>1e-14:
            load=np.zeros_like(c);load[a,b]=z[a,b]/mag[a,b]
            row+=q*q*scale*second(load).reshape(-1,3)
        err+=scale*B
    # Every point is within B_uu/(8n^2)+B_vv/(8m^2) of its bilinear interpolant.
    return D+err,D,err,row.ravel()

def physical_invariants(raw,g,loads):
    n,m=g.shape
    V=raw.jets(g)[:,1:3].reshape(n,m,2,3)
    P=Periods(V);H=P.H;det=np.sqrt(np.linalg.det(H));scale=np.linalg.inv(H)
    rho=P.density;A=rho.mean();T=P.T;inv=P.inverse;D=P.D;C=P.C
    val=np.array([np.log(H[0,0]/det),H[0,1]/det,np.log(A)])
    if not loads:return val,None
    S0=np.array([[1/H[0,0],0.],[0.,0.]])-.5*scale
    S1=np.array([[0.,.5],[.5,0.]])/det-.5*val[1]*scale
    rows=[]
    for s in (S0,S1,None):
        if s is None:stress=.5*rho[...,None,None]*inv/A
        else:
            a=D@s@D.swapaxes(-1,-2)
            stress=.5*np.einsum('...ij,...ij->...',a,C)[...,None,None]*inv-rho[...,None,None]*(inv@a@inv)
        forces=(2*stress@T/(n*m)).reshape(-1,2,3)
        rows.append((g.b[1].T@forces[:,0]+g.b[2].T@forces[:,1]).ravel())
    return val,np.array(rows)

class BudgetBatch(old.Batch):
    def __init__(self,w,C,h,ts,g,rg,ig,need=False):
        self.cap,self.grid_diameter,self.remainder,self.dcap=cap_diameter(w,C);w.radius=self.cap/10
        super().__init__(w,C,h,ts,g,rg,need)
        data=[physical_invariants(raw,ig,need) for raw in self.raw]
        self.inv=np.array([z[0] for z in data]);self.inv_rows=[z[1] for z in data]
        self.band=np.ptp(self.inv,axis=0);self.ig=ig
        self.info.update(cap_estimate=self.cap,cover_error=self.remainder,cover_grid_diameter=self.grid_diameter,
                         radius=self.cap/10,period_0_period_1_logarea_ranges=self.band.tolist(),
                         macro_cap=[x['lower']/self.cap for x in self.wit])
    def fixed(self,trust):
        R=self.cap/10;rows=[];lim=[]
        def world(t,z):return old.ext(t,np.r_[z,np.zeros(E.NR)])
        dc=world(0.,self.dcap)
        rows.append(dc-world(1.,self.rows[-1][0]));lim.append(self.info['D1']-self.cap-.082)
        for t,(_,fc,bc) in zip(self.t,self.rows):
            for k,row in fc:
                rows.append(R*world(t,row)+k*dc/10);lim.append(.997-k*R)
            for gap,row,dr in bc:
                rows.append(-world(t,row)-dr*dc/10);lim.append(gap-.001)
        for wit in self.wit:
            ids=np.array(wit['labels']);wt=np.array(wit['weights']);wt/=wt.sum();T=np.array(wit['T']);p=np.array(wit['translation'])
            v=wt[:,None]*(self.st[0].Y[ids]@T+p-self.st[-1].Y[ids])/wit['lower']
            delta=old.ext(0.,self.st[0].positions(ids,v@T.T))+old.ext(1.,self.st[-1].positions(ids,-v))
            rows.append(.302*dc-delta);lim.append(wit['lower']-.302*self.cap)
        # Actual signed phase-pair invariant intervals. The common value of each invariant is free.
        for k in range(3):
            budget=max(.00015,.84*self.band[k])
            dv=[world(t,r[k]) for t,r in zip(self.t,self.inv_rows)]
            for i in range(len(dv)):
                for j in range(i):
                    sign=1 if self.inv[i,k]>=self.inv[j,k] else -1
                    value=sign*(self.inv[i,k]-self.inv[j,k])
                    for e in (1,-1):
                        rows.append(e*sign*(dv[i]-dv[j]));lim.append(budget-e*value)
        return rows,lim

def check(w,C,B):
    t=B.t[5];c=E.hats(t)@C;row=B.inv_rows[5]
    d=np.sin(np.arange(E.NW)*.357+.172);out=[]
    for h in (2.e-5,4.e-6):
        v=[]
        for s in (-1,1):
            ob=BudgetRaw(w,t,c[:E.NW]+s*h*d)
            v.append(physical_invariants(ob,B.ig,False)[0])
        fd=(v[1]-v[0])/(2*h);out.append(float(np.max(abs(fd-row@d))))
    if min(out)>2e-6:raise ArithmeticError('physical invariant derivative mismatch '+str(out))
    return out

def main():
    out=Path('world');out.mkdir(exist_ok=True)
    E.Raw=BudgetRaw;w=E.World(Path('previous'))
    p=np.load(Path('previous')/'complete-new-physical-material-and-common-metric-fields.npz')
    C=p['controls'].copy();h=p['common_controls'].copy()
    ts=np.linspace(0,1,13);ht=np.linspace(0,1,25)
    ag=(E.grid(23,27,.193),E.grid(61,69,.123),E.grid(33,39,.173))
    bg=(E.grid(33,39,.371),E.grid(81,89,.437),E.grid(47,55,.273))
    B=BudgetBatch(w,C,h,ts,*ag,True);H=BudgetBatch(w,C,h,ht,*bg)
    errs=check(w,C,B)
    print('changing diameter, periods and area actual baseline',H.info,'physical FD',errs,flush=True)
    report=dict(initial=H.info,physical_derivative=errs,accepted=[],attempts=[])
    target=out/'moving-diameter-and-three-intrinsic-shape-constraints.json'
    def save():
        target.write_text(json.dumps(report,indent=1))
        np.savez_compressed(out/'actual-diameter-torus-shape-registration-and-target.npz',controls=C,common_controls=h)
    save();trust=.019
    for k in range(8):
        d,e,rec=old.proposal(B,H,C,h,trust);attempts=[]
        if d is None:
            report['attempts'].append([rec]);save();trust*=.55
            if trust<.002:break
            continue
        accepted=False
        for a in (1.,.6,.35,.2,.1,.05,.025,.0125):
            cc=C+a*d;ch=h+a*e
            if E.chart_bound(cc)>.63 or E.target_bound(ch)<.40:attempts.append([a,'positive chart or SPD']);continue
            Z=BudgetBatch(w,cc,ch,ht,*bg);s=Z.info
            if s['D1']-Z.cap<.077 or s['focal']>=.9993 or s['ball']< -1e-8 or min(s['macro_cap'])<=.301:
                attempts.append([a,'physical',s['cap_estimate'],s['focal'],s['ball'],s['macro_cap']]);continue
            if np.any(Z.band>np.maximum(H.band*(1-.014*a),.00022)+3.e-6):
                attempts.append([a,'invariant',Z.band.tolist()]);continue
            if s['log']>=H.info['log']-1.e-6 or s['rms']>H.info['rms']+1e-5:
                attempts.append([a,'metric',s['log'],s['rms']]);continue
            C,h,H=cc,ch,Z;B=BudgetBatch(w,C,h,ts,*ag,True);accepted=True
            report['accepted'].append(dict(k=k,a=a,model=rec,held=s))
            print('actual world, invariant and common tensor step',k,a,s,flush=True);break
        report['attempts'].append(attempts);save()
        if not accepted:
            trust*=.55
            if trust<.002:break
    end=BudgetBatch(w,C,h,np.linspace(0,1,65),E.grid(43,51,.319),E.grid(97,113,.367),E.grid(59,67,.251))
    report['final']=end.info;report['invariants']=end.inv.tolist();save()
    print('independent 65 phase full physical periods area geometry and metric',end.info,flush=True)
if __name__=='__main__':main()
