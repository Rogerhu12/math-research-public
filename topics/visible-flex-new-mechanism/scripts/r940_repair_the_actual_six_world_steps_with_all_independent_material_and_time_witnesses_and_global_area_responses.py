"""Exchange independent whole-time strain and geometry witnesses into the actual
registered endpoint solve, using the physical area integral and its derivative
on a separate unregistered quadrature. Start from the saved six-step surface."""
from pathlib import Path
import json,gc
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csc_matrix,csr_matrix,hstack,vstack
from scipy.spatial import cKDTree
import joint_terminal_world_and_induced_target_curvature as parent
from joint_terminal_world_and_induced_target_curvature import Family,Deck,Station,map_at,map_hessian,product_curvature,orient,material,frame,time_pair,report

def compact_columns(W,f):
    X=W[:,0];T=W[:,1:3];rows=[[] for i in range(2)];ind=[];ptr=[0]
    for kind,c,v,h,di in f.spec:
        dx=X-c;d=1-np.sum(dx*dx,axis=1)/h**2;ii=np.flatnonzero(d>0);xx=dx[ii];d=d[ii];t=xx@v
        if kind==0:z=t;gp=np.broadcast_to(v,xx.shape)
        else:z=t*t/(2*h);gp=t[:,None]*v/h
        gradient=d[:,None]**4*gp-8*z[:,None]*d[:,None]**3*xx/h**2
        dd=np.einsum('ni,nji->nj',gradient,T[ii])
        for j in range(2):rows[j].extend(dd[:,j])
        ind.extend(ii);ptr.append(len(ind))
    return [csc_matrix((np.array(y),np.array(ind,dtype=np.int32),np.array(ptr,dtype=np.int32)),shape=(len(W),f.size)) for y in rows]
class Area:
    def __init__(self,f,t):
        W=f.raw(t,f.aq);self.T=W[:,1:3].copy();self.P=compact_columns(W,f);self.d=f.dir;self.key=None
    def price(self,c):
        key=c.tobytes()
        if key==self.key:return self.cache
        u=self.T[:,0]+self.P[0]@(c[:,None]*self.d);v=self.T[:,1]+self.P[1]@(c[:,None]*self.d)
        n=np.cross(u,v);rho=np.linalg.norm(n,axis=1);N=n/rho[:,None];area=rho.mean()
        grad=self.P[0].T@np.cross(v,N)+self.P[1].T@np.cross(N,u)
        dl=(grad*self.d).sum(axis=1)/(len(rho)*area)
        self.key=key;self.cache=area,dl;return self.cache
class Accurate(Station):
    def eval(self,x,grad):
        st=super().eval(x,grad);f=self.f;t=self.t
        i,a=time_pair(t,f.tau);cc=(1-a)*x[i]+a*x[i+1]
        if t not in f.area:f.area[t]=Area(f,t)
        area,dl=f.area[t].price(cc);s=(f.reference/area)**.5 if t else 1.
        st['G']*=(s/st['s'])**2;st['s']=s;st['area']=area
        if grad:st['dlog']=dl
        return st

class Light:
    def __init__(self,f,t,p):
        self.f=f;self.t=t;self.J=None
        W,self.J=f.positions(t,p);self.W=W
        if t in (0.,1.):_,self.C=map_hessian(t,p,f.layers)
        # The physical columns have compact support. Store exactly the computed
        # nonzero binary64 entries; no thresholding in the independent bank.
        self.B=[]
        for i in range(6):self.B.append([])
        from joint_terminal_world_and_induced_target_curvature import scalar_jets
        for kind,c,v,h,di in f.spec:
            ii=np.flatnonzero(np.sum((W[:,0]-c)**2,axis=1)<h*h)
            vals=scalar_jets(W[ii],kind,c,v,h)
            for j in range(6):self.B[j].append(csc_matrix((vals[:,j],(ii,np.zeros(len(ii),int))),shape=(len(W),1)))
        self.B=[hstack(cols,format='csr') for cols in self.B]
    def eval(self,x,grad=False):
        f=self.f;t=self.t;i,a=time_pair(t,f.tau);c=(1-a)*x[i]+a*x[i+1];d=c[:,None]*f.dir
        W=self.W+np.stack([b@d for b in self.B],axis=1);N,rho,g,k,v=frame(W)
        if t not in f.area:f.area[t]=Area(f,t)
        area,dl=f.area[t].price(c);s=(f.reference/area)**.5 if t else 1.
        TT=self.J.transpose(0,2,1)@W[:,1:3];G=s*s*(TT@TT.transpose(0,2,1))
        return dict(W=W,T=W[:,1:3],N=N,k=k,s=s,G=G,area=area,moment=0.)
class Grid(Deck):
    def __init__(self,f,ts,sh,off,extra,light=False):
        self.f=f;r=material(sh,off);self.n=len(r);self.p=np.vstack((r,extra,f.mark))
        self.times=np.unique(np.r_[0.,ts,1.]);self.ph=[(Light(f,t,self.p) if light else Accurate(f,t,self.p,self.n)) for t in self.times]
        self.cb=f.fields(f.chordjet);self.reg=np.floor(self.p*[13,17]).astype(int)@np.array([17,1])
def mm(z):
    a=z[0];return np.array([max(1-a[:,2].min(),a[:,3].max()-1),a[:,4].max(),a[:,5].max(),a[:,8].max(),*z[2]])
def merged(a):
    z=np.array([mm(q) for q in a]);return np.r_[z[:,:4].max(axis=0),z[:,4:].min(axis=0)]
def get_grid(f,ts,previous,active,mode):
    # Restrict *witness storage* locally in time, while keeping all 137 returned
    # phase rows. Each block also evaluates the registered endpoints exactly.
    out=[]
    for chunk in np.array_split(ts,15):
        if not len(chunk):continue
        if mode=='light':
            q=previous[np.isin(previous[:,0],chunk)];prior=q[:,1:].reshape(-1,2)
            out.append(Grid(f,chunk,(33,41),.914,prior,True));continue
        near=(previous[:,0]>=chunk.min()-.012)&(previous[:,0]<=chunk.max()+.012)
        q=previous[near,1:].reshape(-1,2);bank=[]
        for t,p in active:
            if chunk.min()-.007<=t<=chunk.max()+.007 or t in (0.,1.):bank.extend(p)
        extra=np.unique(np.vstack([q,np.asarray(bank).reshape(-1,2)]),axis=0)
        out.append(Grid(f,chunk,(11,13),.273,extra))
    return out
def gather(rows):
    data=[]
    for z in rows:
        v,feet=z[:2]
        for k,ix in [(1,v[:,4].argmax()),(2,v[:,5].argmax()),(3,v[:,2].argmin()),(4,v[:,3].argmax())]:
            data.append((float(feet[ix,0]),feet[ix,1:].reshape(-1,2)))
    return data
def main():
 p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);f=Family(p);f.at(1.,f.mark);f.select(material((31,37),.461))
 f.aq=material((89,103),.381);f.area={};f.area[0.]=Area(f,0.);f.reference=f.area[0.].price(np.zeros(f.size))[0]
 k=np.load(p/'actual_world_endpoint_strains_curvature_pressure_and_the_registered_endpoint_mean.npz');x=k['control'].copy();parentx=x.copy()
 for key,actual in [('center',[z[1] for z in f.spec]),('direction',f.dir),('time',f.tau)]:
    if np.max(abs(k[key]-np.array(actual)))>1e-13:raise ArithmeticError('the exact saved terminal field basis has changed')
 if np.count_nonzero(x[0]):raise ArithmeticError('initial displacement')
 previous=k['active_sites'];ts=previous[:,0];active=[];history=[];trust=1.;n=x.size
 audit=get_grid(f,ts,previous,active,'light');evalall=lambda bank,v:[g.price(v) for g in bank]
 oldaudit=evalall(audit,x);reference=merged(evalall(audit,x*0));start=merged(oldaudit);active+=gather(oldaudit)
 for it in range(7):
    work=get_grid(f,ts,previous,active,'work');base=merged(evalall(work,x));old=merged(oldaudit);gm=max(old[1:3])>1. or max(base[1:3])>1.00001
    costcap=max(old[0],base[0])+.0005;kc=max(.996,old[3]+.00015,base[3]+.00015)
    deriv=[g.price(x,True,gm,costcap,kcap=kc) for g in work]
    JJ=vstack([b[3] for b in deriv]);rhs=np.concatenate([b[4] for b in deriv]);Z=hstack((JJ[:,:-1],-JJ[:,:-1],JJ[:,-1:]),format='csr')
    bnd=np.full(f.control_shape,.005*trust);bnd[0]=0
    lp=linprog(np.r_[np.full(2*n,.00006),1.],A_ub=Z,b_ub=rhs,bounds=[(0,v) for v in np.r_[bnd.ravel(),bnd.ravel()]]+[(.955,2.) if gm else (0.,2.)],method='highs')
    dirs=[]
    if lp.success:dirs.append(('cone',(lp.x[:n]-lp.x[n:2*n]).reshape(f.control_shape)))
    if gm and np.any(x):dirs.append(('toward-partial-thickness-recovery',-.62*x))
    used=False;tr=[];newst=[]
    for label,dx in dirs:
        for h in (1.,.5,.25,.125,.0625,.03125):
            y=np.rint((x+h*dx)*2**36)/2**36;new=evalall(audit,y);m=merged(new);tr.append([label,h,*m]);newst.extend(gather(new))
            if min(m[4:6])<.3006 or m[6]<.048 or m[3]>kc+.00001:continue
            if (gm and max(m[1:3])<max(old[1:3])-2e-5 and m[0]<old[0]+.0005) or (not gm and max(m[1:3])<=.99999 and m[0]<old[0]-2e-5):
                x=y;oldaudit=new;used=True;break
        if used:break
    # Active data include all rejected trial peaks. Limit distinct placements
    # per represented time so later Jacobians remain tractable.
    for t in np.unique([q[0] for q in newst]):
        pts=np.unique(np.vstack([p for a,p in newst if a==t]),axis=0)
        active.append((t,pts[:24]))
    history.append(dict(step=it,geometry_phase=bool(gm),accepted=used,attempts=tr,rows=int(JJ.shape[0])))
    if not used:trust*=.58
    print('true-witness-exchange',it,used,merged(oldaudit),flush=True)
    del work,deriv,JJ,Z;gc.collect()
 last=merged(oldaudit);ff=np.vstack([v[1] for v in oldaudit]);del audit,oldaudit;gc.collect()
 fine_t=np.unique(np.r_[ts,(np.arange(45)+.347)/45]);held=[]
 for chunk in np.array_split(fine_t,23):
    near=ff[(ff[:,0]>=chunk.min()-.003)&(ff[:,0]<=chunk.max()+.003),1:].reshape(-1,2)
    bank=Grid(f,chunk,(53,67),.619,np.unique(near,axis=0),True)
    for j,y in enumerate([parentx,x]):held.append((j,bank.price(y)))
    del bank;gc.collect()
 summary=[merged([z for j,z in held if j==v]) for v in (0,1)]
 data=[np.vstack([a[0] for j,a in held if j==v]) for v in (0,1)]
 np.savez_compressed(out/'actual_endpoint_physical_controls_after_all_time_peak_feedback_and_true_area_derivatives.npz',control=x,time=f.tau,previous_control=parentx,
        geometry_strain_and_macros=summary,full_held_records=data,held_witness=np.vstack([a[1] for j,a in held if j==1]),center=[z[1] for z in f.spec],direction=f.dir)
 rr=dict(saved_six_step_parent=start.tolist(),unmoved_actual_base=reference.tolist(),last_reprice=last.tolist(),independent_parent_and_new=np.array(summary).tolist(),
    accepted=sum(z['accepted'] for z in history),nonzero_terminal=int(np.count_nonzero(x[-1])),new_physical_change=float(np.max(abs(x-parentx))),initial_exactly_unchanged=not np.any(x[0]),
    true_area_quadrature_sites=len(f.aq),area0_crosscheck=float(f.reference),times=len(ts),independent_times=len(fine_t),history=history)
 report(out,'all-time-physical-witness-exchange-and-true-area-derivatives.json',rr)
 print('complete-physical-exchange',{a:b for a,b in rr.items() if a!='history'},flush=True)
if __name__=='__main__':main()
