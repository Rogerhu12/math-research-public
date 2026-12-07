"""Fit and audit continuous, true wall/fillet/inner-disk geometries from the actual three PL cap interiors."""
import sys,json,time
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from flint import ctx
from fractions import Fraction as Q
import r940_evaluate_the_whole_smooth_shortened_cap_wall_subunit_fillet_and_inner_disk_with_a_continuous_family_of_positive_spatial_shears as m
import r940_change_three_complete_physical_caps_on_every_exact_three_way_material_cell_with_six_harmonic_loads_and_an_exact_initial_diameter_cone as tr
g=m.g;cap=m.cap
def reset(l,X,lam):
    n=len(l);b=g.Body(lam);Y=X.copy()
    for i in range(1,7):Y[(4+i)*n:(5+i)*n]=m.fillet(l,np.full(n,i/6),b)[0]
    Y[11*n:,1]=Y[10*n,1]
    return Y
def gather(b,n):
    l=np.unique(np.r_[np.linspace(0,g.PERIOD,n,endpoint=False),0,.45,.9,g.LH-.9,g.LH-.45,g.LH,cap.p.p.END-cap.p.p.E,g.LH-cap.p.p.END+cap.p.p.E,
           g.LH+np.array(b.end_r),g.PERIOD-np.array(b.end_r)])%g.PERIOD;l=np.unique(l);w=g.rim_width(l)[0]
    cells=[];ids=[]
    def add(W,i):cells.append(W);ids.append(np.full(len(W[0]),i))
    ll=np.tile(l,9);yy=(np.linspace(0,1,9)[:,None]*w).ravel()
    add(m.fromW(b.eval(ll,yy)),0)
    yp=np.r_[np.linspace(0,1,13),.025/.22];ll=np.tile(l,len(yp));yy=(w[None,:]+yp[:,None]*(m.H-w)[None,:]).ravel()
    add(m.wall(ll,yy,b),1)
    tp=np.unique(np.r_[np.linspace(0,1,17),.002,.004,.996,.998]);add(m.fillet(np.tile(l,len(tp)),np.repeat(tp,len(l)),b),2)
    lf=np.linspace(0,g.PERIOD,1024,endpoint=False);poly=m.fillet(lf,lf*0+1,b)[0][:,[0,2]]
    spacing=.11;coords=np.meshgrid(*[np.arange(x.min()+spacing/2,x.max(),spacing) for x in poly.T])
    grid=np.column_stack([a.ravel() for a in coords]);use=cap.p.prior.inside(grid,poly)&(cKDTree(poly).query(grid)[0]>.035)
    if np.any(use):add(m.top(grid[use]),3)
    return [np.concatenate([data[k] for data in cells]) for k in range(4)],np.concatenate(ids)
def metrics(W,groups):
    X,T,N,II=W;G=T@T.transpose(0,2,1);L=np.linalg.cholesky(G);I=np.linalg.solve(L,II);I=np.linalg.solve(L,I.transpose(0,2,1)).transpose(0,2,1)
    K=np.linalg.eigvalsh(I);eye=np.array([1.,-1.,1.]);cloud=np.vstack((X,X*eye));nrm=np.vstack((N,N*eye));labels=np.tile(groups,2);tree=cKDTree(cloud)
    a,b=cap.p.farthest(cloud);res=dict(diameter=float(np.linalg.norm(cloud[a]-cloud[b])),curvatures={},ball={},max_normal_orthogonality=float(np.max(abs(np.einsum('faj,fj->fa',T,N)))))
    for i,name in enumerate(('annulus','wall','fillet','top')):
        subset=np.flatnonzero(groups==i)
        if len(subset):
            z=K[subset];p,q=np.unravel_index(np.argmax(abs(z)),z.shape);idx=subset[p]
            res['curvatures'][name]=dict(range=[float(z.min()),float(z.max())],witness=X[idx].tolist(),index=int(idx))
    for sign in [-1,1]:
        best=0;win=None
        for base in range(0,len(X),64):
            u=np.arange(base,min(len(X),base+64));O=X[u]+sign*N[u];lst=tree.query_ball_point(O,1.)
            ff=np.repeat(u,[len(x) for x in lst])
            if not len(ff):continue
            vv=np.concatenate([np.array(a,int) for a in lst if len(a)]);dd=np.linalg.norm(cloud[vv]-X[ff],axis=1);use=dd>.075
            if use.any():
                f=ff[use];v=vv[use];d=np.linalg.norm(cloud[v]-X[f]-sign*N[f],axis=1);i=int(d.argmin())
                if 1.-d[i]>best:
                    best=float(1.-d[i]);win=dict(source=int(f[i]),source_patch=int(groups[f[i]]),target=int(v[i]),target_patch=int(labels[v[i]]),chord=float(dd[use][i]),P=X[f[i]].tolist(),Q=cloud[v[i]].tolist(),N=N[f[i]].tolist())
        res['ball'][str(sign)]=dict(penetration=best,witness=win)
    return res,K
def hinge(X,T,fixed):
    _,_,A,N,_=cap.p.geom(X,T);ed={}
    for i,t in enumerate(T):
        for u,v in zip(t,np.roll(t,-1)):ed.setdefault(tuple(sorted((u,v))),[]).append(i)
    e=np.array([[u,v,*f] for (u,v),f in ed.items() if len(f)==2]);u,v,i,j=e.T
    hh=np.linalg.norm(N[i]-N[j],axis=1)*3*np.linalg.norm(X[u]-X[v],axis=1)/(A[i]+A[j]);f=np.stack((T[i].max(axis=1),T[j].max(axis=1)),axis=1).max(axis=1)<fixed
    def pick(s):
        ix=np.flatnonzero(s)
        if not len(ix):return None
        a=ix[np.argmax(hh[ix])];return dict(peak=float(hh[a]),edge=[int(u[a]),int(v[a])],faces=[int(i[a]),int(j[a])],X=X[[u[a],v[a]]].tolist())
    return dict(entire=pick(hh>=0),all_vertices_in_fixed_two_rims=pick(f),some_free_vertex=pick(~f))
def check_deriv(b,c,orders):
    out=[]
    for fn,l,y in [(m.wall,.67,1.09),(m.wall,g.LH+.95,1.1),(m.fillet,g.LH+1.,.47)]:
        def ev(x,z):return m.apply(fn(np.array([x]),np.array([z]),b),c,orders)
        X,T,N,II=ev(l,y);T=T[0];N=N[0];II=II[0]
        vals=[]
        for h in (8e-5,2e-5):
            errs=[]
            for k in range(2):
                dx=h if k==0 else 0.;dz=h if k==1 else 0.
                xp,tp,*_=ev(l+dx,y+dz);xm,tm,*_=ev(l-dx,y-dz)
                errs.extend([float(np.linalg.norm((xp[0]-xm[0])/(2*h)-T[k])),float(np.max(abs(-((tp[0]-tm[0])/(2*h))@N-II[k])))])
            vals.append(errs)
        out.append(vals)
    return out
def main(src,out):
    start=time.perf_counter();ctx.prec=144
    z=[np.load(src/f'full-cap-with-accepted-material-{i}.npz') for i in range(3)];X=[d['world'] for d in z];T=[d['faces'] for d in z]
    l=z[0]['l'];H=z[0]['trace'];n=len(l);phases=[1.,.51,.02]
    old=[np.load(src/'original-physical-parent-disk-0.npz')['seed'],np.load(src/'three-physical-caps-1.npz')['world'],np.load(src/'original-physical-parent-disk-1.npz')['seed']]
    seed=[reset(l,y,lam) for y,lam in zip(old,phases)]
    op=[1,0,2];num=4;orders=op*num;co=[];history=[];seen=[]
    for j in range(3):
        y,c,h=m.fit(seed[j],X[j],num,op);co.append(c);history.append(h);seen.append(y)
    co=np.array(co)
    def directed_cost(c,j):
        pad=[(0,0)]*3;pad[j]=(1,1);d=float(np.max(abs(np.diff(np.pad(c,pad),axis=j))))
        return Q(float(np.nextafter(d,np.inf)))/Q(float(m.step[j]))
    max_speed=max(directed_cost(c,int(i)) for v in co for c,i in zip(v,orders))
    assert max_speed<Q(67,100)
    check=check_deriv(g.Body(.51),co[1],orders)
    edgemax=[hinge(x,t,2*n) for x,t in zip(X,T)]
    F=[tr.dn.solve_disk(y,t,H) for y,t in zip(seen,T)]
    en=tr.three.signed_table(seen,T,H,F)
    mfile=np.load(src/'new-full-three-way-material-overlay.npz');P=mfile['triple'];G=[v['gradient'] for v in z]
    common=tr.three_obs(seen,T,G,P)
    recs=[]
    for j,lam in enumerate([1.,.755,.51,.265,.02]):
        b=g.Body(lam);frame,groups=gather(b,84);cf=m.coeff_at(lam,co);W=m.apply(frame,cf,orders)
        rep,K=metrics(W,groups);base,_=metrics(frame,groups)
        recs.append(dict(lam=lam,original=base,transformed=rep,sample_points=len(frame[0])))
        np.savez_compressed(out/f'actual-continuous-cap-on-true-charts-{j}.npz',X=W[0],T=W[1],N=W[2],II=W[3],K=K,patch=groups,lam=lam)
    np.savez_compressed(out/'complete-continuous-world-cap-map.npz',fields=co,axis=np.array(orders),phases=np.array(phases),origin=m.origin,step=m.step,guard=m.guard,R=m.R)
    for j,(y,d) in enumerate(zip(seen,z)):
        np.savez_compressed(out/f'physical-interpolant-on-the-complete-material-disk-{j}.npz',world=y,faces=T[j],gradient=G[j],parameter_after_collar=d['parameter_after_collar'],scale=d['scale'],l=l,trace=H,physical_target=X[j],seed=seed[j])
    rec=dict(PL_peak_subsets=edgemax,maximum_directional_speed_cost=float(max_speed),min_global_speed_lower=1.-float(max_speed),inner_offset=float(m.ratio*cap.p.prior.profile(np.array([1.]))[0][0]),seeds=[float(np.sqrt(np.mean((s-x)**2))) for s,x in zip(seed,X)],fit=[h[-1] for h in history],finite_interpolant_common=common,finite_interpolant_energy=en,true_charts=recs,derivative_tests=check,seconds=time.perf_counter()-start)
    (out/'summary.json').write_text(json.dumps(rec,indent=2)+'\n');(out/'training.json').write_text(json.dumps(history)+'\n');print('CONTINUOUS_CAP_REAL_RETURN',json.dumps(rec),flush=True)
if __name__=='__main__':main(Path(sys.argv[2]),Path(sys.argv[3]))
