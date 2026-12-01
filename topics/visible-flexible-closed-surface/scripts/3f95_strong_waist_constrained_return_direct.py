"""Coupled Cartesian normal directions and nonlinear contact exchange on one complete return band."""
import argparse
from functools import lru_cache
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import linprog


def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    return mod


H=load('3f95_strong_waist_full_return_normal_band')
N=load('3f95_strong_waist_normal_directed_exterior')
K,Q,W,C=H.K,H.Q,H.W,H.C
R,S=K.R,K.S


def report(stage,**data):
    print(json.dumps(dict(stage=stage,**data)),flush=True)


def grid(arc,n,k,dr,du,ns,mode):
    L=arc.length
    mid=([arc.half.mid,L-arc.half.mid] if hasattr(arc,'half') else [])
    s=np.unique(np.r_[0.,L/2,L,mid,L*(np.arange(n)+dr)/n])
    u=2*np.pi*(np.arange(k)+du)/k
    return s,u,Q.Grid(arc,s,u,ns,mode)


def scores(c,grids):
    obs=[g.values(c) for s,u,g in grids]
    return np.max([[x['gram'],x['curvature'],x['positive_K_cone_debt']] for x in obs],axis=0)


def build_normal(arc,grids,c,ns,mode,current,reg,power,check):
    op=H.Operator(arc.length,ns,mode,reg)
    probe=np.sin(np.arange(c.size)*.6180339887498949+.17).reshape(c.shape)
    expected=np.zeros_like(c)
    for s,u,g in grids:
        rec,(z,n,flat,kk,axes,spec,metric)=g.values(c,True)
        sh=(len(s),len(u))
        f=g.f.reshape(sh)[:,0]
        w=.03+(spec/current)**power
        op.add(s,u,f,z[1].reshape(*sh,3),z[2].reshape(*sh,3),flat.reshape(*sh,3),w.reshape(sh))
        if check:
            _,ds,du,dss,dsu,duu=g.A
            V,U=z[1],z[2]
            dv,dw=ds@probe,du@probe
            je=2*np.sum(V*dv,axis=-1)*w
            jf=np.sqrt(2)*np.sum(U*dv+V*dw,axis=-1)/g.f*w
            jg=2*np.sum(U*dw,axis=-1)/g.f**2*w
            expected+=ds.T@(2*V*je[:,None]+np.sqrt(2)*U*(jf/g.f)[:,None])
            expected+=du.T@(np.sqrt(2)*V*(jf/g.f)[:,None]+2*U*(jg/g.f**2)[:,None])
            expected+=reg*(dss.T@(dss@probe)+2*dsu.T@((dsu@probe)/g.f[:,None]**2)
                            +duu.T@((duu@probe)/g.f[:,None]**4))
    if check:
        diff=np.linalg.norm(op.mv(probe.ravel())-expected.ravel())/np.linalg.norm(expected)
        report('physical-band-full-H-versus-JtJ',variables=c.size,stations=sum(len(x)*len(u) for x,u,_ in grids),
               matrix_difference=float(diff),storage_bytes=op.ab.nbytes)
        if diff>2e-10:raise ArithmeticError(('mismatched analytic normal matrix',diff))
    op.factor()
    d=op.inverse(op.rhs)
    residual=np.linalg.norm(op.mv(d)+op.damp*d/op.scale**2-op.rhs)/max(1e-30,np.linalg.norm(op.rhs))
    if residual>1e-6:raise ArithmeticError(('normal solve residual',residual))
    return op,d,float(residual)


def directions(op,first,grids,c,current,kcap,cone,eq,cap,count):
    rows=[];values=[];objective=[]
    for _,_,g in grids:
        for group,(jac,val) in enumerate(Q.contacts(g,c,count)):
            scale=(max(current[0],1e-14),.045,.055)[group]
            offset=(0.,2.59-kcap,-cone)[group]
            rows.extend(jac.reshape(len(val),c.size)/scale)
            values.extend((val+offset)/scale)
            objective.extend([float(group==0)]*len(val))
    if eq is not None:
        for a in eq:
            for axis in np.eye(3):
                for sign in (-1.,1.):
                    delta=sign*a[:,None]*axis/cap
                    rows.append(delta.ravel());values.append(np.sum(delta*c)-1/np.sqrt(3))
                    objective.append(0.)
    rows=np.asarray(rows);values=np.asarray(values);objective=np.asarray(objective)
    # Every column is a genuine position. Convex pricing uses the full coupled
    # inverse with the true metric right hand side available as its own column.
    basis=np.vstack((first,op.inverse(rows.T).T))
    pred=rows@basis.T
    scales=np.maximum(1e-15,np.max(abs(pred),axis=0));basis/=scales[:,None];pred/=scales
    out=[('least-squares',first.reshape(c.shape))]
    for trust in (2.,8.):
        n=len(basis)
        mat=np.vstack((np.c_[pred,-pred,-objective],np.r_[np.ones(2*n),0.]))
        sol=linprog(np.r_[np.zeros(2*n),1.],A_ub=mat,b_ub=np.r_[-values,trust],
                    bounds=[(0,None)]*(2*n+1),method='highs')
        if sol.success:
            d=((sol.x[:n]-sol.x[n:2*n])@basis).reshape(c.shape)
            out.append(('contact-'+str(trust),d))
    return out


class Family:
    def __init__(self,parent,path):
        self.base=parent;self.original=parent.original;self.m=parent.m;self.rb=parent.rb
        self.flat,self.rf,self.width,self.bs=self.m.flat,self.m.rf,self.m.width,self.m.bs
        with np.load(path,allow_pickle=False) as f:
            if (str(f['parent'])!=parent.physical or str(f['g'])!=self.original.metric_id
                or str(f['source'])!=C.sha(__file__) or str(f['normal'])!=C.sha(H.__file__)):
                raise ValueError('wrong coupled normal direction field or solver')
            self.kind=str(f['kind']);self.ns=int(f['spans']);self.modes=int(f['modes']);self.co=f['c']
        if self.kind not in ('outer','center') or self.co.shape[1:]!=((self.ns-1)*(2*self.modes+1),3):
            raise ValueError('incompatible coefficient axes')
        self.arc=W.Through(parent,0.) if self.kind=='outer' else K.Arc(parent,0.)
        self.spl=W.bspline(self.arc.length,self.ns)
        ts=np.linspace(0,np.pi/3,len(self.co))
        self.time=CubicSpline(ts,np.stack([R.Family.change(self,c,h) for c,h in zip(self.co,ts)]))
        self.identity=dict(parent=parent.identity,parent_id=parent.physical,g=self.original.metric_id,
                           wall=self.kind,archive=C.sha(path),source=C.sha(__file__),normal=C.sha(H.__file__),
                           interpolation='cubic of actual corotating position coefficients')
        self.physical=S.identity(self.identity)

    @lru_cache(maxsize=40)
    def at(self,h):
        return R.Family.change(self,self.time(h),-h)

    def six(self,j,x,u,h=0.):
        if self.kind=='center':return K.Family.six(self,j,x,u,h)
        return Q.Band.six(self,j,x,u,h)


def solve(parent,path,kind,ns,modes,phases,steps,reg):
    material=W.material(*W.witnesses(parent))
    coeff=[]
    for itime,t in enumerate(np.linspace(0,1,phases)):
        arc=W.Through(parent,t) if kind=='outer' else K.Arc(parent,t)
        sets=((51,73,.19,.43),(61,85,.66,.23),(71,97,.41,.77),(83,113,.736,.891))
        grids=[grid(arc,n,k,a,b,ns,modes) for n,k,a,b in sets]
        independent=grid(arc,97,139,.327,.634,ns,modes)
        c=np.zeros(((ns-1)*(2*modes+1),3))
        current=scores(c,grids)
        kcap=max(2.703,current[1]+2e-6);cone=max(1e-8,current[2]+2e-7)
        cap=max(1e-10,(material-.1851)/2)
        eq=None
        if kind=='outer' and itime in (0,phases-1):
            eq=np.einsum('i,uj->uij',W.bspline(arc.length,ns)(arc.length/2),
                         W.fvectors(2*np.pi*np.arange(6)/6,modes)[0]).reshape(6,-1)
        report('normal-wall-start',phase=float(t),physical=parent.physical,kind=kind,
               fit=current.tolist(),independent=scores(c,[independent]).tolist())
        for step in range(steps):
            op,d,res=build_normal(arc,grids[:3],c,ns,modes,current[0],reg,2+step%3*2,step==0)
            rays=directions(op,d,grids,c,current,kcap,cone,eq,cap,8+2*(step%3))
            best=None
            for name,direction in rays:
                for alpha in (1.,.5,.22,.09,.03,.009,.003,.0009):
                    proposal=c+alpha*direction
                    if eq is not None and np.max(np.linalg.norm(eq@proposal,axis=1))>cap:continue
                    score=scores(proposal,grids)
                    if score[0]>=current[0]*(1-1e-7) or score[1]>kcap or score[2]>cone:continue
                    if best is None or score[0]<best[0][0]:
                        best=(score,proposal,alpha,name)
            del op
            if best is None:
                report('normal-wall-no-accepted-ray',phase=float(t),step=step+1,relative_normal_residual=res)
                break
            current,c,alpha,name=best
            report('normal-wall-accepted',phase=float(t),step=step+1,scale=alpha,source=name,
                   fit=current.tolist(),relative_normal_residual=res)
        coeff.append(c)
        report('normal-wall-phase-observer',phase=float(t),fit=current.tolist(),
               independent=scores(c,[independent]).tolist())
    np.savez_compressed(path,c=np.stack(coeff),parent=parent.physical,g=parent.original.metric_id,
                        kind=kind,source=C.sha(__file__),normal=C.sha(H.__file__),spans=ns,modes=modes)
    return Family(parent,path)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('exterior','opening','donor','out'):p.add_argument(k,type=Path)
    p.add_argument('--kind',choices=('center','outer'),default='outer')
    p.add_argument('--profile',type=int,default=1)
    p.add_argument('--turn',type=float,default=.65)
    p.add_argument('--lateral',type=float,default=0.)
    p.add_argument('--spans',type=int,default=28)
    p.add_argument('--modes',type=int,default=12)
    p.add_argument('--phases',type=int,default=11)
    p.add_argument('--steps',type=int,default=5);p.add_argument('--regularizer',type=float,default=2e-7)
    p.add_argument('--after',type=Path)
    o=p.parse_args()
    base=N.load_family(o.exterior,o.opening,o.donor,o.profile,o.turn,o.lateral,True)
    if o.after:base=Family(base,o.after)
    result=solve(base,o.out,o.kind,o.spans,o.modes,o.phases,o.steps,o.regularizer)
    report('actual-coupled-normal-return',physical=result.physical,archive=C.sha(o.out),
           identity=result.identity,material=W.material(*W.witnesses(result)),seams=C.H.H.checks(result))
    C.complete(result,91,169,25)
