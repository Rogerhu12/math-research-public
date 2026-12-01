"""Contact exchange for the complete closed position, including a true paired Cauchy response."""
from pathlib import Path
import argparse
import hashlib
import importlib.util
import json
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import linprog
def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
M=load('3f95_strong_waist_two_bearing_rims_normal')
Arc=load('3f95_strong_waist_bearing_arclength_return')

class Observer:
    def __init__(self,parent,alternates,level,grid,shift):
        self.g=M.Grid(parent,level,grid,shift);self.data=[];self.data0=[]
        self.response=[]
        for j,x,u,B,gg,wh,kg,base in self.g.groups:
            records=[]
            for it,tw in enumerate(self.g.time):
                t=(1-tw[1])/2
                ds=[alt.six(j,x,u,t*np.pi/3).reshape(6,-1,3)-base[it] for alt in alternates]
                records.append(np.stack(ds,axis=-1))
            self.data0.append([v.copy() for v in base])
            self.response.append(records)
    def update(self,a):
        for gi,(j,x,u,B,g,wh,kg,base) in enumerate(self.g.groups):
            for it,tw in enumerate(self.g.time):
                w=a.reshape(-1,2)@tw[:2]
                base[it]=self.data0[gi][it]+np.einsum('kncj,j->knc',self.response[gi][it],w)
    def score(self,c,a):
        self.update(a);return self.g.evaluate(c)
    def contacts(self,c,a,nsite=3):
        self.update(a);out=[]
        for it,tw in enumerate(self.g.time):
            cc=(tw@c.reshape(len(tw),-1)).reshape(-1,3)
            def append(v,Q,site,kind):
                grads=np.zeros((len(site),cc.size));extra=np.zeros((len(site),a.size))
                for der,fac in Q:
                    grads+=(B[der,site,:,None]*fac[:,None,:]).reshape(len(site),-1)
                    ds=self.response[gi][it][der,site]
                    xgrad=np.einsum('sc,scd->sd',fac,ds)
                    extra+=(xgrad[:,:,None]*tw[:2]).reshape(len(site),-1)
                rows=(grads[:,None,:]*tw[None,:,None]).reshape(len(site),-1)
                rows=np.column_stack((rows,extra))
                out.extend([(float(y),row,kind) for y,row in zip(v,rows)])
            for gi,(j,x,u,B,g,wh,kg,base) in enumerate(self.g.groups):
                p,V,U,A,F,D=base[it]+B@cc
                I=np.empty_like(g);I[:,0,0]=M.dot(V,V);I[:,1,1]=M.dot(U,U);I[:,0,1]=I[:,1,0]=M.dot(V,U)
                dv,ve=np.linalg.eigh(wh@(I-g)@wh.swapaxes(-1,-2))
                for sign,k in ((-1,0),(1,1)):
                    vals=sign*dv[:,k];ix=np.argsort(vals)[-nsite:]
                    uv=(wh[ix].swapaxes(-1,-2)@ve[ix,:,k,None])[...,0]
                    aa,bb=uv[:,0,None],uv[:,1,None];T=aa*V[ix]+bb*U[ix]
                    append(vals[ix],[(1,2*sign*aa*T),(2,2*sign*bb*T)],ix,'metric')
                N=np.cross(V,U);area=np.linalg.norm(N,axis=-1);normal=N/area[:,None]
                W=np.linalg.inv(np.linalg.cholesky(I));II=np.empty_like(g)
                II[:,0,0]=M.dot(A,normal);II[:,1,1]=M.dot(D,normal);II[:,0,1]=II[:,1,0]=M.dot(F,normal)
                kap,vec=np.linalg.eigh(W@II@W.swapaxes(-1,-2))
                for sign,k in ((-1,0),(1,1)):
                    vals=sign*kap[:,k];ix=np.argsort(vals)[-nsite:]
                    v=kap[ix,k];uv=(W[ix].swapaxes(-1,-2)@vec[ix,:,k,None])[...,0]
                    aa,bb=uv[:,0,None],uv[:,1,None];T=aa*V[ix]+bb*U[ix]
                    acc=aa**2*A[ix]+2*aa*bb*F[ix]+bb**2*D[ix];n=normal[ix]
                    tan=(acc-n*M.dot(acc,n)[:,None])/area[ix,None]
                    fac=[np.cross(U[ix],tan)-2*v[:,None]*aa*T,np.cross(tan,V[ix])-2*v[:,None]*bb*T,
                         aa**2*n,2*aa*bb*n,bb**2*n]
                    append(vals[ix],[(i,sign*vv) for i,vv in enumerate(fac,1)],ix,'curvature')
        return out

def run(o):
    parent=M.P.Family(o.parent);changed=M.P.Family(o.changed);arc=Arc.Family(o.parent,.56,3.5)
    paths=sorted(Path(o.out).glob('physical-1-*.npz'))
    if not paths:raise ValueError('missing actual final second-level position')
    path=paths[-1]
    with np.load(path) as z:
        c=z['c'].copy();level=tuple(map(int,z['level']))
        if str(z['parent'])!=parent.physical or str(z['field'])!=hashlib.sha256(c.tobytes()).hexdigest():
            raise ValueError('invalid physical replay binding')
    out=Path(o.out);a=np.zeros(4);solutions=[]
    fit=Observer(parent,[arc,changed],level,(20,47,7),.171)
    test=Observer(parent,[arc,changed],level,(23,55,9),.613)
    identity=dict(parent=parent.physical,arc=arc.physical,alternate=changed.physical,
                  input_archive=hashlib.sha256(path.read_bytes()).hexdigest(),input_coeff=hashlib.sha256(c.tobytes()).hexdigest(),
                  target=parent.original.metric_id,parameterization='arc and changed-bearing response, each linear in 1-2t',
                  source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    M.write(out,'response-initial',dict(stage='initial physical responses',identity=identity,
            fit=fit.score(c,a),independent=test.score(c,a)))
    for step in range(o.steps):
        v=fit.score(c,a);w=test.score(c,a);pk=max(v['K'],w['K']);pm=max(v['peak'],w['peak'])
        items=fit.contacts(c,a)+test.contacts(c,a)
        val=np.array([y for y,_,k in items]);isg=np.array([k=='metric' for y,r,k in items])
        G=np.stack([r for _,r,_ in items]);del items
        fit.update(a)
        _,H,rhs=fit.g.evaluate(c,.12)
        H.flat[::len(H)+1]+=.001*(1+np.diag(H).copy())
        factor=cho_factor(H,overwrite_a=True);del H
        good=[]
        for mask in (isg,~isg):
            chosen=np.flatnonzero(mask);chosen=chosen[np.argsort(val[chosen])[::-1]]
            unit=[]
            for k in chosen:
                p=G[k,:c.size];norm=np.linalg.norm(p)
                if norm<1e-13:continue
                z=p/norm
                if any(abs(np.dot(z,q))>.985 for q in unit):continue
                good.append(k);unit.append(z)
                if len(unit)>=28:break
        rays=cho_solve(factor,np.column_stack((rhs,G[good,:c.size].T)))
        B=np.zeros((c.size+len(a),rays.shape[1]+len(a)))
        B[:c.size,:rays.shape[1]]=rays;B[c.size:,rays.shape[1]:]=np.eye(len(a))
        # Normalize each full physical column by its largest current signed contact response.
        response=G@B
        den=np.maximum(np.max(abs(response[isg]),axis=0),.16*np.max(abs(response[~isg]),axis=0))
        scale=np.minimum(1/np.maximum(den,1e-12),.2/np.maximum(1e-14,np.max(abs(B[:c.size]),axis=0)))
        scale=np.minimum(scale,.75/np.maximum(1e-14,np.max(abs(B[c.size:]),axis=0)))
        B*=scale;response*=scale
        accepted=False
        for curvstep in (.12,.04,0.):
            slope=np.where(isg,1.,(pk-2.65)/pm if pk>2.8 else 0.)
            bound=np.where(isg,0.,pk-slope*pm-curvstep)-val
            A=np.column_stack((response,-slope));cost=np.r_[np.zeros(B.shape[1]),1.]
            box=np.column_stack((B[c.size:],np.zeros(len(a))))
            A=np.vstack((A,box,-box));bound=np.r_[bound,1.50-a,1.50+a]
            lp=linprog(cost,A_ub=A,b_ub=bound,bounds=[(-.5,.5)]*B.shape[1]+[(0,None)],method='highs')
            if not lp.success:continue
            direction=B@lp.x[:-1];dc,da=direction[:c.size].reshape(c.shape),direction[c.size:]
            for alpha in (1.,.7,.5,.35,.20,.12,.07,.04,.02,.01):
                nc=c+alpha*dc;na=a+alpha*da
                try:v=fit.score(nc,na);w=test.score(nc,na)
                except np.linalg.LinAlgError:continue
                if max(v['K'],w['K'])>max(pk,2.68)*1.0003 or max(v['peak'],w['peak'])>=pm*(1-1e-7):continue
                if min(v['min_det'],w['min_det'])<.0001:continue
                c,a=nc,na;accepted=True;sha=hashlib.sha256(c.tobytes()+a.tobytes()).hexdigest()
                dest=out/('exchange-'+str(step)+'.npz')
                np.savez_compressed(dest,c=c,a=a,level=level,identity=json.dumps(identity,sort_keys=True),field=sha)
                rec=dict(stage='accepted joint full-body and bearing response',step=step,alpha=alpha,field=sha,
                      archive=hashlib.sha256(dest.read_bytes()).hexdigest(),response_coefficients=a.tolist(),
                      fit=v,independent=w,lp_peak=lp.fun,rays=B.shape[1],contacts=len(val))
                M.write(out,'response-step-'+str(step),rec);solutions.append(sha);break
            if accepted:break
        if not accepted:break
    del fit,test
    obs=Observer(parent,[arc,changed],level,(31,67,13),.417)
    M.write(out,'response-terminal',dict(stage='independent complete physical response',accepted=len(solutions),
          identity=identity,field=hashlib.sha256(c.tobytes()+a.tobytes()).hexdigest(),response=a.tolist(),
          independent=obs.score(c,a),grid=[31,67,13]))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('parent');p.add_argument('changed');p.add_argument('out')
    p.add_argument('--steps',type=int,default=8);run(p.parse_args())
