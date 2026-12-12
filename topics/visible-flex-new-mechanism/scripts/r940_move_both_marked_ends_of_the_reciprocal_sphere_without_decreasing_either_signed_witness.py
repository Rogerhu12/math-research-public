"""Restore the accepted odd support and move both marked endpoints of its area sphere."""
import numpy as np
from scipy.linalg import null_space
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from scipy.spatial.transform import Rotation
from r940_price_the_fixed_spherical_movie_with_an_odd_support_preserving_both_endpoint_motion_witnesses import Lens, Sites, clock, joint, physical, area_rotation, witness_rows

def solve(cfg,out,parent,sup,initial,final,weights,P,axes,section,material,center,whitener):
    old_basis=parent['nullspace'];old_coefficients=parent['support_coordinates'];m=sup.dim
    def inherited(t,c):
        return old_basis@area_rotation(old_basis.T@c,clock(t)[1:]@old_coefficients)
    c0=center(section(P[0]));c1=center(section(P[1]))
    oldx=physical.positions(initial,inherited(0.,c0)/sup.sq)
    oldy=physical.positions(final,inherited(1.,c1)/sup.sq)
    def kernel(a,b,st):
        rows=witness_rows(a,b,st[2]/sup.sq[None,:,None],weights)
        scales=np.maximum(np.linalg.norm(rows,axis=1),1e-14)
        U=null_space(rows/scales[:,None],rcond=cfg['rank_tolerance'])
        assert np.max(abs(rows@U))<1e-9
        return U
    A=kernel(oldy,oldx,initial);B=kernel(oldx,oldy,final)
    nv=A.shape[1]+B.shape[1]+m
    print('INDEPENDENT INITIAL AND TERMINAL KERNEL DIMENSIONS',A.shape[1],B.shape[1],'interior',m,flush=True)
    def value_and_jac(t,c,coef,derivatives=False):
        o=inherited(t,c);a=c-o
        k=4*t*(1-t);L=(1-t)*(A@A.T)+t*(B@B.T)+k*np.eye(m)
        W=np.c_[(1-t)*A,t*B,k*np.eye(m)]
        e=L@a;W=W/(1+np.dot(e,e));d=W@coef
        ee=e@e;dd=d@d;de=d@e;ea=e@a;da=d@a
        ac=d*ea-e*da
        # A_skew times A_skew*a as a rank-two operation.
        ac2=d*(e@ac)-e*(d@ac)
        den=1+dd*ee-de*de
        z=-2*(ac+ac2)/den
        assert abs(a@z*2-z@z)<1e-10*(1+a@a)
        if not derivatives:return o+z
        dac=W*ea-np.outer(e,a@W)
        dac2=W*(e@ac)+np.outer(d,e@dac)-np.outer(e,ac@W+d@dac)
        dden=2*(ee*d-de*e)@W
        dz=(-2*(dac+dac2)-np.outer(z,dden))/den
        return o+z,dz
    alpha=np.zeros(nv);w0,w1=physical.marked(oldx,oldy,weights)
    d0=1e-4*np.cos(np.arange(nv));vp,dvp=value_and_jac(.413,c1,d0,True)
    v=np.sin(np.arange(nv)+.34);delta=2e-6
    fd=(value_and_jac(.413,c1,d0+delta*v)-value_and_jac(.413,c1,d0-delta*v))/(2*delta)
    assert np.max(abs(fd-dvp@v))<1e-7
    print('BILATERAL CAYLEY DIFFERENTIAL',np.max(abs(fd-dvp@v)),flush=True)
    whiten_basis=np.diag(1/sup.sq)
    times=np.linspace(0,1,cfg['times'])
    rays=np.vstack([joint.sphere(lev)[0]@Rotation.from_rotvec(rot).as_matrix() for lev,rot in cfg['angular_banks']])
    W=whitener(rays);grays=joint.sphere(cfg['geometry_level'])[0]@Rotation.from_rotvec([.031,-.026,.145]).as_matrix()
    gs=Sites(axes,grays);models=[];geos=[];centers=[]
    for t in times:
        sc=section(clock(t)@P)
        models.append(Lens(material(t,rays).field(sc,sup),whiten_basis,W))
        geos.append(Lens(gs.field(sc,sup),whiten_basis))
        centers.append(center(sc))
    def evaluate(a,load):
        peak=0.;margin=np.inf;addr=None;worst=None;A=[];rhs=[]
        for j,(t,c,model,geo) in enumerate(zip(times,centers,models,geos)):
            if load:
                z,dz=value_and_jac(t,c,a,True)
                g,dg=model.state(z,cfg['required_radius'],True)
                f,df=geo.state(z,cfg['required_radius'],True,True)
            else:
                z=value_and_jac(t,c,a)
                g=model.state(z,cfg['required_radius']);f=geo.state(z,cfg['required_radius'],geometry=True)
            ind=np.unravel_index(np.argmax(abs(g)),g.shape)
            if abs(g[ind])>peak:peak=abs(g[ind]);addr=(j,)+ind
            ind=np.unravel_index(np.argmin(f),f.shape)
            if f[ind]<margin:margin=f[ind];worst=(j,)+ind
            if not load:continue
            for side in (0,1):
                for sign in (-1,1):
                    v=sign*g[:,side]
                    sel=np.argsort(v)[-cfg['active']:]
                    A.append(np.c_[sign*dg[sel,side]@dz,-np.ones(len(sel))]);rhs.extend(-v[sel])
            for side in range(3):
                sel=np.argsort(f[:,side])[:cfg['active']]
                A.append(np.c_[-df[sel,side]@dz,np.zeros(len(sel))]);rhs.extend(f[sel,side]-cfg['geometry_slack'])
        return (peak,margin,addr,worst),A,rhs
    history=[];trials=[]
    for it in range(cfg['steps']+1):
        st,J,y=evaluate(alpha,it<cfg['steps']);history.append(st[:2])
        print('BILATERAL PROTECTED FULL BANK',it,st,flush=True)
        if it==cfg['steps']:break
        ans=linprog(np.r_[alpha*0,1.],A_ub=csr_matrix(np.vstack(J)),b_ub=y,bounds=[(-cfg['step'],cfg['step'])]*nv+[(0,None)],method='highs')
        if not ans.success:print('LINEAR MODEL',ans.message,flush=True);break
        for scale in .5**np.arange(10):
            trial=alpha+scale*ans.x[:-1]
            try:cand,_,_=evaluate(trial,False)
            except ArithmeticError:continue
            trials.append([it,scale,*cand[:2]])
            if cand[0]<st[0]-cfg['min_decrease'] and cand[1]>cfg['geometry_slack']/2:
                alpha=trial;break
        else:break
    v0=value_and_jac(0.,c0,alpha);v1=value_and_jac(1.,c1,alpha)
    newx=physical.positions(initial,v0/sup.sq);newy=physical.positions(final,v1/sup.sq)
    before=physical.marked(oldx,oldy,weights);after=physical.marked(newx,newy,weights)
    assert np.min(after-before)>-5e-10
    print('TWO GENUINE ENDPOINTS',before,after,np.max(abs(newx-oldx)),np.max(abs(newy-oldy)),flush=True)
    np.savez_compressed(out/'both-ends-protected-physical-gauss-support-sphere.npz',prior_nullspace=old_basis,prior_support=old_coefficients,initial_kernel=A,terminal_kernel=B,coefficients=alpha,history=history,trials=trials,marks_before=before,marks_after=after)
    del models,geos
    vr=cfg['fresh_rotation'];newr=joint.sphere(cfg['fresh_level'])[0]@Rotation.from_rotvec(vr).as_matrix()
    WT=whitener(newr);gs=Sites(axes,joint.sphere(cfg['geometry_level'])[0]@Rotation.from_rotvec(vr[::-1]).as_matrix())
    peaks=np.zeros(3);margins=np.full(3,np.inf)
    for t in np.linspace(0,1,cfg['fresh_times']):
        sc=section(clock(t)@P);c=center(sc)
        m1=Lens(material(t,newr).field(sc,sup),whiten_basis,WT);g1=Lens(gs.field(sc,sup),whiten_basis)
        for k,z in enumerate((np.zeros(m),inherited(t,c),value_and_jac(t,c,alpha))):
            peaks[k]=max(peaks[k],np.max(abs(m1.state(z,cfg['required_radius']))))
            margins[k]=min(margins[k],np.min(g1.state(z,cfg['required_radius'],geometry=True)))
    print('97 NEW CLOCKS OF ORIGINAL ONE-SIDED AND BILATERAL SPHERES',peaks,margins,flush=True)
    np.savez(out/'independent-three-physical-support-worlds.npz',peaks=peaks,margins=margins)
