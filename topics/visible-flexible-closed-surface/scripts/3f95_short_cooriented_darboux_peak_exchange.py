"""Resolve the symmetric taper shoulders and exchange signed physical height-graph peaks."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.linalg import cho_factor,cho_solve

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location('height',HERE/'3f95_short_cooriented_projected_height.py')
H=importlib.util.module_from_spec(sp);sp.loader.exec_module(H)
D=H.D


class Space(H.Floating):
    def mesh(self,s,level):
        x,y=super().mesh(s,level!=0)
        # Original R407 taper changes polynomial at .04, .46, .54, .96,
        # and at the eight background spline spans. Mark both physical signs.
        knots=np.unique(np.r_[0.,.04,.46,.54,.96,1.,np.arange(9)/8])
        x0=s.FLAT+s.LENGTH*knots
        off=[-.00047,0.,.00047] if level==0 else ([-.00081,.00019,.00063] if level==1 else [-.00098,-.00022,.00038,.00092])
        xs=np.r_[np.abs(x),.123,.1682,.171118,.233,.2496,.358865,(x0[:,None]+off).ravel()]
        if level==2:
            xs=np.r_[xs,s.FLAT+s.LENGTH*(np.arange(51)+.673)/51]
            y=np.r_[y,(np.arange(103)+.371)*8*s.WIDTH/103-4*s.WIDTH]
        elif level==1:
            y=np.r_[y,[-.0016905714285723,-.0023086,.0035040714285723]]
        xs=np.unique(xs[(xs>=0)&(xs<=s.END)])
        return np.unique(np.round(np.r_[-xs,xs],14)),np.unique(np.round(y,14))


def active(grid,j,c,dc,W):
    p=grid.position(j,c);V,U=p[1:3];g=grid.g;m=grid.m
    e,f,z=D.dot(V,V)-g.e,D.dot(V,U)-g.f,D.dot(U,U)-g.g
    k=g.f/g.e;d=g.g-k*g.f
    B0=e/g.e;B1=(f-k*e)/np.sqrt(g.e*d);B2=(z-2*k*f+k*k*e)/d
    peak=(abs(B0+B2)+np.hypot(B0-B2,2*B1))*.5
    nx,ny=len(grid.x),len(grid.y);sites=set(np.argsort(peak)[-65:])
    for xx in np.array_split(np.arange(nx),15):
        for yy in np.array_split(np.arange(ny),14):
            ii=(xx[:,None]*ny+yy).ravel()
            sites.add(ii[np.argmax(peak[ii])])
    ids=np.array(sorted(sites));rows=[];intercepts=[]
    n=grid.n;ca=np.column_stack((W[0],dc[:,0]));cb=np.column_stack((W[1],dc[:,1]))
    cz=np.column_stack((np.eye(n),np.zeros(n)))
    for sign in (-1,1):
        t=.5*np.arctan2(sign*2*B1[ids],sign*(B0[ids]-B2[ids]))
        co,si=np.cos(t),np.sin(t)
        a=co/np.sqrt(g.e[ids])-k[ids]*si/np.sqrt(d[ids]);b=si/np.sqrt(d[ids])
        vec=a[:,None]*V[ids]+b[:,None]*U[ids]
        r=m[1][ids].multiply(a[:,None])+m[2][ids].multiply(b[:,None])
        J=2*sign*sum(vec[:,u,None]*(r@zv) for u,zv in enumerate((ca,cb,cz)))
        rows.append(J)
        intercepts.append(sign*(B0[ids]*co**2+2*B1[ids]*co*si+B2[ids]*si**2))
    return np.concatenate(rows),np.concatenate(intercepts)


def dual(prices,intercepts,rho):
    n=len(intercepts);i=intercepts.argmax();z=np.zeros(n);z[i]=1.
    Kz=prices[:,i].copy();tiny=3e-14
    for it in range(16000):
        grad=intercepts-rho*Kz;i=grad.argmax()
        support=np.where(z>1e-14)[0];j=support[np.argmin(grad[support])]
        gap=grad[i]-grad@z
        if gap<tiny:break
        d=prices[i,i]+prices[j,j]-2*prices[i,j]
        if d<1e-30:shift=z[j]
        else:shift=min(z[j],max(0.,(grad[i]-grad[j])/(rho*d)))
        if i==j or shift<1e-19:break
        z[i]+=shift;z[j]-=shift;Kz+=shift*(prices[:,i]-prices[:,j])
    return z,float(gap),it+1


def directions(train,j,c,P,other,jo):
    A,rhs,Gma,rma,Kcurv,dc,W=H.candidates(train,j,c,P,True)
    vals=[active(g,q,c,dc,W) for g,q in [(train,j),(other,jo)]]
    rows=np.concatenate([u[0] for u in vals]);b=np.concatenate([u[1] for u in vals]);pk=b.max()
    # Keep the same physical coefficient map on both meshes. Only the gradient
    # coframe integral defining the candidate was fitted on the first mesh.
    A[:-1,:-1]+=(2e-5)**2*Gma+(3e-5)**2*Kcurv;rhs[:-1]-=(2e-5)**2*rma
    sc=1/np.sqrt(np.maximum(A.diagonal(),A.diagonal().max()*1e-25))
    chol=cho_factor(A*sc[:,None]*sc[None,:]+1e-6*np.eye(len(sc)),lower=True)
    inv=(cho_solve(chol,(rows*sc).T).T)*sc
    K=rows@inv.T;K=(K+K.T)*.5
    med=np.median(np.maximum(np.diag(K)[b>.5*pk],1e-24))
    out=[('physical-L2',H.normstep(A,rhs),0.,0)]
    for gain in (.5,2.,6.):
        rho=pk*gain/med
        w,gap,count=dual(K,b,rho)
        out.append(('signed-'+str(gain),-rho*(w@inv),gap,count))
    return dc,W,out


def read_controls(path,n):
    if not path:return {}
    ans={}
    for line in Path(path).read_text().splitlines():
        if '"stage": "Darboux_reduced_accept"' not in line:continue
        v=json.loads(line[line.index('{'):]);c=np.asarray(v['controls'],dtype='<f8')
        if c.shape!=(n,3) or hashlib.sha256(c.tobytes()).hexdigest()!=v['sha']:
            raise ValueError('invalid recorded physical control')
        ans.setdefault(v['t'],[]).append((v['sha'],c))
    if set(ans)!=set(np.linspace(0,np.pi,5)):raise ValueError('five original physical branches required')
    return ans


def main(n,steps,old_log):
    s=D.SEED.build();sp=Space(n);grids=[D.Grid(s,sp,q) for q in range(3)];a,b,h=grids
    P=H.Project(a.m);old=read_controls(old_log,a.n);out=[];poses={};times=np.linspace(0,np.pi,5)
    def emit(stage,**kw):print(json.dumps(dict(stage=stage,**kw)),flush=True)
    emit('physical_matching_meshes',spaces=[[len(q.x),len(q.y)] for q in grids],controls=a.n)
    for t in times:
        js=[D.parent(q.x,q.y,t) for q in grids];j,jo,jh=js;c=np.zeros((a.n,3))
        base=[v.view(jj,c) for v,jj in zip(grids,js)];obs=base[:]
        keep=[]
        for sha,v in old.get(t,[]):
            o=[g.view(jj,v) for g,jj in zip(grids[:2],js)]
            if all(z['gram']<p['gram'] and z['K']<9.033 for z,p in zip(o,base)):
                keep.append((max(z['gram'] for z in o),sha,v,o))
        if keep:
            _,sha,c,o=min(keep,key=lambda v:v[0]);obs=o+[h.view(jh,c)]
            emit('restored_actual_density_independent_height',t=t,sha=sha,views=obs)
        for step in range(steps):
            dc,W,ds=directions(a,j,c,P,b,jo);best=[]
            for label,d,gap,count in ds:
                for scale in (1.,.5,.25,.125,.0625,.03125):
                    v=c.copy();v[:,2]+=scale*d[:-1]
                    full=H.plane(P,a,j,v)
                    v[:,:2]+=full-dc+scale*d[-1]*dc
                    oa=a.view(j,v);ob=b.view(jo,v)
                    if all(z['gram']<p['gram']-2e-13 and z['K']<9.033 for z,p in zip((oa,ob),obs)) and np.linalg.norm(v[-1])<.00032:
                        best.append((max(oa['gram'],ob['gram']),label,scale,v,[oa,ob],gap,count))
            if not best:
                emit('no_signed_step',t=t,iteration=step,both=obs[:2])
                break
            _,label,scale,c,o,gap,count=min(best,key=lambda v:v[0]);obs=o+[h.view(jh,c)]
            emit('signed_height_position',t=t,iteration=step,method=label,scale=scale,gap=gap,dual_iterations=count,
                 parent=base,observations=obs,sha=hashlib.sha256(c.astype('<f8').tobytes()).hexdigest(),controls=c.tolist())
        out.append(c.copy())
        if t in (0.,np.pi):
            j0=D.parent(np.array([0.]),np.array([s.H_CENTER]),t);pt=j0[0,0]+c[-1];u=j0[2,0]
            poses[t]=(pt[1],pt[2],np.arctan2(u[2],u[1]))
    yi,zi,ai=poses[0.];_,zf,af=poses[np.pi];d=ai-af
    support=(.70960-yi)*np.sin(d)-2*.228056473465*np.sin(d/2)**2+zi*np.cos(d)-zf
    peaks=np.zeros(2);kw=0.
    for t in np.linspace(0,np.pi,17):
        i=min(np.searchsorted(times,t,side='right')-1,3);z=(t-times[i])/(times[i+1]-times[i]);u=z**3*(10-15*z+6*z*z)
        c=(1-u)*out[i]+u*out[i+1];j=D.parent(h.x,h.y,t)
        x,y=h.view(j,np.zeros_like(c)),h.view(j,c);peaks=np.maximum(peaks,[x['gram'],y['gram']]);kw=max(kw,y['K'])
        emit('third_physical_positions',t=t,parent=x,actual=y)
    emit('signed_height_complete_observation',peaks=peaks.tolist(),K=kw,held=support)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--steps',type=int,default=3);p.add_argument('--n',type=int,default=7)
    p.add_argument('--old-log',type=Path);a=p.parse_args();main(a.n,a.steps,a.old_log)
