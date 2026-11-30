"""Integrate simultaneous first- and second-form spectral band projections on both D2 returns."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.linalg import cho_factor, cho_solve
from scipy.optimize import linprog


def load():
    path = Path(__file__).with_name('3f95_strong_waist_twofold_lowered_rims.py')
    spec = importlib.util.spec_from_file_location('lowered', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


H = load()
W, B, G = H.W, H.B, H.G
orders = W.ORD[1:]


def spectral(vectors, values):
    return (vectors * values[..., None, :]) @ vectors.swapaxes(-2, -1)


def targets(jets, e, g, epsilon, kcap):
    """Choose physical increments to the five derivatives, in the world cylindrical frame."""
    V, U, A, D, C = jets
    n = np.cross(V, U)
    n = n / np.linalg.norm(n, axis=-1)[..., None]
    white = np.stack([V/np.sqrt(e)[...,None], U/np.sqrt(g)[...,None]], axis=-1)
    spectrum, axes = np.linalg.eigh(white.swapaxes(-2,-1) @ white)
    if np.min(spectrum) <= 0:
        raise ArithmeticError('singular surface derivative')
    sigma = np.sqrt(spectrum)
    dst = np.sqrt(np.clip(spectrum, 1-epsilon, 1+epsilon))
    inv = spectral(axes, 1/sigma)
    new = spectral(axes, dst)
    corrected = white @ (spectral(axes, dst/sigma)-np.eye(2))
    l, m, h = B.dot(n,A)/e, B.dot(n,D)/np.sqrt(e*g), B.dot(n,C)/g
    ii = np.stack([np.stack([l,m],axis=-1),np.stack([m,h],axis=-1)],axis=-2)
    k, frame = np.linalg.eigh(inv @ ii @ inv)
    second = new @ spectral(frame, np.clip(k,-kcap,kcap)) @ new - ii
    return np.stack([corrected[...,0]*np.sqrt(e)[...,None],corrected[...,1]*np.sqrt(g)[...,None],
                     n*(e*second[...,0,0])[...,None],n*(np.sqrt(e*g)*second[...,0,1])[...,None],
                     n*(g*second[...,1,1])[...,None]])


def integral(grid, desired, eta):
    """Full-circle least squares in all clamped XYZ controls; radial normal equations per spin."""
    e, g = grid.e[:,0], grid.g[:,0]
    q, u = grid.v, grid.u
    if len(u)<=4*grid.B.m+2 or np.max(abs(np.diff(u)-2*np.pi/len(u)))>2e-12:
        raise ValueError('uniform and adequately resolved full circle required')
    if np.any(np.diff(q)<=0):
        raise ValueError('ordered meridian nodes required')
    measure=np.gradient(q)*np.sqrt(e*g)
    weights=np.stack([measure/e,measure/g,eta*measure/e**2,2*eta*measure/(e*g),eta*measure/g**2])
    radial=grid.r[0]
    n,m=radial[0].shape[1], grid.B.m
    result=np.empty((3,n,1+2*m))
    ks=2*np.arange(m+1)
    data=np.fft.rfft(desired,axis=2)[:,:,ks,:]/len(u)
    data*=np.exp(-1j*u[0]*ks)[None,None,:,None]
    for j,k in enumerate(ks):
        a,b,z0=(data[:,:,j,h] for h in range(3))
        ch=[]
        for freq, y in [(k+1,a+1j*b),(k-1,a-1j*b),(k,z0)]:
            matrix=np.zeros((n,n))
            rhs=np.zeros(n,dtype=complex)
            for i,(dr,du) in enumerate(orders):
                basis=radial[dr]
                pref=(1j*freq)**du
                matrix+=abs(pref)**2*(basis.T@(weights[i,:,None]*basis))
                rhs+=np.conjugate(pref)*(basis.T@(weights[i]*y[i]))
            ch.append(cho_solve(cho_factor(matrix,lower=True,check_finite=False),rhs,check_finite=False))
        merged=np.stack([.5*(ch[0]+ch[1]),(ch[0]-ch[1])/(2j),ch[2]])
        result[:,:,j]=merged.real*(1 if j==0 else 2)
        if j:
            result[:,:,m+j]=-2*merged.imag
    return result.ravel()


def fixture():
    b=W.Basis(11,5)
    grid=B.Grid.__new__(B.Grid); grid.B=b
    grid.v=np.linspace(0,1,57)**1.05
    grid.u=2*np.pi*(np.arange(61)+.37)/61
    grid.r,grid.a=b.axes(grid.v,grid.u)
    grid.e=(.8+grid.v**2)[:,None];grid.g=(1.5-.3*grid.v)[:,None]
    rng=np.random.default_rng(537)
    c=rng.normal(scale=.013,size=b.ends[-1])
    rec=integral(grid,grid.apply(c,orders),.006)
    error=np.max(abs(rec-c))
    # Local check at a nonorthogonal jet including both signed curvature constraints.
    V=np.array([[[1.5,.3,.2]]]);U=np.array([[[.4,.5,-.2]]])
    A=np.array([[[.3,1.,12.]]]);D=np.array([[[-.4,.3,1.4]]]);C=np.array([[[1.,-.4,-7.]]])
    p=np.stack([V,U,A,D,C]);e=np.array([[1.2]]);g=np.array([[.85]])
    moved=p+targets(p,e,g,.04,2)
    v,u,a,d,cc=[x[0,0] for x in moved]
    j=np.column_stack([v/np.sqrt(e.item()),u/np.sqrt(g.item())])
    n=np.cross(v,u);n/=np.linalg.norm(n)
    jj=np.column_stack([v,u]);gram=jj.T@jj
    ii=np.array([[n@a,n@d],[n@d,n@cc]])
    from scipy.linalg import eigvalsh
    k=eigvalsh(ii,gram)
    if error>2e-11 or np.max(abs(np.linalg.eigvalsh(j.T@j)-1))>.040000000001 or np.max(abs(k))>2.00000000001:
        raise ArithmeticError((error,k))
    print(json.dumps(dict(stage='two-form-band-roundtrip',coefficient_error=float(error),
                         projected_gram=np.linalg.eigvalsh(j.T@j).tolist(),projected_curvature=k.tolist())))


def run(p,outer,o,out,extra_projections=None):
    b=W.Basis(o.spans,o.modes)
    c=np.zeros(b.ends[-1])
    grids=[W.Grid(p,b,outer,o.rad+i,o.angles+j,d) for i,j,d in ((0,0,.19),(5,14,.53),(10,24,.86))]
    green=G.Sobolev(b,.0004)
    for it in range(o.steps):
        reports=[g.report(c) for g in grids]
        pk=np.array([max(r[k][0] for r in reports) for k in ('gram','curvature')])
        gridsel=grids[it%len(grids)]
        jets=gridsel.base[1:]+gridsel.apply(c,orders)
        ds=[]
        for f in (.55,.88):
            rhs=targets(jets,gridsel.e,gridsel.g,min(.85,f*pk[0]),min(pk[1]*f,2.7))
            for eta in (.0004,.004,.04):
                ds.append(integral(gridsel,rhs,eta))
        if extra_projections is not None:
            ds.extend(extra_projections(p,outer,gridsel,jets,pk))
        nr=len(ds)
        sites=sum((G.select(g,G.rows(g,c),o.contacts,pk) for g in grids),[])
        A=np.stack([z[2] for z in sites]);aa=np.array([z[1] for z in sites])
        inv=green.inverse(A)
        df=-inv/np.sqrt(np.maximum(np.sum(A*inv,axis=1),1e-18))[:,None]
        df/=np.maximum(np.max(abs(A@df.T),axis=0),1e-10)[:,None]
        proposals=list(ds)
        directions=np.vstack([ds,-np.stack(ds),df]);matrix=A@directions.T
        norm=np.r_[np.full(2*nr,.18),np.ones(len(df))]
        for trust in (.24,.75,1.8):
            aug=np.vstack([np.column_stack([matrix,-np.ones(len(A))]),np.r_[norm,0.]])
            lp=linprog(np.r_[np.zeros(len(directions)),1.],A_ub=aug,b_ub=np.r_[-aa,trust],
                    bounds=[(0,None)]*len(directions)+[(None,None)],method='highs')
            if lp.success:proposals.append(lp.x[:-1]@directions)
        best=None
        for i,d in enumerate(proposals):
            for h in (1.,.6,.32,.16,.07,.025,.008):
                x=c+h*d; rr=[g.report(x) for g in grids]
                peak=np.array([max(y[k][0] for y in rr) for k in ('gram','curvature')])
                score=max(peak/pk)
                if score<1-2e-7 and (best is None or score<best[0]):best=(float(score),x,rr,i,h)
        if best is None:
            print(json.dumps(dict(stage='full-two-form-projection-stop',outer=outer,index=it,peaks=pk.tolist())),flush=True)
            break
        ratio,c,rr,i,h=best
        np.savez_compressed(out,c=c,outer=outer,reference=p.physical_id,spans=b.n,modes=b.m,metric='R395-original-angular-mean')
        print(json.dumps(dict(stage='full-two-form-projection-accepted',outer=outer,index=it+1,
                              old_peak=pk.tolist(),ratio=ratio,pick=i,alpha=h,rows=rr,
                              field=hashlib.sha256(c.tobytes()).hexdigest())),flush=True)


def main():
    a=argparse.ArgumentParser()
    a.add_argument('--fixture',action='store_true')
    a.add_argument('paths',type=Path,nargs='*')
    a.add_argument('--spans',type=int,default=52);a.add_argument('--modes',type=int,default=13)
    a.add_argument('--rad',type=int,default=47);a.add_argument('--angles',type=int,default=103)
    a.add_argument('--steps',type=int,default=12);a.add_argument('--contacts',type=int,default=32)
    o=a.parse_args()
    if o.fixture:
        fixture();return
    if len(o.paths)<6:a.error('shoulder, initial, yaw, contact, lowered, optional parents, output')
    shoulder,old,yaw,contacts,lowered,*rest=o.paths
    p=H.Field(shoulder,old,yaw,contacts,-.20)
    for src in [lowered]+rest[:-1]:p.append(*H.pair(src))
    out=rest[-1];out.mkdir(parents=True,exist_ok=True)
    for side,name in ((True,'outer.npz'),(False,'inner.npz')):run(p,side,o,out/name)
    p.append(*H.pair(out))
    print(json.dumps(dict(stage='independent-complete-two-form-position',seams=B.seams(p),**H.M.observe(p,67,143,8))),flush=True)


if __name__=='__main__':main()
