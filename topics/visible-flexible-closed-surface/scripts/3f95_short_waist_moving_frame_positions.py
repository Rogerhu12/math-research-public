"""Solve the linearized physical metric in the actual moving tangent and normal frames.

The accepted position is the full Cartesian spline after projection and nonlinear
evaluation. All three columns of the moving frame, their spatial derivatives, and
both spatial metric weights belong to the current complete physical position.
"""
import argparse
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.linalg import cholesky_banded, cho_solve_banded, solve


def module(name):
    f = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + '.py'))
    m = importlib.util.module_from_spec(f)
    f.loader.exec_module(m)
    return m


L = module('3f95_short_waist_low_band_positions')
N = L.N


def dot(a, b):
    return np.einsum('...j,...j->...', a, b)


def unit(y, derivatives):
    length = np.linalg.norm(y, axis=-1)[:, None]
    q = y / length
    return q, [(d - dot(d, q)[:, None]*q)/length for d in derivatives]


def frame(g, c):
    v, u, a, b, d = [x+y@c for x, y in zip(g.init[1:], g.B[1:], strict=True)]
    t, dt = unit(v, (a,b))
    crossing = np.cross(v,u)
    n, dn = unit(crossing,(np.cross(a,u)+np.cross(v,b),np.cross(b,u)+np.cross(v,d)))
    z = np.cross(n,t)
    dz = [np.cross(x,t)+np.cross(n,y) for x,y in zip(dn,dt,strict=True)]
    return [np.stack(x,axis=1) for x in [(t,z,n),(dt[0],dz[0],dn[0]),(dt[1],dz[1],dn[1])]]


class Local:
    def __init__(self, g, c, modes):
        self.g = g
        self.frame = frame(g,c)
        desc = [(j,k) for j in range(3) for k in range(j==1,modes+1)]
        self.axes = np.array([j for j,k in desc])
        k = 3*np.array([k for j,k in desc])[None,:]
        ang = g.u[:,None]*k
        odd = self.axes == 1
        self.a = np.where(odd,np.sin(ang),np.cos(ang))
        self.au = np.where(odd,np.cos(ang),-np.sin(ang))*k
        self.rr,self.rs = [np.vstack([r.toarray() for r,a in y.factors]) for y in g.B[:2]]
        self.nu,self.n = self.a.shape
        self.shape = (g.S.nr,self.n)
        self.N = self.n*g.S.nr

    def cols(self,i,idx):
        sl = slice(i*self.nu,(i+1)*self.nu)
        fr,fs,fu = [m[sl][:,self.axes] for m in self.frame]
        z = fr*self.a[:,:,None]
        zs = fs*self.a[:,:,None]
        zu = fu*self.a[:,:,None] + fr*self.au[:,:,None]
        return sl,z,zs,zu

    def equations(self,obs,hot):
        g = self.g
        _,res,v,u,pk = obs
        H = np.zeros((6*self.n,self.N))
        b = np.zeros(self.N)
        for i,(r,rs) in enumerate(zip(self.rr,self.rs,strict=True)):
            ix = np.flatnonzero((r!=0)|(rs!=0))
            if not len(ix):
                continue
            sl,z,zs,zu = self.cols(i,ix)
            def col(z,p):
                return np.einsum('uc,ukc->uk',p,z)[:,None,:]
            def vpart(p):
                return (col(z,p)*rs[ix,None]+col(zs,p)*r[ix,None])*g.l[sl,None,None]
            def upart(p):
                return col(zu,p)*r[ix,None]*g.m[sl,None,None]
            J = np.stack([vpart(v[sl]),(vpart(u[sl])+upart(v[sl]))/np.sqrt(2),upart(u[sl])],axis=1)
            sw = np.sqrt(1+hot*(pk[sl]/pk.max())**4)
            J = (J*sw[:,None,None,None]).reshape(3*self.nu,-1)
            rhs = (res[sl]*sw[:,None]).ravel()
            ids = (ix[:,None]*self.n+np.arange(self.n)).ravel()
            a,b0 = np.tril_indices(len(ids))
            gram = J.T@J
            H[ids[a]-ids[b0],ids[b0]] += gram[a,b0]
            b[ids] += J.T@rhs
        return H,b

    def displacement(self,x):
        cs = self.rr@x
        ds = self.rs@x
        vals = [np.zeros((len(cs),self.nu,3)) for _ in range(3)]
        for i in range(len(cs)):
            _,z,zs,zu = self.cols(i,None)
            vals[0][i] = np.einsum('ukc,k->uc',z,cs[i])
            vals[1][i] = np.einsum('ukc,k->uc',z,ds[i])+np.einsum('ukc,k->uc',zs,cs[i])
            vals[2][i] = np.einsum('ukc,k->uc',zu,cs[i])
        return vals


def project(g,local,vals,deriv):
    rr,rs = local.rr,local.rs
    s = g.S
    nu = len(g.u)
    angular = N.A.J.fs(g.u,s.ks,0)
    Y,Ys,Yu = [np.einsum('tuc,uk->tkc',z,angular,optimize=True)*2/nu for z in vals]
    for a in (Y,Ys,Yu):
        a[:,0,:] *= .5
    k = np.asarray(s.ks)
    au = np.zeros_like(Yu)
    au[:,1:len(k)+1] = -k[None,:,None]*Yu[:,len(k)+1:]
    au[:,len(k)+1:] = k[None,:,None]*Yu[:,1:len(k)+1]
    # Normalized Cartesian derivative matching, with a positive mass term at k=0.
    w = g.l.reshape(-1,nu)[:,0]**2 * deriv
    m = g.m.reshape(-1,nu)[:,0]**2 * deriv
    H = rr.T@rr + rs.T@(w[:,None]*rs)
    G = rr.T@(m[:,None]*rr)
    grad = np.einsum('ti,tkc->ikc',rr,Y+m[:,None,None]*au,optimize=True)
    grad += np.einsum('ti,tkc->ikc',rs,w[:,None,None]*Ys,optimize=True)
    x = np.zeros_like(grad)
    for jj in range(len(k)+1):
        ix = [0] if jj==0 else [jj,jj+len(k)]
        x[:,ix] = solve(H+jj**2*G,grad[:,ix].reshape(len(H),-1),assume_a='pos').reshape(len(H),len(ix),3)
    return N.D.Active(s).sym(x.reshape(-1,3))


def prices(g, obs, keep):
    _,res,v,u,peak=obs
    e,f,d=res.T
    plus=e+d+np.hypot(e-d,np.sqrt(2)*f)
    minus=-e-d+np.hypot(e-d,np.sqrt(2)*f)
    sign=np.where(plus>=minus,1.,-1.)
    angle=.5*np.arctan2(sign*np.sqrt(2)*f,sign*(e-d))
    labels=np.array(g.labels)
    radial=np.minimum((labels[:,1]*30).astype(int),29)
    phi=np.arccos(np.clip(np.cos(3*labels[:,2]),-1,1))/np.pi
    b=800*labels[:,0].astype(int)+24*radial+np.minimum(23,(24*phi).astype(int))
    ix=np.argsort(-peak)
    _,ind=np.unique(b[ix],return_index=True)
    ids=ix[np.sort(ind)[:keep]]
    return [(int(i),float(sign[i]),np.cos(angle[i]),np.sin(angle[i])) for i in ids]


def priced_step(c,gs,ob,dirs):
    from scipy.optimize import linprog
    gs0=gs[0]
    # Select actual signs and orientations on the parent and on every nonlinear trial.
    cuts=[];old=np.array([v[0]['peak'] for v in ob])
    mat=np.stack(dirs).reshape(len(dirs),gs0.S.nr,gs0.S.nu,3)
    for ex in range(10):
        if ex==0:
            selected=[prices(g,z,26) for g,z in zip(gs,ob)]
        else:
            selected=[prices(g,gg,12) for g,gg in zip(gs,proposal)]
        for ig,rows in enumerate(selected):
            g=gs[ig];_,_,V,U,_=ob[ig]
            for i,sg,p,q in rows:
                off=i
                for (r,a),(s,ar),(_,au) in zip(g.B[0].factors,g.B[1].factors,g.B[2].factors):
                    num=r.shape[0]*len(g.u)
                    if off<num:break
                    off-=num
                jj,kk=divmod(off,len(g.u))
                rr=r.getrow(jj).toarray().ravel();rs=s.getrow(jj).toarray().ravel()
                band=(p*g.l[i]*rs[:,None]*a[kk]+q*g.m[i]*rr[:,None]*au[kk])
                vec=p*V[i]+q*U[i]
                gr=2*sg*np.einsum('nkjc,kj,c->n',mat,band,vec,optimize=True)
                val=sg*(vec@vec-1)
                cuts.append(np.r_[gr,val]/old[ig])
        J=np.asarray(cuts)
        if ex==0:
            scale=1/np.maximum(np.max(abs(J[:,:-1]),axis=0),.025)
        m=J.shape[1]-1
        out=linprog(np.r_[np.zeros(m),1.],A_ub=np.c_[J[:,:-1]*scale,-np.ones(len(J))],b_ub=-J[:,-1],
                    bounds=[(-.9,.9)]*m+[(0.,None)],method='highs')
        if not out.success:
            break
        dx=np.einsum('n,nij->ij',scale*out.x[:-1],np.asarray(dirs))
        paths=[L.curve(g,o,dx) for g,o in zip(gs,ob)]
        order=sorted([(max(L.peak(h,a)/x for h,x in zip(paths,old)),a) for a in (1.,.7,.45,.27,.14,.08,.04,.015)])
        for frac,amount in order:
            if frac>=1-1e-9:continue
            y=c+amount*dx
            obs2=[g.evaluate(y,True) for g in gs]
            if max(z[0]['peak']/e for z,e in zip(obs2,old))>=1 or max(z[0]['K'] for z in obs2)>=2.697:continue
            im=gs[1].compare(y)
            if im['held_sample']>.19 and im['D_sample']<3.698:
                return max(z[0]['peak'] for z in obs2),y,dict(rows=[z[0] for z in obs2],phase_images=im,active_directions=m,
                         exchange=ex+1,scale=amount,linear_ratio=out.fun,actual_ratio=frac)
        proposal=[g.evaluate(c+dx,True) for g in gs]
    return None


def green_columns(mesh,obs,H,d,mu,keep):
    h=H.copy();h[0]+=mu
    fac=(cholesky_banded(h,lower=True),True)
    g=mesh.g
    _,_,V,U,_=obs
    dirs=[]
    for i,sg,p,q in prices(g,obs,keep):
        t,k=divmod(i,mesh.nu)
        r,rs=mesh.rr[t],mesh.rs[t]
        ix=np.flatnonzero((r!=0)|(rs!=0))
        if not len(ix):continue
        _,z,zs,zu=mesh.cols(t,ix)
        v=p*V[i]+q*U[i]
        dv=p*g.l[i]*(rs[ix,None]*(z[k]@v)[None,:]+r[ix,None]*(zs[k]@v)[None,:])
        du=q*g.m[i]*r[ix,None]*(zu[k]@v)[None,:]
        j=np.zeros(mesh.shape);j[ix]=2*sg*(dv+du)
        y=cho_solve_banded(fac,j.ravel()/d)/d
        norm=j.ravel()@y
        if norm>0:
            y*=-obs[0]['peak']/norm
            dirs.append(project(g,mesh,mesh.displacement(y.reshape(mesh.shape)),.006))
    return dirs


def main():
    p = argparse.ArgumentParser()
    for label in ('warm','reference','out'):
        p.add_argument(label,type=Path)
    p.add_argument('--modes',type=int,default=10)
    p.add_argument('--rad',type=int,default=78)
    p.add_argument('--angles',type=int,default=156)
    p.add_argument('--steps',type=int,default=8)
    o = p.parse_args()
    f = np.load(o.warm)
    s = N.Eq.space(N.A,N.A.O.Outer(),int(f['spans']),f['ks'],int(f['equator_multiplicity']))
    c,ref = [N.Eq.load(path,s) for path in (o.warm,o.reference)]
    if min(o.angles, o.angles+12)<=2*max(s.ks):
        raise ValueError('actual field and target require their full angular bandwidth')
    o.out.mkdir(parents=True,exist_ok=True)
    gs = [L.J2.replace(N.A.Grid(s,o.rad+d,o.angles+a,q)) for d,a,q in [(0,0,.23),(8,12,.79),(14,24,.018),(5,18,0.)]]
    for g in gs:
        N.D.install(g,ref)
    def observe(c):
        return [g.evaluate(c,True) for g in gs]
    parent=L.sha(c)
    initial=[z[0] for z in observe(c)]
    hist=[]
    for it in range(o.steps):
        ob=observe(c)
        old=[z[0]['peak'] for z in ob]
        g=gs[it%3]
        mesh=Local(g,c,o.modes)
        best=None;directions=[]
        for hot in (12.,96.,0.):
            H,b=mesh.equations(ob[it%3],hot)
            d=np.sqrt(np.maximum(H[0],1e-16))
            H[0]/=d*d
            for j in range(1,len(H)):
                H[j,:-j]/=d[j:]*d[:-j]
            if hot==12.:
                directions.extend(green_columns(mesh,ob[it%3],H,d,2e-5,24))
            for mu in (1e-6,2e-4,.006,1e-8):
                h=H.copy()
                h[0]+=mu
                x=cho_solve_banded((cholesky_banded(h,lower=True),True),-b/d)/d
                vals=mesh.displacement(x.reshape(mesh.shape))
                for deriv in (.015,1.e-6):
                    dx=project(g,mesh,vals,deriv)
                    directions.append(dx)
                    paths=[L.curve(gg,z,dx) for gg,z in zip(gs,ob)]
                    for a in (1.,.70,.42,.25,.14,.065,.025,.01):
                        pk=[L.peak(z,a) for z in paths]
                        if not all(p<v for p,v in zip(pk,old)) or (best is not None and max(pk)>=best[0]):
                            continue
                        y=c+a*dx
                        rows=[gg.evaluate(y) for gg in gs]
                        if max(abs(r['peak']-v) for r,v in zip(rows,pk))>4e-12:
                            raise ArithmeticError('true nonlinear position and line disagree')
                        if max(r['K'] for r in rows)>=2.697:
                            continue
                        images=gs[1].compare(y)
                        if images['D_sample']<3.698 and images['held_sample']>.19:
                            best=(max(pk),y,dict(rows=rows,phase_images=images,scale=a,damping=mu,hot=hot,derivative_weight=deriv))
            if best is not None or hot==96.:
                break
        priced=priced_step(c,gs,ob,directions)
        if priced is not None and (best is None or priced[0]<best[0]):best=priced
        if best is None:
            print('no accepted physical moving-frame step',it,old,flush=True)
            break
        _,c,row=best
        hist.append(row)
        print('actual moving-frame Cartesian step',it+1,best[0],row,flush=True)
        np.savez(o.out/'field.npz',c=c,spans=s.spans,ks=s.ks,eps=s.m.eps,roots=s.m.bs,equator_multiplicity=s.equator_mult)
    np.savez(o.out/'field.npz',c=c,spans=s.spans,ks=s.ks,eps=s.m.eps,roots=s.m.bs,equator_multiplicity=s.equator_mult)
    out=dict(parent=parent,reference=L.sha(np.load(o.reference)['c']),field=L.sha(c),accepted=len(hist),history=hist,initial=initial,final=[z[0] for z in observe(c)])
    (o.out/'actual.json').write_text(json.dumps(out,default=float))


if __name__=='__main__':
    main()
