"""Fixed radial target and nested physical shape solves with latitude-pair contacts."""
import argparse
import hashlib
import json
from collections import defaultdict
from functools import lru_cache
import numpy as np
from scipy.optimize import linprog
from two_cuff_contact import spectral
from two_cuff_forms import terms
from two_cuff_moments import quadrature
from two_cuff_radial_target import basis
from two_cuff_source_basis import SourceField, SourceKernel

def digest(x):
    return hashlib.sha256(np.asarray(x, dtype='<f8').tobytes()).hexdigest()

def meshes(dense):
    U=lambda n,a:(np.arange(n)+a)*np.pi/n
    Y=lambda n,a:(np.arange(n)+a)/n
    comb=lambda a,b:np.unique(np.r_[a,b])
    rows=[(np.linspace(0,1,38),U(37,.19)),(Y(55,.37),U(37,.19)),(Y(101,.41),U(67,.71)),
         (Y(83,.23),U(51,.53)),(Y(133,.33),U(81,.57)),
         (comb(np.linspace(0,1,31),Y(43,.41)),comb(U(31,.19),quadrature(5)[0])),
         (Y(99,.37),comb(U(61,.67),quadrature(7)[0])),(Y(87,.51),comb(U(69,.29),quadrature(9)[0])),
         (Y(151,.11),comb(U(89,.83),quadrature(11)[0])),(Y(157,.47),comb(U(97,.71),quadrature(13)[0]))]
    if dense:
        rows+=[(comb(np.linspace(0,1,603),Y(457,.39)),comb(U(133,.19),quadrature(13)[0])),
               (Y(1109,.39),comb(U(157,.39),quadrature(17)[0]))]
    return [(y,comb(u,np.mod(-u,np.pi))) for y,u in rows]

class FixedProblem:
    def __init__(self,source,target,shape):
        d=np.load(source);self.x0=d['coeff'];keys=d['keys'];j,m=keys[:,:2].max(0);self.base=(j+1,m)
        self.geom=tuple(float(d[k]) for k in ('length','width','b'))
        self.kernel=SourceKernel(self.base,*self.geom,32)
        f=np.load(target);self.v=f['metric_coeff'];self.n=int(f['segments'])
        if str(f['source_xyz_hash'])!=digest(self.x0):raise ValueError('wrong immutable target source')
        self.shape=shape

    @lru_cache(maxsize=2048)
    def metric(self,y_tuple):
        y=np.array(y_tuple)
        (e,g,ep,gp,gpp),_=self.kernel.radial(y,self.x0)
        v,d,dd=[(t@self.v)[:,None] for t in basis(y,self.n)]
        a=1+v
        return (e,a*a*g,ep,a*a*gp+2*a*d*g,a*a*gpp+4*a*d*gp+2*(d*d+a*dd)*g)

    def values(self,x,y,u):
        model=SourceField(*self.shape,y,u,*self.geom)
        _,s,t,ss,st,tt=model.fields(x);dot=lambda a,b:np.sum(a*b,axis=2)
        n=np.cross(s,t);det=dot(n,n);n/=np.sqrt(det)[:,:,None]
        E,F,G=dot(s,s),dot(s,t),dot(t,t)
        A,B,C=dot(n,ss),dot(n,st),dot(n,tt)
        K=(A*C-B*B)/det;h=(G*A-2*F*B+E*C)/(2*det)
        gap=np.sqrt(np.maximum(0,h*h-K));absolute=np.abs(h)+gap
        e,g,ep,gp,gpp=self.metric(tuple(y))
        kg=-gpp/(2*e*g)+gp*gp/(4*e*g*g)+ep*gp/(4*e*e*g)
        sa=E/e-1;sb=F/np.sqrt(e*g);sc=G/g-1
        gram=abs(sa+sc)/2+np.hypot((sa-sc)/2,sb)
        sig=np.where(y<.2,1.,-1.)[:,None];mask=kg>1e-5
        wrong=(gap-sig*h).max(1)>1e-5
        return [gram,K,abs(K-kg),absolute,np.where(mask,-K,-1e3)],(int(mask.sum()),int(np.sum(mask[:,0]&wrong)))

    def rows(self,x,y,us):
        yt=(y,);ys=np.array(yt);model=SourceField(*self.shape,ys,us,*self.geom);model.jacobian()
        mom=self.metric(yt);zero=np.zeros((1,1,len(x)))
        v,J,_=terms(model,x,True,1.,(1.,1.,1.),(mom,[zero]*5))
        v=v.reshape(-1,7);J=J.reshape(-1,7,len(x));g,dg=spectral(v,J)
        maxk=np.argmax(v[:,5:7],axis=1)+5;i=np.arange(len(v))
        return [dg,J[:,3],np.sign(v[:,3,None])*J[:,3],J[i,maxk],-J[:,3]]

def scan(problem,x,grids,keep=0,block=20):
    groups=[[] for _ in range(5)];all_obs=[]
    for ys,us in grids:
        obs=np.full(5,-np.inf);npos=nbad=0
        for y in np.array_split(ys,(len(ys)+block-1)//block):
            vals,sign=problem.values(x,y,us);npos+=sign[0];nbad+=sign[1]
            for k,v in enumerate(vals):
                if k==1:
                    hi=v.argmax(1);lo=v.argmin(1);i=np.arange(len(y));val=.5*(v[i,hi]-v[i,lo])
                    obs[k]=max(obs[k],val.max())
                    if keep:
                        groups[k].extend((float(z),float(a),float(us[b]),float(us[c])) for z,a,b,c in zip(val,y,hi,lo))
                else:
                    obs[k]=max(obs[k],v.max())
                    if keep:
                        n=min(18,v.size);sel=np.argpartition(v.ravel(),-n)[-n:]
                        groups[k].extend((float(v.ravel()[i]),float(y[i//len(us)]),float(us[i%len(us)]),-1.) for i in sel)
        all_obs.append((obs.tolist(),npos,nbad))
    contacts=[]
    if keep:
        for k,group in enumerate(groups):
            contacts.extend((k,*pt) for pt in sorted(set(group),reverse=True)[:keep] if k!=4 or pt[0]>-1.)
    return np.max([p for p,_,_ in all_obs],axis=0),all_obs,contacts

def run(args):
    start=np.load(args.parent);old=start['coeff'];j,m=start['keys'][:,:2].max(0);layout=(max(j+1,args.radial),m)
    problem=FixedProblem(args.source,args.target,layout);geom=problem.geom
    key=SourceField(*layout,np.array([.25]),np.array([.3]),*geom).keys
    mp=dict(zip(map(tuple,start['keys']),old));x=np.array([mp.get(k,0.) for k in key]);keys=np.array(key)
    grids=meshes(args.dense);old,ob,co=scan(problem,x,grids,args.keep)
    print('fixed entities',digest(problem.x0),digest(problem.v),'position',digest(x),len(x),'grid count',len(grids),
          'metrics Gram/halfspan/Gauss/focal/minusKpos',old.tolist(),'signed_bad',sum(r[2] for r in ob),flush=True)
    for s in range(args.steps):
        if s:old,ob,co=scan(problem,x,grids,args.keep)
        per_y=defaultdict(list)
        for k,val,y,u1,u2 in co:per_y[y].append((k,val,u1,u2))
        A=[];rhs=[];scale=old[:3]
        focal_active=args.focal_goal is not None and old[3]>args.focal_goal
        for y,entries in per_y.items():
            us=np.unique([u for _,_,u1,u2 in entries for u in (u1,u2) if u>=0])
            rows=problem.rows(x,y,us)
            for k,val,u1,u2 in entries:
                i=np.searchsorted(us,u1);g=rows[k][i]
                if k==1:g=.5*(g-rows[k][np.searchsorted(us,u2)])
                if k<=2:A.append(np.r_[g/scale[k],-1.]);rhs.append(-val/scale[k])
                elif k==3 and focal_active:
                    span=old[3]-args.focal_goal
                    A.append(np.r_[g/span,-1.]);rhs.append((args.focal_goal-val)/span)
                else:A.append(np.r_[g,0.]);rhs.append((args.cap if k==3 else args.sign_tol)-val)
        trust=args.trust/(1+keys[:,0]/5+keys[:,1]/5)
        lp=linprog(np.r_[np.zeros(len(x)),1.],A_ub=A,b_ub=rhs,bounds=list(zip(-trust,trust))+[(0,None)],method='highs')
        if not lp.success:print('LP',lp.message,flush=True);break
        print('linear',s+1,len(A),lp.fun,flush=True)
        found=False
        for a in 2.**(-np.arange(12)):
            trial=x+a*lp.x[:-1];p,ob2,_=scan(problem,trial,grids)
            if np.all(p[:3]<old[:3]) and p[3]<=args.cap and (not focal_active or p[3]<old[3]) and np.all([o[2]<=b[2] for o,b in zip(ob2,ob)]):
                x=trial;found=True
                np.savez(args.output,keys=keys,coeff=x,length=geom[0],width=geom[1],b=geom[2])
                print('accepted',s+1,float(a),p.tolist(),[o[2] for o in ob2],digest(x),flush=True);break
        if not found:print('no accepted step; last finite trial',p.tolist(),[o[2] for o in ob2],flush=True);break
    p,ob,_=scan(problem,x,grids)
    print(json.dumps(dict(sha=digest(x),metrics=p.tolist(),grids=ob)),flush=True)

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--source',default='active456.npz');a.add_argument('--target',default='target_fixed.npz')
    a.add_argument('--parent',default='active456.npz');a.add_argument('--output',default='shape456.npz');a.add_argument('--radial',type=int,default=12)
    a.add_argument('--steps',type=int,default=3);a.add_argument('--keep',type=int,default=90);a.add_argument('--cap',type=float,default=2.75)
    a.add_argument('--focal-goal',type=float)
    a.add_argument('--trust',type=float,default=.0003);a.add_argument('--sign-tol',type=float,default=3e-7);a.add_argument('--dense',action='store_true')
    run(a.parse_args())
