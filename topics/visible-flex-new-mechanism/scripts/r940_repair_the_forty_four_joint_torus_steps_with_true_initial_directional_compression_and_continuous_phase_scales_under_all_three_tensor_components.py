"""Use only the saved accepted world/material fields; correct their physical geometry before another metric step."""
from pathlib import Path
import json
import math
import time
import numpy as np
from scipy.spatial import cKDTree
import r940_couple_mark_budgeted_material_maps_and_genuine_world_fields_on_the_five_step_torus_against_one_certified_prescribed_area_metric as joint
base=joint.base


def pts(n,m,x,y):
    return (base.parent.chart.grid(n,m)+[x/n,y/m])%1


class Repaired:
    def __init__(self):
        z=np.load(next(Path('joint').rglob('coupled-real-world-and-material-target-continuation.npz')))
        before=json.loads(next(Path('joint').rglob('whole-prescribed-area-target-joint-world-atlas-check.json')).read_text())
        if before['summary']['steps']!=44 or before['summary']['world_steps']!=44:raise ArithmeticError('not the actual accepted joint return')
        self.C,self.M,self.ts=z['world'],z['net'],z['time']
        _,self.world,self.tc=joint.previous.world_data()
        raw,_,__,___,self.ms,self.weights,replay=base.actual_parent()
        self.metric,self.scale_error=joint.target()
        loc=base.Locations.__new__(base.Locations);loc.F0=self.world;loc.kn=self.ts;loc.clock=self.ts;loc.C=z['world_centers']
        loc.N=z['normal'];loc.A=z['frame_matrices'];loc.nd=self.C.shape[1];loc.sym=np.array([np.eye(3),np.diag([1.,-1.,0.]),np.diag([.5,.5,-1.]),
            [[0,1,0],[1,0,0],[0,0,0]],[[0,0,1],[0,0,0],[1,0,0]],[[0,0,0],[0,0,1],[0,1,0]]])
        self.loc=loc;self.a=1.;self.eta=0.;self.axis=np.array([1.,0.,0.]);self.clock_sc=np.array([self.ts[0],self.ts[-1]]);self.log_sc=np.zeros(2)
    def coeff(self,t,arr):
        j=np.clip(np.searchsorted(self.ts,t,side='right')-1,0,len(self.ts)-2);u=(t-self.ts[j])/(self.ts[j+1]-self.ts[j])
        return (1-u)*arr[j]+u*arr[j+1]
    def scalar(self,h):return float(np.exp(np.interp(h,self.clock_sc,self.log_sc)))
    def fade(self,h):
        f=np.clip((h-self.ts[0])/(.27*(self.ts[-1]-self.ts[0])),0.,1.)
        return (1-f)**3*(1+3*f+6*f*f)
    def raw(self,h,p):
        Z=self.world.six(h,p%1)
        return self.from_base(h,Z)
    def from_base(self,h,Z):
        b=self.fade(h);cc=(1-(1-self.a)*b)*self.coeff(h,self.C)
        w=joint.plain(self.loc,Z,h,cc)
        return self.scalar(h)*(w+b*self.eta*(w@self.axis)[:,:,None]*self.axis)
    def registered(self,h,p):
        B=joint.net(p);M=self.coeff(h,self.M);Z=self.raw(h,(p+B[:,0]@M)%1);J=np.eye(2)+B[:,1:3]@M
        out=Z.copy();out[:,1:3]=J@Z[:,1:3]
        z=Z[:,[3,4,4,5]].reshape(-1,2,2,3)
        out[:,3:]=np.einsum('pai,pbj,pijd->pabd',J,J,z,optimize=True)[:,[0,0,1],[0,1,1]]+(B[:,3:]@M)@Z[:,1:3]
        return out


def distance_max(m,h,p,W):
    pairs,old=base.diameter_pairs(W[:,0],8);q=p[pairs].copy()
    for it in range(5):
        z=m.raw(h,q.reshape(-1,2)).reshape(-1,2,6,3);d=z[:,0,0]-z[:,1,0];T=np.concatenate([z[:,0,1:3],-z[:,1,1:3]],axis=1)
        grad=np.einsum('pa,pia->pi',d,T)
        D=T@T.swapaxes(1,2)
        for k in (0,1):
            y=z[:,k,[3,4,4,5],:].reshape(-1,2,2,3);D[:,2*k:2*k+2,2*k:2*k+2]+=(1-2*k)*np.einsum('pijd,pd->pij',y,d)
        val,V=np.linalg.eigh(D);Vt=V.swapaxes(1,2)
        delta=np.einsum('pij,pj->pi',V,(-np.einsum('pij,pj->pi',Vt,grad)/np.minimum(val,-1.e-2)))
        delta*=np.minimum(1.,.015/(abs(delta).max(1)+1e-14))[:,None]
        oldsq=(d*d).sum(1);chosen=q.copy()
        for a in (.25,1.):
            cand=q+a*delta.reshape(q.shape);v=m.raw(h,cand.reshape(-1,2))[:,0].reshape(-1,2,3)
            ds=((v[:,0]-v[:,1])**2).sum(1);take=ds>oldsq
            chosen[take]=cand[take];oldsq[take]=ds[take]
        q=chosen%1
    return float(np.sqrt(oldsq.max())),q[oldsq.argmax()].tolist()


def near_focal(m,h,p,W):
    rs=base.shape_data(W)[0];chosen=[]
    for i in np.argsort(rs):
        if all(np.linalg.norm(((p[i]-p[j]+.5)%1-.5)*[70,38])>2.3 for j in chosen):chosen.append(i)
        if len(chosen)==9:break
    ps=p[chosen].copy();r=rs[chosen];uv=np.array(np.meshgrid(np.arange(-1,2),np.arange(-1,2))).reshape(2,-1).T
    for a in (1.,.37,.14,.055,.02):
        q=(ps[:,None,:]+uv[None]*[a/150,a/85])%1
        v=base.shape_data(m.raw(h,q.reshape(-1,2)))[0].reshape(q.shape[:2]);idx=v.argmin(1)
        ps=q[np.arange(len(q)),idx];r=v[np.arange(len(q)),idx]
    return float(r.min()),ps[r.argmin()].tolist()


def pair_prices(m,h,p,W):
    P=W[:,0];N=np.cross(W[:,1],W[:,2]);N/=np.linalg.norm(N,axis=1)[:,None]
    ij=cKDTree(P).query_pairs(3.1,output_type='ndarray');cand=[[],[],[]];min_all=10.
    for a in range(0,len(ij),65000):
        sub=ij[a:a+65000];i,j=sub.T;d=P[i]-P[j];dd=np.einsum('pi,pi->p',d,d)
        def dt(v):return np.einsum('pi,pi->p',d,v)
        x,y=dt(N[i]),dt(N[j]);e=((N[i]-N[j])**2).sum(1);v=x+y
        rr=np.stack([dd/np.maximum(2*abs(x),1e-22),dd/np.maximum(2*abs(y),1e-22),
                     dd/np.maximum(abs(v)+np.sqrt(v*v+dd*e),1e-22)],axis=1)
        min_all=min(min_all,float(rr.min()))
        dist=np.linalg.norm((p[i]-p[j]+.5)%1-.5,axis=1);mask=(dist>.095)&(dd>.12**2)
        if not mask.any():continue
        for k in range(3):
            ix=np.flatnonzero(mask);ids=ix[np.argpartition(rr[ix,k],min(4,len(ix)-1))[:4]]
            cand[k].extend((float(rr[l,k]),int(i[l]),int(j[l])) for l in ids)
    selected=sorted((v,i,j,k) for k,g in enumerate(cand) for v,i,j in sorted(g)[:3])
    if not selected:return min_all,None
    q=np.array([[p[i],p[j]] for v,i,j,k in selected]);kinds=np.array([k for v,i,j,k in selected])
    def calc(q,need_grad):
        w=m.raw(h,q.reshape(-1,2)).reshape(-1,2,6,3);T=w[:,:,1:3];N=np.cross(T[:,:,0],T[:,:,1]);N/=np.linalg.norm(N,axis=2,keepdims=True)
        d=w[:,0,0]-w[:,1,0];d2=(d*d).sum(1);x=(d*N[:,0]).sum(1);y=(d*N[:,1]).sum(1);e=((N[:,0]-N[:,1])**2).sum(1)
        b=x+y;val=np.stack([d2/(2*abs(x)+1e-30),d2/(2*abs(y)+1e-30),d2/(abs(b)+np.sqrt(b*b+d2*e)+1e-30)],axis=1)[np.arange(len(q)),kinds]
        if not need_grad:return val
        S=np.einsum('pijd,pid->pij',w[:,:,3:],N)[:,:,[0,1,1,2]].reshape(-1,2,2,2)
        dn=-S@np.linalg.inv(T@T.swapaxes(-1,-2))@T
        grad=np.zeros(q.shape)
        for j in (0,1):
            sg=1-2*j;dt=sg*T[:,j];dl=2*np.einsum('pid,pd->pi',dt,d)
            dx=np.einsum('pid,pd->pi',dt,N[:,0]);dy=np.einsum('pid,pd->pi',dt,N[:,1])
            local=np.einsum('pid,pd->pi',dn[:,j],d)
            if j==0:dx+=local
            else:dy+=local
            de=2*sg*np.einsum('pid,pd->pi',dn[:,j],N[:,0]-N[:,1])
            vals=[val[:,None]*(dl/d2[:,None]-dg/(zz[:,None]+1e-30)) for dg,zz in ((dx,x),(dy,y))]
            vals.append((dl-2*val[:,None]*np.sign(b)[:,None]*(dx+dy)-val[:,None]**2*de)/(2*abs(b)+2*val*e+1e-24)[:,None])
            grad[:,j]=np.stack(vals,axis=1)[np.arange(len(q)),kinds]
        return val,grad
    for radius in (.006,.0025,.001,.0004):
        val,g=calc(q,True);dir=-g/(abs(g).max(axis=(1,2),keepdims=True)+1e-14)
        cq=(q+radius*dir)%1;nv=calc(cq,False);take=nv<val;q[take]=cq[take]
    vv=calc(q,False);j=vv.argmin()
    return min(min_all,float(vv[j])),[q[j].tolist(),int(kinds[j]),float(vv[j])]


def facts(m,h,p,diam=False):
    w=m.raw(h,p);f,x=near_focal(m,h,p,w);r,ij=pair_prices(m,h,p,w)
    D,d=(distance_max(m,h,p,w) if diam else (None,None))
    return dict(focal=f,local_label=x,remote=r,pair=ij,diameter=D,diameter_pair=d)


def price(m,h,p,B):
    W=m.registered(h,p);A=B@W[:,1:3];e=np.linalg.eigvalsh(A@A.swapaxes(1,2));g=np.log(e)
    return [float(g.min()),float(g.max()),float(np.mean(g*g)),float(abs(e-1).max())]


def main():
    tic=time.monotonic();m=Repaired();t0,t1=m.ts[[0,-1]];p=pts(83,45,.213,.079);ini=m.raw(t0,p)
    D,labels=distance_max(m,t0,p,ini);tip=m.raw(t0,np.asarray(labels))[:,0];d=tip[0]-tip[1];m.axis=d/np.linalg.norm(d)
    goal=pts(81,49,.31,.117);B=m.metric(goal);initial=[];best=None
    for a in (1.,.5,0.):
      for eta in (0.,-.0018,-.004,-.0075):
        m.a=a;m.eta=eta;g=facts(m,t0,p,True);spec=price(m,t0,goal,B)
        residual=min(g['focal'],g['remote'])-.1*g['diameter'];cost=max(abs(spec[0]),abs(spec[1]))
        # A feasible initial point is selected by the full sampled tensor and an unused reach reserve.
        key=(residual>=.00030,-cost if residual>=.00030 else residual)
        initial.append(dict(alpha=a,eta=eta,geometry=g,radius_surplus=residual,log=cost))
        if best is None or key>best[0]:best=(key,a,eta,g)
    key,m.a,m.eta,geom=best;D=geom['diameter'];work=D/10+.00012
    q=pts(79,41,.29,.73)
    times=np.unique(np.r_[m.ts,m.tc,np.linspace(t0,t1,33)])
    rows=[];pressure=[]
    for h in times:
        v=facts(m,h,q);sp=price(m,h,goal,B);rows.append(v);pressure.append(sp)
    pressure=np.asarray(pressure);reach=np.array([min(z['remote'],z['focal']) for z in rows]);lo=np.log((work+.00032)/reach)
    sc=np.clip(-(pressure[:,0]+pressure[:,1])/4,-.0035,.005)
    sc=np.maximum(sc,lo);sc[0]=0.
    # Protect short valleys lying strictly between the interpolation nodes by checking
    # every midpoint and inserting actual constraints into the two bounding coefficients.
    for k in range(2):
        changed=0;record=[]
        for j in range(len(times)-1):
            h=(times[j]+times[j+1])/2
            if k==0:v=facts(m,h,q);record.append(v)
            else:v=mid[j]
            required=np.log((work+.00032)/min(v['remote'],v['focal']))
            shortage=required-(sc[j]+sc[j+1])/2
            if shortage>0:
                if j:sc[j]+=shortage
                sc[j+1]+=shortage*(1 if j else 2);changed+=1
        if k==0:mid=record
        if not changed:break
    m.clock_sc=times;m.log_sc=sc
    truth=np.unique(np.r_[m.ts,np.linspace(t0,t1,97)]);gq=pts(111,55,.613,.247);gp=pts(109,59,.723,.319);L=m.metric(gp)
    gr=[];tensor=[]
    for j,h in enumerate(truth):
        gr.append(facts(m,h,gq,j==0));tensor.append(price(m,h,gp,L))
    f0=min(z['focal'] for z in gr);f1=min(z['remote'] for z in gr);dia=gr[0]['diameter'];v=np.array(tensor)
    marked=[m.registered(h,m.ms)[:,0] for h in (t0,t1)];macro=base.macro(marked,m.weights)
    cap=dict(initial_choice=[m.a,m.eta],initial_training_D=D,work_radius=work,independent_D=dia,independent_radius=min(f0,f1),
             independent_focal=f0,independent_remote=f1,radius_surplus=min(f0,f1)-dia/10,
             metric_log=float(abs(v[:,:2]).max()),metric_relative=float(v[:,3].max()),metric_rms=float(np.sqrt(v[:,2].mean())),
             macro=macro,macro_surplus=macro-.3*dia,scale_range=[float(np.exp(min(sc))),float(np.exp(max(sc)))],
             phases=len(truth),scale_knots=len(times),time_seconds=time.monotonic()-tic)
    np.savez_compressed('physical-focal-and-diameter-repair-of-all-44-accepted-knots.npz',initial_a=m.a,initial_eta=m.eta,axis=m.axis,
                         real_scale_time=times,real_log_scale=sc,parent=48100837701,source_world=m.C,source_material=m.M)
    Path('actual-diameter-focal-remote-macro-and-entire-metric-after-real-time-scaling.json').write_text(json.dumps(
        dict(result=cap,initial_trials=initial,time=truth.tolist(),held_geometry=gr,held_tensor=tensor,scale_training=rows,mid=mid)))
    print('RESULT '+json.dumps(cap,separators=(',',':')),flush=True)
if __name__=='__main__':main()
