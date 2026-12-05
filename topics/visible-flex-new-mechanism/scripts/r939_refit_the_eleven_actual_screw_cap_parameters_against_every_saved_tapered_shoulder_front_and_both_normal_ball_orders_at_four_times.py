"""Fit the registered spherical screw caps to all saved tapered shoulder fronts at the four actual time levels."""
import argparse
import json
import time
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import r939_release_the_material_spin_of_both_screw_caps_and_fit_the_complete_two_ended_turn_ceilings_against_the_moving_waist as fit
import r939_taper_the_positive_spectral_factors_of_the_moving_equal_perimeter_waist_before_propagating_the_complete_repaired_shoulder_metric as geom

prior=fit.prior
S=prior.S;SIG=prior.SIG;r=.29628


def cap_points(unit,q,t,nodes):
    h,l,_=prior.state(q);h=.69+t*(h-.69);l=t*l
    Q=prior.Qmaterial(t*q[8],t*q[9]);spin=t*q[10];c,s=np.cos(spin),np.sin(spin)
    a=np.vstack((unit,[0,0,1]))@np.array([[c,s,0],[-s,c,0],[0,0,1.]])@Q.T
    eta=-np.arcsin(a[:,1]);beta=np.arctan2(a[:,0],a[:,2]);R,Rp,J,_,_=prior.values(eta,S,h,l)
    x,w=nodes;_,_,_,zp,bp=prior.values(eta[:,None]*x,S,h,l)
    v=beta/h+eta*(bp@w);z=eta*(zp@w)+S*l*beta
    sn,cs=np.sin(v),np.cos(v);L=S*np.cos(eta)
    X=np.c_[z,R*sn,R*cs-S*h*np.sqrt(1-l*l)]
    N=np.c_[-R*Rp/(h*S*L),J/S*sn+l*Rp/L*cs,J/S*cs-l*Rp/L*sn]
    O=np.asarray(prior.cap.rotations(t*q[4],t*q[3],t*q[5]))
    pole=(1-t)*np.array([0.,0.,1.44])+t*q[:3]
    return (X[:-1]-X[-1])@O.T+pole,N[:-1]@O.T


class Screen(fit.Screen):
    def __init__(self,t,data,ceil,caps,held):
        X,N,pc,nc,wc,wN,final=data
        initial=wc
        super().__init__(initial,ceil[:48],caps,held)
        self.t=t;self.X=X;self.N=N;self.U=ceil*1.000001000002
        self.c=wc;self.waist=cKDTree(wc)
        self.body_x=pc;self.body_n=nc
        self.targets=np.r_[pc,pc*SIG];self.normals=np.r_[nc,nc*SIG]
        self.tree=cKDTree(self.targets)
        self.fixed_offsets=[cKDTree(self.targets+sg*r*self.normals) for sg in (-1,1)]
        self.directors=final
        self.signed_angles=prior.cap.sphere(np.full(48,.83),np.arange(48)*np.pi/24)

    def test(self,q,keys=None):
        Y,N=cap_points(self.body,q,self.t,self.quad);Yb=Y*SIG;Nb=N*SIG
        vals=[];active=[];srv=[]
        def append(key,z):
            active.append(key);vals.append(np.ravel(z));srv.append(float(np.min(z)) if len(z) else 5.)
        for b,(x,n,y,m,U) in enumerate(self.blocks(Y,N)):
            if keys is None:v,k=self.cuts(x,n,y,m,U)
            else:
                k=keys[b];v=np.empty(0)
                if len(k):
                    i,j=k[:,:2].astype(int).T;w=k[:,2:]
                    v=U[i,j]-fit.dot(w,y[j]-x[i])
                    for d in (n[i],m[j]):
                        a=np.minimum(np.arcsin(np.minimum(1.,abs(fit.dot(d,w)))),U[i,j]/(2*self.r))
                        v-=self.r*(a-np.sin(a))
            append(k,v)
        def distance(target,src,tree,j,radius,exclude=False):
            k=keys[j] if keys is not None else None
            if k is None:
                d,ii=tree.query(src);idx=np.argsort(d)[:16];k=np.c_[idx,ii[idx]]
            i,h=k.T;append(k,np.linalg.norm(src[i]-target[h],axis=1)-radius)
        distance(self.c,Y,self.waist,3,2*.29627+.002)
        for t,sg in enumerate((-1,1)):
            p=Y+sg*r*N
            distance(self.targets,p,self.tree,4+3*t,r+.0008)
            offset=self.targets+sg*r*self.normals
            distance(offset,Y,self.fixed_offsets[t],5+3*t,r+.0008)
            distance(Yb,p,cKDTree(Yb) if keys is None else None,6+3*t,r+.0008)
        for j,z in ((10,Y[:,2]-.300),(11,1.415-np.linalg.norm(Y,axis=1) if self.t==1 else np.full(len(Y),.05))):
            ix=keys[j] if keys is not None else np.argsort(z)[:10]
            append(ix,z[ix])
        return np.concatenate(vals),active,srv

    def correspondence(self,q):
        Y,N=cap_points(self.signed_angles,q,self.t,self.quad);x,n,D=self.directors
        chord=Y-x;u=fit.unit(chord)
        return dict(chord=[float(np.linalg.norm(chord,axis=1).min()),float(np.linalg.norm(chord,axis=1).max())],
                    lower_tangent_projection=[float(fit.dot(D,u).min()),float(fit.dot(D,u).max())],
                    normal_angle_degrees=np.rad2deg(np.arccos(np.clip(fit.dot(n,N),-1,1))).tolist())


def data(a,c):
    cv=geom.cv;gc=geom.gc;raw=cv.v.yaw.receiver.op.prior.before.read(a.input/'native',c['native']['samples'])
    source=cv.v.yaw.receiver.old.ports.world.Wide(raw,2);W=geom.Reference(source)
    curve,_,_=geom.fit_factor(source,c['shoulder_refinement']['factors'][2])
    marks,ceil,_=geom.ports(a,c,source)
    with np.load(a.input/'route_caps'/'registered-initial-upper-bounds.npz') as z:caps=z['cap']*1.000000011
    out=[];path=a.input/'spectral_parent'
    for rec in c['shoulder_refinement']['controls']:
        with np.load(path/rec['name']) as z:
            ss,u,C,t=z['s'],z['u'],z['controls'],float(z['t'])
        ff=geom.integ.Harmonic(u)
        def at(rad,us):
            w=gc.evaluate(W,curve,t,ff,ss,C,np.array(rad),us)[1]
            return w[0],gc.unit(np.cross(w[2],w[1])),gc.unit(w[1])
        for held in (False,True):
            sites=np.r_[source.grid[np.arange(0,24,3 if held else 5)],source.grid[23]]
            if held:sites=np.unique(np.r_[sites,(source.grid[1:24:2]+source.grid[:23:2])/2])
            X,N,d=at(sites,marks);Us=np.concatenate([ceil(s) for s in sites])
            angles=2*np.pi*(np.arange(111 if held else 64)+(.39 if held else 0))/(111 if held else 64)
            pc,nc,_=at(source.grid[:24:2] if held else source.grid[:24:3],angles)
            wc,wn,_=at([0],np.arange(192)*2*np.pi/192)
            mout=X.reshape(-1,3),N.reshape(-1,3),pc.reshape(-1,3),nc.reshape(-1,3),wc[0],wn[0],(X[-1],N[-1],d[-1])
            obj=Screen(t,mout,Us,caps,held);out.append(obj)
    return out


def stats(group,q):
    return [dict(t=x.t,held=x.held,slack=x.test(q)[2],aligned_front=x.correspondence(q)) for x in group]


def fit_pose(group,q,cap,limits):
    gate=np.array([-.85,-.85,.59,-1.43,-1.43,-3.22,-.995,-.997,-.85,-.38,-3.10])
    high=np.array([.85,.85,1.75,1.43,1.43,3.22,.995,.997,.85,.38,3.10])
    size=np.array([.09,.09,.09,.19,.19,.21,.20,.26,.16,.095,.34])
    work=[o for o in group if o.t in limits and not o.held]
    check=[o for o in group if o.t in limits and o.held]
    # Every accepted pose undergoes a new search for the worst material pair and supporting direction.
    def active(q):return [o.test(q) for o in work+check]
    rec=active(q);current=min(min(r[2]) for r in rec);hist=[];trust=1.
    for i in range(cap):
        if current>.00065:break
        keys=[r[1] for r in rec]
        def frozen(x):return np.concatenate([o.test(x,k)[0] for o,k in zip(work+check,keys)])
        z=frozen(q);eps=1.e-5;E=np.eye(len(q))
        J=np.stack([(frozen(q+eps*e)-frozen(q-eps*e))/(2*eps) for e in E],axis=1)
        scale=size*trust;bounds=list(zip(np.maximum(-1,(gate-q)/scale),np.minimum(1,(high-q)/scale)))+[(None,.002)]
        ans=linprog(np.r_[np.zeros(len(q)),-1.],A_ub=np.c_[-J*scale,np.ones(len(z))],b_ub=z,bounds=bounds,method='highs')
        if not ans.success:raise ArithmeticError(ans.message)
        d=scale*ans.x[:-1];best=None
        for step in (1.,.61,.35,.18,.09,.04,.018):
            x=q+step*d
            if abs(x[8])**2+abs(x[9])**2>=.98 or .832+abs(np.arcsin(x[9]))>=1.54:continue
            try:r=active(x)
            except (ArithmeticError,ValueError,FloatingPointError):continue
            v=min(min(rr[2]) for rr in r)
            if np.isfinite(v) and v>current+5.e-8 and (best is None or v>best[0]):best=(v,step,x,r)
            if best and best[0]>current+.48*(ans.x[-1]-current):break
        old=current
        if best:current,amp,q,rec=best;trust=min(1.,1.18*trust)
        else:amp=0.;trust*=.50
        hist.append([i,old,current,amp])
        if trust<.012:break
    return q,hist


def run(a,c):
    start=time.perf_counter();G=data(a,c);seed=np.array(c['shoulder_refinement']['fit']['q'])
    out=dict(status='fitting',solutions=[])
    def save():out['seconds']=time.perf_counter()-start;(a.out/'summary.json').write_text(json.dumps(out,allow_nan=False)+'\n')
    for i,q0 in enumerate((seed,np.r_[seed[:6]+np.array([-.16,.14,-.07,.14,-.32,.11]),-.77,.63,.23,-.07,-.21])):
        q,first=fit_pose(G,q0.copy(),36,[.5,1.])
        qq,second=fit_pose(G,q,28,[.25,.5,.75,1.])
        h,l,_=prior.state(qq)
        row=dict(seed=i,q=qq.tolist(),h=float(h),pitch=float(l*S),trace=[first,second],states=stats(G,qq))
        out['solutions'].append(row);save()
        if min(min(x['slack']) for x in row['states'])>.0002:break
    out['status']='complete';save()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('input','out','config'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);run(a,json.loads(a.config.read_bytes()))
