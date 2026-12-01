"""Price both oriented eigenvalues on the positive-curvature material subsets of the four return bands."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.linalg import cho_factor,cho_solve

spec=importlib.util.spec_from_file_location('returns',Path(__file__).with_name('3f95_strong_waist_rich_cauchy_return_continuation.py'))
F=importlib.util.module_from_spec(spec);spec.loader.exec_module(F)
C=F.C
dot=F.dot


class Sector(F.Sector):
    def __init__(self,field,bj,nr,nu,shift,h):
        super().__init__(field,bj,nr,nu,shift,h)
        self.targets=[]
        parent=field.parent;sig=np.sign(parent.bands[bj].g.dx)
        width=parent.width[bj];q0=parent.edge[bj];edges=parent.arc.edges
        s=np.unique(np.r_[0.,1.,(np.arange(nr)+shift)/nr,[q for q in sig*(edges-q0)/width if 0<q<1]])
        q=q0+sig*width*s;charts=np.searchsorted(edges,q,side='right').clip(1,6)-1
        u=2*np.pi*(np.arange(nu)+.137+shift*.37)/nu
        for j in np.unique(charts):
            target=q[charts==j]
            x=(target-edges[j])/(edges[j+1]-edges[j])
            for _ in range(10):
                sp,_=parent.native_derivatives(j,x)
                x=np.clip(x-(parent.arc.length(j,x)-target)/sp,0,1)
            K=parent.original.geometry(j,x,u)[2]
            if j in (1,4):K[parent.original._data(j,x)[0]<=parent.m.ri]=0
            for k in K:self.targets.append((1 if j in (0,2,3,5) else -1,k))
        if len(self.rows)!=len(self.targets):raise ValueError('different radial chart decomposition')

    def cone(self,c,weight,H=None,rhs=None):
        worst=0.;sums=0.;mass=0
        for rec,(sign,K) in zip(self.rows,self.targets,strict=True):
            active=K>1e-7
            if not active.any():continue
            y,_=self.evalrow(rec,c)
            _,v,u,A,B,D=y
            n=np.cross(v,u);n/=np.linalg.norm(n,axis=-1)[:,None]
            g=rec[1];L=np.linalg.cholesky(g)
            inv=np.linalg.inv(L)
            l,m,h=dot(n,A),dot(n,B),dot(n,D)
            II=np.stack([np.stack([l,m],-1),np.stack([m,h],-1)],-2)
            val,vec=np.linalg.eigh(sign*(inv@II@np.swapaxes(inv,-2,-1)))
            floor=K/2.69
            for index in (0,1):
                debt=np.maximum(0,floor-val[:,index])
                worst=max(worst,float(np.max(debt[active])))
                sums+=float(np.sum(debt[active]**2));mass+=active.sum()
                if H is None:continue
                # Add a small zero-RHS barrier for nearly active supporting lines.
                on=active&(val[:,index]<floor+.025)
                if not np.any(on):continue
                direction=np.einsum('nji,nj->ni',inv,vec[:,:,index])
                tx,tu=direction.T
                full=tx[:,None]**2*A+(2*tx*tu)[:,None]*B+tu[:,None]**2*D
                ev,fu,gu=dot(v,v),dot(v,u),dot(u,u)
                st=ev*gu-fu*fu
                hv,hu=dot(full,v),dot(full,u)
                dx,du=(gu*hv-fu*hu)/st,(ev*hu-fu*hv)/st
                rb=rec[2];use=np.flatnonzero(np.any(np.asarray(rb)!=0,axis=0))
                if not len(use):continue
                gather=((use[:,None,None]*c.shape[1]+np.arange(c.shape[1])[None,:,None])*3+np.arange(3)).ravel()
                transfer=np.zeros((len(n),len(use),c.shape[1]))
                for i,(a,b) in enumerate(C.RULES[1:]):
                    factor=(-dx,-du,tx*tx,2*tx*tu,tu*tu)[i]
                    transfer+=factor[:,None,None]*rb[a][use][None,:,None]*self.angular[b][:,None,:]
                rows=sign*(transfer[on,...,None]*(n[on]@self.rot.T)[:,None,None,:]).reshape(on.sum(),-1)
                weights=weight*(1+2*np.minimum(debt[on],2.5))
                rows*=weights[:,None]
                H[np.ix_(gather,gather)]+=rows.T@rows
                rhs[gather]+=rows.T@(weights*debt[on])
        return np.array([worst,np.sqrt(sums/max(1,mass))])

    def scores(self,c):
        return np.r_[self.score(c),self.cone(c,0.)]


def main():
    p=argparse.ArgumentParser()
    for n in ('position','reference','overlay','folder','warm','out'):p.add_argument(n,type=Path)
    p.add_argument('--inward',type=float,default=.03);p.add_argument('--outward',type=float,default=.025)
    p.add_argument('--widths',type=float,nargs=2,default=[.15,.36]);p.add_argument('--rad',type=int,default=90)
    p.add_argument('--angles',type=int,default=111);p.add_argument('--steps',type=int,default=8)
    p.add_argument('--weight',type=float,default=.018);p.add_argument('--merit',type=float,default=.007)
    p.add_argument('--smooth',type=float,default=.001);p.add_argument('--curvature-weight',type=float,default=.08)
    o=p.parse_args();o.out.mkdir(parents=True,exist_ok=True)
    parent=F.P.Family(o.position,o.reference,o.folder,36,o.inward,o.outward,*o.widths,o.overlay)
    with np.load(o.warm,allow_pickle=False) as z:
        if str(z['parent'])!=parent.physical:raise ValueError('different original field')
        cs=z['c'].copy();basis=F.Basis(int(z['spans']),int(z['modes']))
    field=F.Field(parent,basis,cs)
    for i,j in enumerate(field.ids):
        grids=[Sector(field,j,o.rad,o.angles,.223,0.),Sector(field,j,o.rad+7,o.angles+12,.797,.437),
               Sector(field,j,o.rad+15,o.angles+22,.561,np.pi/3)]
        c=cs[i]
        def quality(s):
            return max(s[:,0])+o.merit*(max(s[:,2])+max(s[:,3]))
        for step in range(o.steps):
            before=np.stack([g.scores(c) for g in grids]);peak=max(before[:,0])
            H=np.zeros((c.size,c.size));rhs=np.zeros(c.size)
            for grid in grids[:2]:
                grid.build(c,H,rhs,1.,peak,o.curvature_weight,o.smooth)
                grid.cone(c,o.weight,H,rhs)
            d=np.sqrt(np.maximum(H.diagonal(),1e-20))
            H/=d[:,None]*d[None,:];H.flat[::len(d)+1]+=1e-10
            delta=(cho_solve(cho_factor(H,check_finite=False),rhs/d,check_finite=False)/d).reshape(c.shape)
            accepted=False
            for alpha in (1,.7,.5,.32,.20,.12,.07,.04,.02,.01,.005):
                trial=c+alpha*delta
                after=np.stack([g.scores(trial) for g in grids])
                if quality(after)<quality(before)-1e-9 and max(after[:,1])<=max(2.700,max(before[:,1])+1e-8):
                    c[:]=trial;accepted=True
                    path=o.out/'field.npz'
                    np.savez(path,c=cs,spans=basis.spans,modes=basis.modes,parent=parent.physical,
                        predecessor=F.C.F.sha(o.warm),shape_contact_source=F.C.F.sha(Path(__file__)))
                    print(json.dumps(dict(ring=j,step=step,alpha=alpha,before=before.tolist(),after=after.tolist(),
                            coefficient=hashlib.sha256(cs.tobytes()).hexdigest(),archive=F.C.F.sha(path))),flush=True);break
            if not accepted:break
    print(json.dumps(dict(terminal=True,coefficient=hashlib.sha256(cs.tobytes()).hexdigest(),
        rows=C.observe(field,o.rad+29,o.angles+44,9))),flush=True)


if __name__=='__main__':main()
