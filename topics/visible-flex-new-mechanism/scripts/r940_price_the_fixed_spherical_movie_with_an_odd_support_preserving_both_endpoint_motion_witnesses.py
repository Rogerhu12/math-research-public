"""Change the registered physical sphere on the common nullspace of its two endpoint witnesses."""
from pathlib import Path
import json
import sys
import numpy as np
from scipy.linalg import null_space
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from scipy.spatial.transform import Rotation
import r940_move_the_physical_sixth_degree_sphere_on_an_exact_gauss_support_area_level_and_reprice_the_entire_material_metric as physical

core, joint, free, prior, power = physical.core, physical.joint, physical.free, physical.prior, physical.power
Sites, Support, clock, surface = physical.Sites, physical.Support, physical.clock, physical.surface
transpose = physical.transpose

def area_rotation(c, v, derivatives=False):
    length2 = c @ c
    scale = 1 + length2
    d = v / scale
    dot = d @ c
    e = length2 * (d @ d) - dot ** 2
    numerator = e*c - length2*d + dot*c
    z = 2*numerator/(1+e)
    if not derivatives:
        return z
    de = 2*(length2*d-dot*c)/scale
    dn = np.outer(c,de+c/scale) - length2*np.eye(len(c))/scale
    return z,(2*dn-np.outer(z,de))/(1+e)

def witness_rows(x, y, design, weights):
    rows = []
    for weight in weights:
        w = weight / weight.sum()
        a = x - w @ x
        b = y - w @ y
        d = design - np.einsum('n,nji->ji',w,design)
        rows.extend(np.einsum('n,ni,nkj->ijk',w,a,d).reshape(9,-1))
        rows.append(np.einsum('n,ni,nji->j',w,b,d))
    return np.asarray(rows)

class Lens:
    def __init__(self, field, basis, white=None):
        X,N,d,J,jN,Q=field
        self.h0=np.einsum('ni,ni->n',N,X)
        self.dh=np.einsum('ni,nki,kj->nj',N,d,basis,optimize=True)
        self.q=np.einsum('nkxy,kd->ndxy',Q,basis,optimize=True)
        self.J=J if white is None else J@transpose(white)
        self.N=jN if white is None else jN@transpose(white)

    def state(self,z,need,derivatives=False,geometry=False):
        V=self.J+np.einsum('ndij,d->nij',self.q,z,optimize=True)@self.N
        if not geometry:
            value,vec=np.linalg.eigh(transpose(V)@V)
            if not derivatives:return np.log(value)
            vn=V@vec
            nn=self.N@vec
            g=2*np.einsum('nix,ndij,njx->nxd',vn,self.q,nn,optimize=True)/value[:,:,None]
            return np.log(value),g
        if np.min(np.linalg.det(V))<=0:raise ArithmeticError('singular outward field')
        S=self.N@np.linalg.inv(V)
        k,vec=np.linalg.eigh((S+transpose(S))/2)
        value=np.column_stack((1-need*k[:,1],1+need*k[:,0],(self.h0+self.dh@z)/need-1))
        if not derivatives:return value
        d=np.einsum('nix,ndij,njx->nxd',vec,self.q,vec,optimize=True)
        return value,np.stack((need*k[:,1,None]**2*d[:,1],-need*k[:,0,None]**2*d[:,0],self.dh/need),axis=1)
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    get=lambda n:np.load(next(root.rglob(n)))
    seed=get('actual-higher-angular-and-physical-sphere-from-the-saved-eight-power-updates.npz')
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    saved=get('continuous-contact-candidates-and-real-parallel-repair-of-the-full-tensor-sphere.npz')
    axes=seed['axes'];P=seed['physical'].copy();rawfield=seed['field'];mat=seed['material']
    L=int(np.sqrt(rawfield.shape[1]))-1
    def coefficients(t):
        a=(1-t)*rawfield[0]+t*rawfield[1]+t*(1-t)*np.einsum('j,jab->ab',np.cos(np.arange(len(rawfield)-2)*np.arccos(2*t-1)),rawfield[2:])
        a[:mat.shape[1]]+=np.einsum('j,jab->ab',clock(t)[1:],mat)
        return a
    def material(t,n):
        a=coefficients(t)
        H,Px,Py=core.smooth.basis(n,L);v=H@a;z=np.linalg.norm(v,axis=1);R=v/z[:,None]
        F=np.stack((Px@a,Py@a),axis=2)
        F=(F-R[:,:,None]*np.einsum('ni,nij->nj',R,F)[:,None,:])/z[:,None,None]
        return Sites(axes,R,F)
    model=joint.Model(6);model.centers=list(np.split(axes,np.cumsum([2*k+1 for k in range(6)])))
    pts,ws=joint.quad(cfg['quad']);tab=model.tab(pts);raw=free.first.last.RawGeometry(axes,pts)
    ref=raw.B@old['coeff'][0];don=old['donor']
    _,_,A0,M0,_=free.geo.moments(ref,np.zeros_like(ref),raw.B@don,ws,0.,0.,True)
    off=float(bal['offset'])+float(saved['offset'])
    def section(c):return free.prev.Section(model,c,off,tab,ws,don,[M0,M0*M0-4*np.pi*A0])
    sup=Support(cfg['degrees'])
    work=np.asarray(seed['times'])
    mark=saved['marked'];weights=saved['weights']
    initial=Sites(axes,mark).field(section(P[0]),sup)
    final=material(1.,mark).field(section(P[1]),sup)
    rows=witness_rows(initial[0],final[0],final[2]/sup.sq[None,:,None],weights)
    lengths=np.linalg.norm(rows,axis=1)
    normalized=rows/np.maximum(lengths[:,None],1e-14)
    U=null_space(normalized,rcond=cfg['rank_tolerance'])
    assert U.shape[1]>=len(sup.sq)-20 and np.max(np.abs(rows@U))<5e-9
    basis=U/sup.sq[:,None]
    print('TRUE ENDPOINT NULLSPACE',U.shape,np.linalg.svd(normalized,compute_uv=False).tolist(),np.max(np.abs(rows@U)),flush=True)
    times=np.linspace(0,1,cfg['times'])
    q,quad_weights=joint.quad(cfg['support_quad']);quad_weights*=4*np.pi/quad_weights.sum()
    qr=free.first.last.RawGeometry(axes,q)
    def center(sc):
        N,T=surface(qr,q,sc,True)
        return U.T@(((quad_weights*T)@sup.basis(N))/(2*sup.sq))
    dim=U.shape[1]
    scs=[section(clock(t)@P) for t in times]
    centers=np.asarray([center(sc) for sc in scs])
    print('PROJECTED CENTERS INITIAL MINIMUM MAXIMUM FINAL',np.linalg.norm(centers[0]),np.linalg.norm(centers,axis=1).min(),np.linalg.norm(centers,axis=1).max(),np.linalg.norm(centers[-1]),flush=True)
    endpoint=area_rotation(centers[-1],.08*np.cos(np.arange(dim)))
    probe=physical.positions(final,basis@endpoint)
    old=physical.marked(initial[0],final[0],weights)
    new=physical.marked(initial[0],probe,weights)
    var=[]
    for w in weights:
        w=w/w.sum();d=probe-final[0];d=d-w@d;var.append(w@np.sum(d*d,axis=1))
    assert np.max(abs(new*new-old*old-var))<1e-9
    print('NONZERO ENDPOINT TEST',np.linalg.norm(endpoint),old,new,var,flush=True)
    need=cfg['required_radius']
    def whitener(rays):
        # No support jet is needed to build the fixed original comparison tensor.
        mats=[]
        for t in work:
            obj=material(t,rays);_,_,J,_,_=surface(obj.raw,rays if obj.T is None else obj.n,section(clock(t)@P))
            if obj.T is not None:J=J@obj.T
            mats.append(transpose(J)@J)
        inputs=np.stack(mats,axis=1);cent=[]
        for i in range(0,len(inputs),96):cent.append(power.solve(inputs[i:i+96],(2,8,32,64),5e-15)[0])
        return np.linalg.inv(np.linalg.cholesky(np.concatenate(cent)))
    if cfg.get('both_ends'):
        from r940_move_both_marked_ends_of_the_reciprocal_sphere_without_decreasing_either_signed_witness import solve
        parent=get('protected-odd-spherical-support-and-its-actual-endpoint-kernel.npz')
        def full_center(sc):
            n,tau=surface(qr,q,sc,True)
            return ((quad_weights*tau)@sup.basis(n))/(2*sup.sq)
        solve(cfg,out,parent,sup,initial,final,weights,P,axes,section,material,full_center,whitener)
        return
    rays=np.vstack([joint.sphere(level)[0]@Rotation.from_rotvec(rot).as_matrix() for level,rot in cfg['angular_banks']])
    W=whitener(rays)
    grays=joint.sphere(cfg['geometry_level'])[0]@Rotation.from_rotvec([.031,-.026,.145]).as_matrix()
    guard=Sites(axes,grays)
    models=[];geo=[]
    for t,sc in zip(times,scs):
        models.append(Lens(material(t,rays).field(sc,sup),basis,W))
        geo.append(Lens(guard.field(sc,sup),basis))
    def row(jac,w):
        return (jac[:,None,:]*w[None,:,None]).reshape(len(jac),-1)
    def evaluate(C,loads=False):
        top=0.;margin=np.inf;addr=None;gg=None;A=[];rhs=[]
        for i,(t,c,mat,contact) in enumerate(zip(times,centers,models,geo)):
            w=clock(t)[1:];z=area_rotation(c,w@C)
            if loads:
                _,dz=area_rotation(c,w@C,True)
                g,dg=mat.state(z,need,True);f,df=contact.state(z,need,True,True)
            else:g=mat.state(z,need);f=contact.state(z,need,geometry=True)
            ix=np.unravel_index(np.argmax(abs(g)),g.shape)
            if abs(g[ix])>top:top=abs(g[ix]);addr=(i,)+ix
            iy=np.unravel_index(np.argmin(f),f.shape)
            if f[iy]<margin:margin=f[iy];gg=(i,)+iy
            if not loads:continue
            keep=cfg['active']
            for side in range(2):
                for sgn in (-1,1):
                    v=sgn*g[:,side];sel=np.argsort(v)[-keep:]
                    J=row(sgn*dg[sel,side]@dz,w)
                    A.append(np.c_[J,-np.ones(len(J))]);rhs.extend(-v[sel])
            for side in range(3):
                sel=np.argsort(f[:,side])[:keep]
                J=row(-df[sel,side]@dz,w)
                A.append(np.c_[J,np.zeros(len(J))]);rhs.extend(f[sel,side]-cfg['geometry_slack'])
        return (top,margin,addr,gg),(A,rhs)
    C=np.zeros((4,dim));history=[];trials=[]
    for it in range(cfg['steps']+1):
        now,modelrows=evaluate(C,it<cfg['steps']);history.append(now[:2])
        print('PROTECTED SUPPORT FULL BANK',it,now,flush=True)
        if it==cfg['steps']:break
        A,rhs=modelrows
        res=linprog(np.r_[np.zeros(C.size),1.],A_ub=csr_matrix(np.vstack(A)),b_ub=rhs,bounds=[(-cfg['step'],cfg['step'])]*C.size+[(0,None)],method='highs')
        if not res.success:print('FULL BANK LP STATUS',res.message,flush=True);break
        for rate in .5**np.arange(9):
            candidate=C+rate*res.x[:-1].reshape(C.shape)
            try:tr,_=evaluate(candidate)
            except ArithmeticError:continue
            trials.append([it,rate,*tr[:2]])
            if tr[0]<now[0]-cfg['min_decrease'] and tr[1]>cfg['geometry_slack']/2:
                C=candidate;break
        else:break
    last,_=evaluate(C);endz=area_rotation(centers[-1],C[0])
    shifted=physical.positions(final,basis@endz)
    print('ACTUAL PROTECTED ENDPOINT',old,physical.marked(initial[0],shifted,weights),np.linalg.norm(endz),last,flush=True)
    np.savez_compressed(out/'protected-odd-spherical-support-and-its-actual-endpoint-kernel.npz',support_coordinates=C,nullspace=U,whitened_rows=rows,centers=centers,history=history,trials=trials,old=old,new=physical.marked(initial[0],shifted,weights),degrees=cfg['degrees'])
    del models,geo,W
    v=cfg['fresh_rotation'];ar=joint.sphere(cfg['fresh_level'])[0]@Rotation.from_rotvec(v).as_matrix()
    aw=whitener(ar);physical_guard=Sites(axes,joint.sphere(cfg['geometry_level'])[0]@Rotation.from_rotvec(v[::-1]).as_matrix())
    peak0=peak=0.;g0=gc=np.inf
    for t in np.linspace(0,1,cfg['fresh_times']):
        sc=section(clock(t)@P);cen=center(sc);z=area_rotation(cen,clock(t)[1:]@C)
        a=Lens(material(t,ar).field(sc,sup),basis,aw);f=Lens(physical_guard.field(sc,sup),basis)
        peak0=max(peak0,np.max(abs(a.state(np.zeros(dim),need))));peak=max(peak,np.max(abs(a.state(z,need))))
        g0=min(g0,np.min(f.state(np.zeros(dim),need,geometry=True)));gc=min(gc,np.min(f.state(z,need,geometry=True)))
    print('UNSEEN PHYSICAL CLOCKS AND ANGULAR SITES',peak0,peak,g0,gc,flush=True)
    np.savez(out/'independent-protected-support-and-focal-comparison.npz',values=[peak0,peak,g0,gc])

if __name__=='__main__':
    main()
