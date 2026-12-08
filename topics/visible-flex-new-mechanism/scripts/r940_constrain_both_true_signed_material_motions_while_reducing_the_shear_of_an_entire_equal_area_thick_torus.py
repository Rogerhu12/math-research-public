"""Optimize determinant-one material shears with signed physical endpoint distances enforced in every direction."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import minimize
import geometry as E
import area_coords as ac
import area_shear as sh
from sections import signed_witness

diam=2.66478

def positions(obj,z,area):
    y,J=obj.maps[0].inverse(z)
    R=E.Registered(obj.world,obj.t,obj.c,ac.pos(y))
    s=np.sqrt(area/obj.area)
    return s*R.Y,s*J.swapaxes(-1,-2)@R.Ty

def witness(X,Y,w,sign):
    w=np.maximum(0.,w);w=w/w.sum()
    a=w@X;b=w@Y;u,_,vh=np.linalg.svd((X-a).T@(w[:,None]*(Y-b)))
    rot=(u*np.array([1.,1.,sign*np.sign(np.linalg.det(u@vh))]))@vh
    e=Y-b-(X-a)@rot
    r=np.sqrt(np.sum(w*(e*e).sum(1)))
    return r/diam,w[:,None]*e/(diam*r)

class ActiveMotion:
    def __init__(self,first,last,z,q):
        self.last=last;self.A0=first.area;self.sides=[]
        k=q.reshape(sh.nclock-1,4,sh.nc)[-1]
        x,_,_=sh.mapjet(z,k);X,_=positions(first,z,self.A0);Y,_=positions(last,x,self.A0)
        for sign in (1,-1):
            item=signed_witness(X,Y,sign)
            ids=np.array(item['labels'])
            self.sides.append((z[ids],X[ids],np.array(item['weights']),sign))
    def eval(self,q):
        a=q.reshape(sh.nclock-1,4,sh.nc);values=[];gr=[]
        for z,X,w,sign in self.sides:
            x,J,memo=sh.mapjet(z,a[-1],True)
            Y,T=positions(self.last,x,self.A0)
            f,load=witness(X,Y,w,sign);cx=np.einsum('pi,pji->pj',load,T)
            d=np.zeros_like(a)
            d[-1]=sh.reverse(cx,np.zeros_like(J),memo)
            values.append(f);gr.append(d.ravel())
        return np.array(values),np.array(gr)

def prices(w,C,q,n,m,phases):
    z=ac.asgrid(n,m,.191);bank=[];positions0=[];area=None;det=0.
    for t in np.linspace(0,1,phases):
        obj=ac.Material(w,C,t,159,167)
        if area is None:area=obj.area
        d=np.einsum('k,kij->ij',sh.hats(t)[1:],q.reshape(sh.nclock-1,4,sh.nc))
        x,J,_=sh.mapjet(z,d);Y,M,v=obj.evaluate(x,0,area);det=max(det,v);bank.append(J.swapaxes(-1,-2)@M@J)
        if t==0 or t==1:positions0.append(Y)
    center,_=ac.center_stats(np.stack(bank))
    return dict(center=center,det_error=det,signed=[signed_witness(*positions0,k)['lower']/diam for k in (1,-1)])

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    C=np.load(p/'actual-diameter-torus-shape-registration-and-target.npz')['controls'];world=E.World(p)
    prior=np.load(p/'whole-area-Hamiltonian-shear-controls.npz')['control']
    ts=np.linspace(0,1,17);work=ac.asgrid(33,39,.192);z0=ac.asgrid(57,65,0.)
    zanchor=ac.asgrid(37,43,.191);first=ac.Material(world,C,0.,159,167);last=ac.Material(world,C,1.,159,167)
    F=[]
    for t in ts:
        obj=ac.Material(world,C,t,149,157);Y,M,_=obj.evaluate(z0,0,first.area)
        F.append(sh.Field(M,57,65))
    P=sh.Problem(ts,F,work,np.empty((0,2)),[])
    q=prior.copy();fraction=1.
    for _ in range(9):
        motion=ActiveMotion(first,last,zanchor,q);val,_=motion.eval(q)
        if min(val)>.307:break
        fraction*=.78;q=prior*fraction
    if min(val)<=.305:raise ArithmeticError('initial two signed witnesses need a smaller fraction')
    direction=np.random.default_rng(61).normal(size=q.shape);direction/=np.linalg.norm(direction)
    v,J=motion.eval(q);tests=[]
    for e in (1e-6,2e-7):
        fd=(motion.eval(q+e*direction)[0]-motion.eval(q-e*direction)[0])/(2*e)
        tests.append(float(max(abs(fd-J@direction))))
    if min(tests)>1e-6:raise ArithmeticError('true endpoint signed-motion derivative '+str(tests))
    baseline=prices(world,C,q,37,43,33);history=[];retained=q.copy()
    for stage in range(2):
        if stage:motion=ActiveMotion(first,last,ac.asgrid(47,53,.217),retained)
        cache={}
        def both(x):
            k=x.tobytes()
            if cache.get('key')!=k:cache.update(key=k,val=motion.eval(x))
            return cache['val']
        cons=dict(type='ineq',fun=lambda x:both(x)[0]-.302,
                  jac=lambda x:both(x)[1])
        opt=minimize(lambda x:P.cost(x,0.),retained,jac=True,method='SLSQP',constraints=[cons],
            bounds=[(-.083,.083)]*len(q),options=dict(maxiter=75,ftol=1e-9,disp=False))
        cost=float(opt.fun);val=both(opt.x)[0];report=prices(world,C,opt.x,37,43,33)
        old=prices(world,C,retained,37,43,33)
        accepted=(min(val)>.30199 and min(report['signed'])>.30 and report['center']['upper']<old['center']['upper'])
        history.append(dict(stage=stage,iterations=int(opt.nit),status=int(opt.status),cost=cost,
                            exact_endpoint_rows=val.tolist(),held=report,previous=old,accepted=bool(accepted)))
        print('macro-constrained full area shear',history[-1],flush=True)
        if not accepted:break
        retained=opt.x.copy()
    fine=prices(world,C,retained,47,53,65)
    final=dict(fraction=fraction,initial_two_witnesses=v.tolist(),signed_motion_FD=tests,
               baseline=baseline,states=history,independent=fine)
    np.savez_compressed(o/'whole-signed-macro-constrained-area-shear.npz',control=retained,
                        preliminary=prior*fraction,order=0)
    (o/'all-time-area-shear-with-real-signed-motion-constraints.json').write_text(json.dumps(final,indent=1))
    print('retained physical area chart with both actual endpoint motions',final,flush=True)
if __name__=='__main__':main()
