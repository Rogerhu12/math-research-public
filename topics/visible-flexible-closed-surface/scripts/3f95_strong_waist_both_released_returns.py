"""Open both continuous return walls of the real released R451 family beyond its protected annuli."""
import argparse
from functools import lru_cache
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import PchipInterpolator


def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    return mod


R=load('3f95_strong_waist_reciprocal_free_opening')
B,W,C,S=R.B,R.W,R.C,R.S
hot=W.O.N.hot


class InnerArc:
    def __init__(self,f,t):
        self.f=f;self.time=t;self.x=np.unique(np.r_[np.linspace(0,1,4097),.045])
        g,_,K=f.original.geometry(2,self.x,np.array([.15]));ss=cumulative_simpson(np.sqrt(g[:,0,0,0]),x=self.x,initial=0.)
        self.mid=ss[-1];self.length=2*self.mid
        self.fromx=PchipInterpolator(self.x,ss);self.map=PchipInterpolator(ss,self.x)
        self.rad=PchipInterpolator(ss,np.sqrt(g[:,0,1,1]));self.kg=PchipInterpolator(ss,K[:,0])
        self.branches=[]
        for a,b in np.flatnonzero(np.diff(np.r_[False,K[:,0]>1e-10,False].astype(int))).reshape(-1,2):
            s=ss[a:b]
            vv=s[np.linspace(0,len(s)-1,min(7,len(s))).astype(int)]
            z=self.baseline(vv,2*np.pi*(np.arange(31)+.13)/31,0.)
            _,V,U,A,B,D=z;n=np.cross(V,U);n/=np.linalg.norm(n,axis=-1)[...,None]
            signs=np.sum(n*D,axis=-1)/np.sum(U*U,axis=-1)
            self.branches.append((s[0],s[-1],1 if np.median(signs)>0 else -1))
    def fold(self,s):return np.minimum(s,self.length-s)
    def fv(self,s):return self.rad(self.fold(s))
    def Kg(self,s):return self.kg(self.fold(s))
    def orientation(self,s):
        if not self.branches:return np.ones_like(s)
        s=self.fold(s)
        ds=np.stack([np.maximum(np.maximum(a-s,s-b),0) for a,b,_ in self.branches])
        return np.array([sgn for _,_,sgn in self.branches])[ds.argmin(axis=0)]
    def scalar(self,j,x):
        return self.fromx(x) if j==2 else self.length-self.fromx(1-x)
    def baseline(self,s,u,t=None):
        h=(self.time if t is None else t)*np.pi/3
        out=np.empty((6,len(s),len(u),3));a=self.fold(s)
        for j,mask in ((2,s<=self.mid),(3,s>self.mid)):
            if not mask.any():continue
            v=np.clip(self.map(np.clip(a[mask],0,self.mid)),0,1)
            x=v if j==2 else 1-v
            z=self.f.six(j,x,u,h);g,gam,_=self.f.original.geometry(j,x,np.array([.15]))
            e=g[:,0,0,0]
            out[:,mask]=S.apply_radial(z,1/np.sqrt(e),-gam[:,0,0,0]/e)
        return out


class Grid(W.O.B.Grid):
    def values(self,c,full=False):
        if np.any(self.kg>1e-10):return super().values(c,full)
        z=self.base+np.stack([a@c for a in self.A]);_,v,u,a,b,d=z
        X=np.stack((v,u),axis=1);I=X@X.swapaxes(1,2)
        n=np.cross(v,u);area=np.linalg.norm(n,axis=1)
        if area.min()<1e-8:raise ValueError('singular inner field')
        n/=area[:,None];dot=lambda p:np.sum(p*n,axis=1)
        ii=np.stack((dot(a),dot(b),dot(b),dot(d)),axis=-1).reshape(-1,2,2)
        iv=np.linalg.inv(np.linalg.cholesky(I));eig,q=np.linalg.eigh(iv@ii@iv.swapaxes(1,2))
        flat=np.stack((I[:,0,0]-1,np.sqrt(2)*I[:,0,1]/self.f,I[:,1,1]/self.f**2-1),axis=1)
        spec=(abs(flat[:,0]+flat[:,2])+np.hypot(flat[:,0]-flat[:,2],np.sqrt(2)*flat[:,1]))/2
        obs=dict(gram=float(spec.max()),curvature=float(abs(eig).max()),positive_K_cone_debt=0.,
                 positive_count=0,min_area=float(area.min()))
        return (obs,(z,n,flat,eig,iv.swapaxes(1,2)@q,spec,I)) if full else obs


def contacts(grid, C, count=20):
    rec, (z,n,flat,kappa,Q,spec,I) = grid.values(C, True)
    _,v,u,a,b,d = z
    _,ds,du,dss,dsu,duu = grid.A
    nmat=grid.f.size
    M=np.empty((nmat,2,2)); M[:,0,0]=flat[:,0]; M[:,1,1]=flat[:,2]
    M[:,0,1]=M[:,1,0]=flat[:,1]/np.sqrt(2)
    ev,Y=np.linalg.eigh(M)
    lines=[[],[],[]];values=[[],[],[]]
    for j,sign in ((0,-1.),(1,1.)):
        value=sign*ev[:,j]; ix=hot(value,grid,count)
        ca=Y[ix,0,j];cb=Y[ix,1,j]/grid.f[ix]
        t=v[ix]*ca[:,None]+u[ix]*cb[:,None]
        grad=2*sign*(ca[:,None]*ds[ix]+cb[:,None]*du[ix])[:,:,None]*t[:,None,:]
        lines[0].append(grad);values[0].append(value[ix])
    for j in (0,1):
        for group,sign,value in ((1,-1. if j==0 else 1.,(-1. if j==0 else 1.)*kappa[:,j]-2.59),
                                (2,np.where(grid.sign>0,-1.,1.),grid.kg/2.615-grid.sign*kappa[:,j])):
            if group==2:
                value=np.where((grid.kg>1e-10)&((grid.sign>0) if j==0 else (grid.sign<0)),value,-np.inf)
            ix=hot(value,grid,count)
            if not len(ix):
                continue
            ca,cb=Q[ix,0,j], Q[ix,1,j]
            tang=ca[:,None]*v[ix]+cb[:,None]*u[ix]
            acc=ca[:,None]**2*a[ix]+2*(ca*cb)[:,None]*b[ix]+cb[:,None]**2*d[ix]
            J=np.stack((v[ix],u[ix]),axis=1)
            coef=np.linalg.solve(I[ix],J@acc[...,None])[...,0]
            bend=ca[:,None]**2*dss[ix]+2*(ca*cb)[:,None]*dsu[ix]+cb[:,None]**2*duu[ix]-coef[:,:1]*ds[ix]-coef[:,1:]*du[ix]
            grad=bend[:,:,None]*n[ix,None,:]-2*(ca[:,None]*ds[ix]+cb[:,None]*du[ix])[:,:,None]*(kappa[ix,j,None]*tang)[:,None,:]
            grad*=sign if np.isscalar(sign) else sign[ix,None,None]
            lines[group].append(grad);values[group].append(value[ix])
    return [(np.concatenate(x),np.concatenate(y)) if len(x) else (np.empty((0,C.shape[0],3)),np.empty(0)) for x,y in zip(lines,values)]


def solve(parent,out,ns,mode,nphase,steps,kind):
    from scipy.linalg import cho_factor,cho_solve
    from scipy.optimize import linprog
    anchors=W.witnesses(parent);initial_mat=W.material(*anchors)
    coeffs=[]
    for itime,t in enumerate(np.linspace(0,1,nphase)):
        arc=InnerArc(parent,t) if kind=="inner" else W.Through(parent,t);L=arc.length
        def build(n,k,dr,du):
            special=[arc.half.mid,L-arc.half.mid] if kind=='outer' else []
            s=np.unique(np.r_[0.,L/2,L,special,L*(np.arange(n)+dr)/n])
            u=2*np.pi*(np.arange(k)+du)/k;g=Grid(arc,s,u,ns,mode)
            return g
        grids=[build(n,k,dr,du) for n,k,dr,du in ((64,85,.19,.43),(70,94,.66,.23),(79,103,.41,.77))]
        test=build(93,139,.736,.891)
        final_test=build(109,161,.327,.634)
        allg=grids+[test]
        def score(z,gs):
            a=[g.values(z) for g in gs]
            return np.max([[x['gram'],x['curvature'],x['positive_K_cone_debt']] for x in a],axis=0)
        g=grids[0];c=np.zeros((len(g.A[0].T),3));i0=score(c,allg);current=i0.copy()
        Kcap=max(i0[1]+.00002,2.703);cone=i0[2]+.00002
        _,ds,du,dss,dsu,duu=g.A;f=g.f[:,None]
        h=(ds.T@ds+(du/f).T@(du/f)+dss.T@dss+2*(dsu/f).T@(dsu/f)+(duu/f**2).T@(duu/f**2))/len(f)
        h.flat[::len(h)+1]+=1e-7
        chol=cho_factor(h);fvec=W.fvectors(2*np.pi*np.arange(6)/6,mode)[0]
        eq=np.einsum('i,uj->uij',W.bspline(L,ns)(L/2),fvec).reshape(6,-1)
        # Eight extra material marks move with the two opposite rim translations.
        cap=max(.00005,(initial_mat-.1853)/2)
        print(json.dumps(dict(band=kind,stage='two-free-closed-start',t=t,physical=parent.physical,fit=current.tolist(),independent=score(c,[test]).tolist(),Kcap=Kcap,cone=cone)),flush=True)
        for it in range(steps):
            contact_sets=[contacts(g,c,14+2*(it%3)) for g in allg];rows=[];vals=[];coef=[]
            for q in contact_sets:
                for k,(jac,val) in enumerate(q):
                    scale=(current[0],.06,.075)[k]
                    intercept=(val if k==0 else val+2.59-Kcap if k==1 else val-cone)/scale
                    rows.extend(jac/scale);vals.extend(intercept);coef.extend([float(k==0)]*len(val))
            if kind=='outer' and itime in (0,nphase-1):
                pr=eq
                for v0 in pr:
                    for d in np.eye(3):
                        for sign in (-1.,1.):
                            jac=sign*v0[:,None]*d
                            rows.append(jac/cap);vals.append(np.sum(jac*c)/cap-1/np.sqrt(3));coef.append(0.)
            rows=np.array(rows);vals=np.array(vals);coef=np.array(coef)
            rays=cho_solve(chol,rows.transpose(1,0,2).reshape(len(h),-1)).reshape(len(h),len(rows),3).transpose(1,0,2)
            rn=np.maximum(1e-15,np.sqrt(np.maximum(0,np.einsum('ijk,ijk->i',rays,rows))));rays/=rn[:,None,None]
            basis=rays.reshape(len(rows),-1);dual=rows.reshape(len(rows),-1)@basis.T
            scales=np.maximum(1e-9,np.max(abs(dual),axis=0));basis/=scales[:,None];dual/=scales
            n=len(rows);selected=[]
            for trust in (2.,8.):
                A=np.vstack((np.c_[dual,-dual,-coef],np.r_[np.ones(2*n),0.]));bb=np.r_[-vals,trust]
                result=linprog(np.r_[np.zeros(2*n),1.],A_ub=A,b_ub=bb,bounds=[(0,None)]*(2*n)+[(0,None)],method='highs')
                if not result.success:continue
                d=((result.x[:n]-result.x[n:2*n])@basis).reshape(c.shape)
                for a in (1.,.55,.24,.09,.035,.012):
                    q=c+a*d;s=score(q,allg)
                    if s[0]>=current[0]*(1-2e-7) or s[1]>Kcap or s[2]>cone:continue
                    if kind=='outer' and itime in (0,nphase-1) and np.max(np.linalg.norm(eq@q,axis=1))>cap:continue
                    selected.append((s[0],s[2],q,s,a,trust))
            if not selected:break
            _,_,c,current,a,trust=min(selected,key=lambda x:x[:2])
            print(json.dumps(dict(band=kind,stage='two-free-closed-accepted',t=t,step=it+1,alpha=a,trust=trust,fit=current.tolist())),flush=True)
        coeffs.append(c)
        print(json.dumps(dict(band=kind,stage='two-free-closed-observer',t=t,score=score(c,[final_test]).tolist())),flush=True)
    np.savez_compressed(out,c=np.stack(coeffs),parent=parent.physical,g=parent.original.metric_id,
                        source=C.sha(__file__),spans=ns,modes=mode,kind=kind)


class Band:
    def __init__(self,parent,filename,kind):
        self.base=parent;self.original=parent.original;self.m=parent.m
        self.flat,self.rf,self.width,self.bs=self.m.flat,self.m.rf,self.m.width,self.m.bs
        self.rb=parent.rb;self.kind=kind
        with np.load(filename,allow_pickle=False) as z:
            if str(z['parent'])!=parent.physical or str(z['kind'])!=kind or str(z['source'])!=C.sha(__file__) or str(z['g'])!=self.original.metric_id:
                raise ValueError('different true two-wall field')
            self.ns=int(z['spans']);self.modes=int(z['modes']);self.co=z['c']
        self.arc=InnerArc(parent,0) if kind=='inner' else W.Through(parent,0)
        self.spl=W.bspline(self.arc.length,self.ns)
        self.body=np.stack([R.Family.change(self,c,h) for c,h in zip(self.co,np.linspace(0,np.pi/3,len(self.co)))])
        self.identity=dict(parent=parent.identity,base=parent.physical,wall=kind,archive=C.sha(filename),source=C.sha(__file__),g=self.original.metric_id)
        self.physical=S.identity(self.identity)
    change=R.Family.change
    at=R.Family.at
    def six(self,j,x,u,h=0.):
        z=self.base.six(j,x,u,h);x=np.asarray(x);u=np.asarray(u)
        if self.kind=='inner':
            if j not in (2,3):return z
            sc=self.arc.scalar(j,x);mask=np.ones(len(x),dtype=bool);sgn=1
        else:
            if j not in (0,1,4,5):return z
            sc,mask=self.arc.half.scalar(j,x)
            sc=sc[mask] if j<3 else self.arc.length-sc[mask]
            sgn=-1
        if not mask.any():return z
        co=self.at(float(h)).reshape(self.ns-1,2*self.modes+1,3)
        ang=W.fvectors(u,self.modes)
        d=np.stack([np.einsum('ri,iuc->ruc',self.spl(sc,a),np.einsum('uk,ikc->iuc',ang[b],co))
                    for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])
        g,ga,_=self.original.geometry(j,x[mask],np.array([.173]))
        ds=sgn*np.sqrt(g[:,0,0,0]);z[:,mask]+=S.apply_radial(d,ds,ds*ga[:,0,0,0]);return z


def load_family(exterior,first,inner,outer=None):
    p=Band(R.load_family(exterior,first),inner,'inner')
    return p if outer is None else Band(p,outer,'outer')


if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('exterior',type=Path);a.add_argument('opening',type=Path)
    a.add_argument('dir',type=Path);a.add_argument('--steps',type=int,default=12)
    v=a.parse_args();v.dir.mkdir(parents=True,exist_ok=True);p=R.load_family(v.exterior,v.opening)
    for kind,ns,modes,nphase in [('inner',22,8,5),('outer',32,13,7)]:
        f=v.dir/(kind+'.npz');solve(p,f,ns,modes,nphase,v.steps,kind);p=Band(p,f,kind)
        C.complete(p,77,157,17)
        print(json.dumps(dict(stage='two-physical-return-walls',kind=kind,identity=p.identity,physical=p.physical,
                              material=W.material(*W.witnesses(p)))),flush=True)
