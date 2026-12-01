"""Real outer cut with unchanged material origins and both donors in their native pose."""
import argparse
from pathlib import Path
import json
import numpy as np
from scipy.linalg import cho_factor, cho_solve
from scipy.optimize import linprog
import importlib.util


def load(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + '.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


S = load('3f95_strong_waist_two_donor_selected_cut')
B = S.B


class Native(S.Selected):
    def guide(self, s, u):
        out = np.empty((6, len(s), len(u), 3))
        split = self.chart_split * self.length
        for flat, mask in ((True, s <= split), (False, s > split)):
            if not mask.any():
                continue
            if flat:
                j = 1 if self.upper else 4
                r = self.left_coord(np.clip(s[mask], 0., split))
                x = (1.12-r)/.12 if self.upper else (r-1)/.12
            else:
                j = self.rightchart
                v = self.right_coord(np.clip(s[mask], split, self.length))
                x = 1-v if self.upper else v
            if np.min(x) < -4e-14 or np.max(x) > 1+4e-14:
                raise ValueError('guide coordinate outside its original chart')
            x = np.clip(x, 0., 1.)
            truth = np.moveaxis(self.reference.old.jets(j, x, u, self.time*np.pi/3), -2, 0)
            target, gamma, _ = self.reference.geometry(j, x, np.array([.132]))
            e = target[:, 0, 0, 0]
            out[:, mask] = B.W.H.S.apply_radial(truth, self.native_sign/np.sqrt(e), -gamma[:,0,0,0]/e)
        return out


def hot(vals, grid, count):
    nr, nu = grid.nr, grid.nu
    found = []
    for i in np.argsort(vals)[::-1]:
        if not np.isfinite(vals[i]):
            break
        r, u = divmod(int(i), nu)
        if all(abs(r-k//nu) >= 2 or min((u-k%nu)%nu, (k%nu-u)%nu) >= 3 for k in found):
            found.append(int(i))
            if len(found) == count:
                break
    return np.array(found, dtype=int)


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
    return [(np.concatenate(x),np.concatenate(y)) for x,y in zip(lines,values)]


def pricing(grids,C,current,count):
    diag = np.maximum(current, [.00002,.005,.001])
    allrows = [contacts(g,C,count) for g in grids]
    rows=np.concatenate([t[0]/diag[j] for a in allrows for j,t in enumerate(a)])
    val=np.concatenate([t[1]/diag[j] for a in allrows for j,t in enumerate(a)])
    g=grids[0]
    _,ds,du,dss,dsu,duu=g.A;f=g.f[:,None]
    h=(ds.T@ds+(du/f).T@(du/f)+dss.T@dss+2*(dsu/f).T@(dsu/f)+(duu/f**2).T@(duu/f**2))/len(f)
    h.flat[::len(h)+1]+=1e-6
    pre=cho_factor(h)
    rays=cho_solve(pre,rows.transpose(1,0,2).reshape(len(h),-1)).reshape(len(h),len(rows),3).transpose(1,0,2)
    norms=np.sqrt(np.maximum(1e-25,np.einsum('ijk,ijk->i',rays,rows)))
    rays/=norms[:,None,None]
    basis=rays.reshape(len(rows),-1);dual=rows.reshape(len(rows),-1)@basis.T
    scales=np.maximum(1e-8,np.max(np.abs(dual),axis=0));basis=basis/scales[:,None];dual/=scales[None,:]
    n=len(rows)
    # Both signs of each actual contact gradient may be used. Bound the sum of normalized changes.
    A=np.vstack((np.c_[dual,-dual,-np.ones(n)],np.r_[np.ones(2*n),0]))
    p=linprog(np.r_[np.zeros(2*n),1.],A_ub=A,b_ub=np.r_[-val,2.],
              bounds=[(0,None)]*(2*n)+[(None,None)],method='highs')
    if not p.success:raise RuntimeError(p.message)
    return ((p.x[:n]-p.x[n:2*n])@basis).reshape(C.shape), float(p.fun)


def go(args):
    knots=np.fromfile(args.outer/'knots.bin',dtype='<f8')
    d=Native(args.outer,args.collar,args.side=='upper',args.fraction,
             dict(knot=args.knot,v=float(knots[args.knot]),pose_and_material_origin=[0.]*7))
    d.place()
    def grid(n,m,o):
        s=d.length*np.unique(np.r_[0.,1.,d.chart_split,(np.arange(n)+o)/n])
        return B.Grid(d,s,2*np.pi*(np.arange(m)+o)/m,args.spans,args.modes)
    fit=[grid(33,73,.313),grid(46,97,.745),grid(57,113,.481)]
    C=np.zeros((fit[0].A[0].shape[1],3))
    def score(c):
        obs=[g.values(c) for g in fit]
        return np.array([max(q['gram'] for q in obs),max(0,max(q['curvature'] for q in obs)-2.59),max(q['positive_K_cone_debt'] for q in obs)])
    obs=score(C)
    print(json.dumps(dict(stage='fixed-native-cut',side=args.side,t=args.fraction,knot=args.knot,v=d.cut,
                          metric=d.reference.metric_id,collar=d.physical.physical,outer=B.D2_ID,score=obs.tolist())),flush=True)
    for step in range(args.steps):
        floor=np.maximum(obs,[2e-5,.005,.001])
        ray,predicted=pricing(fit,C,obs,9+min(step,3)*2)
        dirs=[ray]+[fit[0].direction(C,w) for w in (.03,.13,.5)]
        best=None; bestval=1.
        for i,direction in enumerate(dirs):
            for alpha in (1.,.65,.38,.18,.08,.035,.012,.004):
                trial=C+alpha*direction;s=score(trial)
                value=float(np.max(s/floor))
                if np.all(s<=obs+1e-8) and value<bestval-2e-8:
                    best=(trial,s,alpha,i);bestval=value
        if best is None:break
        C,obs,alpha,i=best
        print(json.dumps(dict(stage='physical-three-contact-descent',iteration=step+1,alpha=alpha,
                              source=i,score=obs.tolist(),predicted=predicted)),flush=True)
    other=grid(73,179,.823).values(C)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(args.output,C=C,pose=d.placed,shift=0.,cut_knot=args.knot,side=args.side,
                          fraction=args.fraction,spans=args.spans,modes=args.modes,outer=B.D2_ID,
                          collar=B.sha(args.collar),source=B.sha(__file__))
    print(json.dumps(dict(stage='fixed-native-independent',side=args.side,t=args.fraction,field=B.sha(args.output),
                          independent=other,fit=obs.tolist())),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('collar',type=Path);p.add_argument('outer',type=Path);p.add_argument('output',type=Path)
    p.add_argument('--side',choices=['upper','lower'],required=True);p.add_argument('--fraction',type=float,required=True)
    p.add_argument('--knot',type=int,default=112);p.add_argument('--spans',type=int,default=14);p.add_argument('--modes',type=int,default=8)
    p.add_argument('--steps',type=int,default=8);go(p.parse_args())
