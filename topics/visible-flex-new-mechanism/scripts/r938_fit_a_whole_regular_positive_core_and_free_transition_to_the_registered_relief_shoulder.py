"""Solve a single full mixed-curvature polar disk from the preserved 32768-angle shoulder."""
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.interpolate import BPoly, CubicSpline
from scipy.spatial.transform import Rotation
from scipy.special import roots_legendre
from r938_eliminate_the_signed_Hopf_moments_on_one_entire_regular_polar_disk import Metric, FullDisk
import r938_develop_the_full_relief_waist_in_fixed_turning_labels_and_a_rising_negative_curvature as donor
import r938_read_a_registered_negative_shoulder_and_positive_spindle_as_one_closed_trial_position as original

TAU=2*np.pi
ORD=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def norm(x):return np.linalg.norm(x,axis=-1)
def sha(path):
    with open(path,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def plain(x):
    if isinstance(x,dict):return {k:plain(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):return [plain(v) for v in x]
    if isinstance(x,np.ndarray):return plain(x.tolist())
    if isinstance(x,(np.integer,np.floating,np.bool_)):return x.item()
    return x
def archive(out,name,**v):
    path=out/(name+'.npz');np.savez_compressed(path,**v)
    return dict(name=path.name,bytes=path.stat().st_size,sha256=sha(path))


class Shoulder:
    def __init__(self,cfg,saved):
        path=saved/cfg['field_name']
        if path.stat().st_size!=cfg['field_bytes'] or sha(path)!=cfg['field_sha256']:
            raise ValueError('Different 32768-angle shoulder')
        if sha(saved/'summary.json')!=cfg['parent_summary_sha256']:raise ValueError('Different parent')
        self.cfg=cfg;self.wa=donor.Waist(cfg['design'],160)
        with np.load(path,allow_pickle=False) as f:
            self.s=f['s'];self.clock=f['meridian'];self.labels=f['material_labels']
            self.six=f['six_at_labels'];self.cf=f['shoulder_primary_coefficients']
            theta=f['theta'];u=f['material_u'];rho=f['rho'];ry=f['residual_C_and_signed_Y'][-1]
        self.n=len(theta)
        if self.n!=32768 or self.s[-1]!=.24 or self.six.shape!=(len(self.s),6,512,3):
            raise ValueError('Original shoulder dimensions, physical endpoint or label count changed')
        if np.max(abs(self.labels-TAU*np.arange(512)/512))>4e-14:raise ValueError('Original arclength labels changed')
        self.p,self.v,self.acc,self.qneg=self.clock[-1]
        C=rho/np.sqrt(1-(rho*self.v)**2)+ry[0];Y=ry[1]
        ell=1/(self.p*C);mix=Y/(self.p**2*C);nr=Y**2/(self.p**3*C)-self.acc*C
        lmn=np.stack((ell,mix,nr),axis=-1)
        interp=CubicSpline(np.r_[u,TAU],np.vstack([lmn,lmn[:1]]),axis=0,bc_type='periodic')
        size=cfg['input_circle_angles'];arg=TAU*np.arange(size)/size
        def boundary(value):
            l,m,n=value.T;H=(n+l)/2
            return H,self.p**2*((n-l)/2+1j*m)
        H,Q=boundary(interp(arg))
        sh=np.fft.fft(H)/size;sq=np.fft.fft(Q)/size
        cutoff=cfg['input_highest_original_mode']
        if 2*cutoff>=size or cutoff%2:raise ValueError('A genuine positive and negative Hopf pair is required')
        self.spect=np.array([(sh[k].real,sq[k].real,sq[-k].real) for k in range(0,cutoff+1,2)])
        hh,qq=boundary(lmn)
        def check_spectrum(u0):
            h=np.zeros(len(u0));q=np.zeros(len(u0),complex)
            for j,(hc,pc,nc) in enumerate(self.spect):
                z=np.exp(2j*j*u0)
                h+=hc*((2*z.real) if j else 1)
                q+=pc*z+nc*z.conjugate() if j else nc
            return h,q
        dh,dq=check_spectrum(u)
        self.input=dict(source_native_angles=self.n,registered_angles=len(arg),retained_k_max=cutoff,
               native_H_max_difference=np.max(abs(hh-dh)),native_Q_over_P2_max_difference=np.max(abs(qq-dq))/self.p**2,
               p_v_acc=list(self.clock[-1,:3]),angular_curvature_range=[ell.min(),ell.max()],
               signed_m_range=[mix.min(),mix.max()],K_at_rim=-self.acc/self.p,
               current_full_spherical_K=(1-self.v*self.v)/self.p**2,
               allowed_spherical_K_if_shape_frozen_at_B4=np.min(4*ell-4*mix**2/(4-ell)),
               original_waist_displacement=self.wa.R*(self.wa.A-self.wa.B),
               strict_theorem_waist_displacement_lower=.7518,strict_theorem_current_signed_radius=.25)
        lc=2*np.fft.rfft(interp(arg)[:,0]).real/size;lc[0]/=2
        ms=-2*np.fft.rfft(interp(arg)[:,1]).imag/size
        ks=np.arange(2,size//2,2)
        # At this entry t points toward the upper pole and v,m are recorded in that convention.
        self.input['hypothetical_pole_Z_minus_one_full_grid']=float(self.v**2+self.p**2*(lc[0]**2+
              .5*np.sum(lc[ks]**2-(ks*lc[ks]+self.v*ms[ks])**2/(ks**2-1)))-1)
        self.angle_cache={}
        # Below the first positive cutoff projected_station uses only the prescribed quartic clock.
        class Quartic:
            def data(_,s):
                R=self.wa.R
                return R*(1+(s/R)**4/64),(s/R)**3/16,3*s*s/(16*R**3),0.
        self.germ=Quartic()
    def angle(self,u):
        key=np.ascontiguousarray(u).tobytes()
        # Bound the large original turning-coordinate Fourier matrices in memory.
        if key not in self.angle_cache:
            self.angle_cache.clear();self.angle_cache[key]=original.AngleRead(self.wa,u,self.n)
        return self.angle_cache[key]
    def left(self,u):
        return self.angle(u).all(self.cf[-1])
    def original_rings(self,ids,u):
        a=self.angle(u)
        return np.stack([original.projected_station(self.wa,self.germ,self.s[i],a,self.cf[i],self.cf[0])
                         for i in ids],axis=1)


def choose(sh,cfg):
    tests=[]
    r=np.linspace(0,1,801)
    for a,b,c in cfg['metric_pool']:
        g=Metric(sh.p,sh.v,sh.acc,a,b,c)
        p,v,K=g.geometry(r);q=g.jet(r*r)[0]
        if np.min(q)<.18:continue
        L=float(g.arclength([1.])[0])
        # Use a shared reference with actual positive core, negative shoulder endpoint and admissible size.
        overshoot=max(0.,max(abs(K))-15.)+max(0.,max(abs(v))-1.20)
        score=10*overshoot+abs(L-cfg['initial_length_target'])+.014*max(abs(K))
        tests.append(dict(abc=[a,b,c],score=score,L=L,K=[K.min(),K.max()],slope=[v.min(),v.max()],
                    core_K=4*a*b,min_inverse_density=min(q),polar_core_arclength=g.arclength([np.sqrt(c)])[0]))
    if not tests:raise ValueError('No positive reference density returned')
    tests.sort(key=lambda z:z['score'])
    return Metric(sh.p,sh.v,sh.acc,*tests[0]['abc']),tests


def train(disk,cfg,control,out,report,save):
    nr,nu=cfg['work_grid']
    # Include a cluster near the fixed full shoulder, and independent samples in the spherical core.
    r=np.unique(np.r_[(1-np.cos(np.linspace(0,np.pi,nr)))/2,np.sqrt(disk.g.cut)])
    u=np.pi*(np.arange(nu)+.31)/nu
    M=disk.affine(r,u);K=disk.g.geometry(r)[2][:,None]
    def read(z):
        H,A,B=M@z
        G=H*H-A*A-B*B-K
        cur=abs(H)+np.hypot(A,B)
        return H,A,B,G,cur
    def cost(E,cur):
        return float(np.mean(E**2)+cfg['curvature_weight']*np.mean(np.maximum(0.,cur-3.85)**2))
    for step in range(cfg['GN_steps']+1):
        H,A,B,E,cur=read(control)
        base=cost(E,cur)
        row=dict(step=step,cost=base,peak=np.max(abs(E)),rms=np.sqrt(np.mean(E**2)),kappa=np.max(cur))
        report.append(row);save()
        if step==cfg['GN_steps']:break
        J=2*(H[...,None]*M[0,:,:,1:]-A[...,None]*M[1,:,:,1:]-B[...,None]*M[2,:,:,1:])
        rad=np.maximum(1e-14,np.hypot(A,B))
        Jk=np.sign(H)[...,None]*M[0,:,:,1:]+(A[...,None]*M[1,:,:,1:]+B[...,None]*M[2,:,:,1:])/rad[...,None]
        scale=np.sqrt(cfg['curvature_weight'])
        violated=cur>3.85
        mat=np.vstack([J.reshape(E.size,-1),scale*Jk[violated]])
        vec=np.r_[E.ravel(),scale*(cur[violated]-3.85)]
        col=np.maximum(.001,np.linalg.norm(mat,axis=0))
        a=mat/col
        dz=np.linalg.solve(a.T@a+cfg['damping']*np.eye(len(col)),-a.T@vec)/col
        best=(base,0.,control)
        for amp in (1.,.5,.25,.125,.0625,.03125,.015625):
            cand=control.copy();cand[1:]+=amp*dz
            _,_,_,e1,c1=read(cand);cs=cost(e1,c1)
            if cs<best[0]:best=cs,amp,cand
        row['accepted_fraction']=best[1]
        if best[1]==0:break
        control=best[2].copy()
        row['state']=archive(out,f'accepted-{step+1}',control=control,work_r=r,work_u=u)
        save()
    return control

def positive_freq(v,axis):
    z=np.fft.rfft(v,axis=axis)/v.shape[axis]
    idx=[slice(None)]*z.ndim
    idx[axis]=slice(1,-1 if v.shape[axis]%2==0 else None)
    z[tuple(idx)]*=2
    return z


class World:
    def __init__(self,disk,sh,z,cfg,grid,height):
        self.d=disk;self.g=disk.g;self.sh=sh;self.z=z;self.cfg=cfg
        nr,nu=grid;self.r=np.unique(np.r_[np.linspace(0,1,nr),np.sqrt(self.g.cut)])
        self.u=TAU*np.arange(nu)/nu;self.nworld=nu
        rad=self.r;u=self.u;mid=(rad[:-1]+rad[1:])/2
        allr=np.r_[rad,mid]
        H,A,B=disk.fields(allr,u,z,cfg['extra_check_buffer'])
        shape=np.array([H-A,B,H+A])
        self.aux=shape[:,:len(rad)]
        eu=np.column_stack([-np.sin(u),np.cos(u),0*u])
        er=np.column_stack([np.cos(u),np.sin(u),0*u]);nin=np.tile([0.,0.,-1.],(nu,1))
        F=np.stack((eu,er,nin),axis=-1);X=np.zeros_like(eu)
        frames=[F.copy()];coords=[X.copy()]
        lengths=self.g.arclength(rad,48)
        for i,ds in enumerate(np.diff(lengths)):
            j=i+len(rad)
            omega=np.stack([shape[2,j],shape[1,j],0*u],axis=-1)
            half=Rotation.from_rotvec(omega*(ds/2)).as_matrix()
            X=X+ds*(F@half)[...,1]
            F=F@Rotation.from_rotvec(omega*ds).as_matrix()
            frames.append(F.copy());coords.append(X.copy())
        frames=np.array(frames);coords=np.array(coords)
        # The marked vertical mirrors fix both axes; a single physical pole height is the remaining pose.
        left=sh.left(u);best_h=float(np.mean(left[0,0,:,2]-coords[-1,:,2]))
        self.height=best_h if height is None else height
        self.independent_height=best_h;coords[:,:,2]+=self.height
        q,qx,_=self.g.jet(rad**2)
        xr=frames[:,:,:,1]/q[:,None,None]
        xrr=(self.aux[2][...,None]*frames[:,:,:,2]-(2*rad*q*qx)[:,None,None]*xr)/q[:,None,None]**2
        self.frames=frames
        cf=positive_freq(np.stack((coords,xr,xrr),axis=1),2)
        # Make the three polar Cartesian harmonics exact in the selected finite model.
        delta=cf[0].copy()
        cf[0,0,1:]=0;cf[0,1,0]=0;cf[0,1,2:]=0
        cf[0,2,1]=0;cf[0,2,3:]=0
        self.polar_projection=float(np.max(abs(cf[0]-delta)))
        self.raw=BPoly.from_derivatives(rad,list(cf))
        self.q1,self.qx1,_=self.g.jet(1.)
        self.width=cfg['clamp_radial_width']
        self.hw=BPoly.from_derivatives([1-self.width,1.],
                  [[np.zeros(3),np.zeros(3),np.zeros(3)],[np.eye(3)[0],np.eye(3)[1],np.eye(3)[2]]])
    def raw_parts(self,r,u):
        k=np.arange(self.raw.c.shape[-2])
        e=np.exp(1j*k[:,None]*u)
        ang=[((1j*k)**j)[:,None]*e for j in range(3)]
        rows=[self.raw(r,nu=i) for i in range(3)]
        return np.array([[np.einsum('rkc,ku->ruc',row,a,optimize=True).real for a in ang] for row in rows])
    def collar_delta(self,u):
        L=self.sh.left(u)
        q=float(self.q1);qx=float(self.qx1)
        want=np.stack((L[0],-L[1]/q,(L[2]+2*qx*L[1])/q**2))
        return want-self.raw_parts(np.array([1.]),u)[:,:,0]
    def raw_or_clamped(self,r,u,clamp=True):
        V=self.raw_parts(r,u)
        if clamp:
            rows=np.flatnonzero(r>1-self.width)
            if len(rows):
                delta=self.collar_delta(u)
                for i in range(3):
                    h=self.hw(r[rows],nu=i)
                    for j in range(3):V[i,j,rows]+=np.einsum('ri,iuc->ruc',h,delta[:,j])
        return V
    def jets(self,r,u,clamp=True):
        S=self.raw_or_clamped(r,u,clamp);q,qx,_=self.g.jet(r*r)
        q=q[:,None,None];b=(2*r*qx)[:,None,None]
        return np.array([S[0,0],-q*S[1,0],S[0,1],q*q*S[2,0]+q*b*S[1,0],
                         -q*S[1,1],S[0,2]])
    def check_pole(self):
        q=float(self.g.jet(0.)[0]);u=np.array([0.,np.pi/4,np.pi/2])
        V=self.raw_parts(np.array([0.]),u)
        h=V[2,0,0,:,2]*q*q
        # For the inward normal -ez, convert z'' to the shape components.
        vals=-np.linalg.eigvalsh([[h[0],h[1]-(h[0]+h[2])/2],[h[1]-(h[0]+h[2])/2,h[2]]])
        sh=self.aux[:,0]
        return dict(polar_projection=self.polar_projection,pole_z=self.height,
            center_K=4*self.g.a*self.g.b,position_inward_principal=vals,
            position_Gauss_error=np.prod(vals)-4*self.g.a*self.g.b,
            shape_Gauss_range=[np.min(sh[0]*sh[2]-sh[1]**2),np.max(sh[0]*sh[2]-sh[1]**2)])


def measures(X,p,s,u):
    xx,tt,uu,aa,bb,cc=X
    nr=np.cross(uu,tt);area=norm(nr);N=nr/np.maximum(area,1e-16)[...,None]
    frame=np.stack((tt,uu/p[:,None,None]),axis=-2)
    g=frame@frame.swapaxes(-2,-1)
    fg=np.linalg.eigvalsh(g)
    e=np.sum(N*aa,axis=-1);f=np.sum(N*bb,axis=-1)/p[:,None];h=np.sum(N*cc,axis=-1)/p[:,None]**2
    II=np.stack([np.stack([e,f],axis=-1),np.stack([f,h],axis=-1)],axis=-2)
    valid=fg[...,0]>1e-11
    principal=np.zeros((*valid.shape,2))
    if valid.any():
        inv=np.linalg.inv(np.linalg.cholesky(g[valid]));principal[valid]=np.linalg.eigvalsh(inv@II[valid]@inv.swapaxes(-2,-1))
    def peak(value):
        a,b=np.unravel_index(np.argmax(value),value.shape)
        return dict(value=value[a,b],s=s[a],u=u[b],xyz=xx[a,b])
    rep=dict(relative_Gram=peak(np.max(abs(fg-1),axis=-1)),
        curvature_on_regular_samples=peak(np.max(abs(principal),axis=-1)),
        invalid_shape_samples=int(np.sum(~valid)),minimum_relative_area=float(np.min(area/p[:,None])),
        radius=peak(norm(xx)),minimum_oriented_support=float(np.min(np.sum(N*xx,axis=-1))))
    return rep,g,N,principal


def pose_audit(world,cfg,out,idx):
    sh,g,disk=world.sh,world.g,world.d
    nr,nu=cfg['held_layouts'][idx];u=TAU*(np.arange(nu)+.37)/nu
    rb=np.unique(np.r_[np.linspace(.001,1,nr),np.sqrt(g.cut),
                       (world.r[:-1]+world.r[1:])/2,1-world.width,1-.5*world.width])
    s=sh.s[-1]+g.arclength([1.])[0]-g.arclength(rb)
    p,_,K=g.geometry(rb)
    X=world.jets(rb,u);raw=world.jets(rb,u,False)
    rep,G,N,principal=measures(X,p,s,u)
    rawrep=measures(raw,p,s,u)[0]
    port=sh.left(u);left=np.stack([port[i,j] for i,j in ORD])
    traces=lambda z:np.max(norm(z[:,-1]-left),axis=-1)
    full=disk.fields(rb,u,world.z,cfg['extra_check_buffer'])
    H,A,B=full;err=H**2-A**2-B**2-K[:,None]
    # Saved shape uses inward N; measured shape uses Nout=U cross T, hence the overall sign.
    pred=np.stack((H+A,B,H-A))
    actual=-np.stack((np.sum(N*X[3],axis=-1),np.sum(N*X[4],axis=-1)/p[:,None],
                      np.sum(N*X[5],axis=-1)/p[:,None]**2))
    split={}
    for name,sel in [('constant_positive_core',rb**2<=g.cut),('raw_transition', (rb**2>g.cut)&(rb<1-world.width)),
                     ('cartesian_clamp',rb>=1-world.width)]:
        if sel.any():split[name]=dict(developed=measures(X[:,sel],p[sel],s[sel],u)[0],
                           fitted_Gauss_max=np.max(abs(err[sel])),fitted_Gauss_rms=np.sqrt(np.mean(err[sel]**2)))
    loc=np.unravel_index(np.argmax(abs(err)),err.shape)
    # Pure meridian reflection supplies the other hemisphere; pole and material waist are unique labels.
    pa=cfg['pair_angles'];ap=TAU*np.arange(pa)/pa
    rr=np.unique(np.r_[np.linspace(.02,1,cfg['pair_rings']),np.sqrt(g.cut),1-world.width])
    sid=np.unique(np.r_[np.linspace(0,len(sh.s)-1,cfg['shoulder_pair_rings'],dtype=int),len(sh.s)-1])
    xo=sh.original_rings(sid,ap);jo=world.jets(rr,ap)
    so=sh.s[-1]+g.arclength([1.])[0]-g.arclength(rr)
    # One shared rim. Keep the shoulder copy to measure all actual cross-piece chords.
    joined=np.concatenate((xo,jo[:,:-1]),axis=1)
    slabel=np.r_[sh.s[sid],so[:-1]];pall=np.r_[sh.clock[sid,0],g.geometry(rr[:-1])[0]]
    _,gg,nall,_=measures(joined,pall,slabel,ap)
    pairs=both_sides(joined[0],nall,slabel,ap,world.height,sh.s[-1]+g.arclength([1.])[0])
    ph=phase(gg,ap,slabel)
    field=archive(out,f'whole-{idx}',
        r_knots=world.r,u_knots=world.u,raw_bernstein=world.raw.c,pole_height=world.height,
        clamp_width=world.width,held_r=rb,held_u=u,held_s=s,xyz=X[0],gram=G,principal=principal,fit_fields=full,
        target_q_polynomial=world.g.co,control=world.z)
    return dict(actual_position=rep,raw_before_clamp=rawrep,raw_rim_six=traces(raw),clamped_rim_six=traces(X),
        fitted_full_Gauss_peak=dict(value=abs(err[loc]),r=rb[loc[0]],u=u[loc[1]]),
        fitted_full_Gauss_RMS=np.sqrt(np.mean(err**2)),physical_minus_auxiliary_shape_max=np.max(abs(actual-pred),axis=(1,2)),
        parts=split,pole=world.check_pole(),absolute_height_lsq=world.independent_height,
        source_waist_quarter_displacement=sh.input['original_waist_displacement'],
        half_period_sampled_metric=ph,ordered_pairs=pairs,archive=field)


def phase(grams,u,s):
    # In the common orthonormal material reference, test all sampled shifts up to the quarter phase.
    if np.min(np.linalg.eigvalsh(grams))<=1e-12:return dict(positive=False)
    inv=np.linalg.inv(np.linalg.cholesky(grams));best=[1.,0.,0.]
    for k in range(1,len(u)//4+1):
        new=np.roll(grams,-k,axis=1)
        ev=np.linalg.eigvalsh(inv@new@inv.swapaxes(-2,-1))
        ratio=np.maximum(ev[...,1],1/ev[...,0])
        i,j=np.unravel_index(np.argmax(ratio),ratio.shape)
        if ratio[i,j]>best[0]:best=[ratio[i,j],s[i],u[j]]
    return dict(positive=True,max_generalized_ratio=best[0],common_lower=(best[0]-1)/(best[0]+1),s_u=best[1:])


def both_sides(X,N,s,u,H,pole):
    flip=np.array([1.,1.,-1.]);positive=s>0
    pts=np.vstack([X.reshape(-1,3),(X[positive]*flip).reshape(-1,3),[[0,0,H],[0,0,-H]]])
    normals=np.vstack([N.reshape(-1,3),(N[positive]*flip).reshape(-1,3),[[0,0,1],[0,0,-1]]])
    ss=np.r_[np.repeat(s,len(u)),np.repeat(-s[positive],len(u)),pole,-pole]
    us=np.r_[np.tile(u,len(s)),np.tile(u,np.sum(positive)),0.,0.]
    diameter=0.;rho=np.inf;rad_label=None;dup=0
    for i in range(0,len(pts),96):
        ds=pts[None]-pts[i:i+96,None]
        sq=np.einsum('ijk,ijk->ij',ds,ds)
        row=np.arange(len(ds));sq[row,i+row]=np.nan
        dup+=np.count_nonzero(np.isfinite(sq)&(sq<1e-24))
        height=abs(np.einsum('ijk,ik->ij',ds,normals[i:i+96]))
        rad=np.divide(sq,2*height,out=np.full_like(sq,np.inf),where=(height>0)&(sq>1e-24))
        pos=np.unravel_index(np.argmin(rad),rad.shape);new=rad[pos]
        if new<rho:
            a=i+pos[0];b=pos[1];rho=new;rad_label=[ss[a],us[a],ss[b],us[b]]
        diameter=max(diameter,float(np.sqrt(np.nanmax(sq))))
    return dict(sampled_D_lower=diameter,minimum_ordered_radius=rho,ordered_labels=rad_label,
           duplicate_distinct_ordered=dup,points=len(pts),number_ordered=len(pts)*(len(pts)-1))

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());saved=Path(sys.argv[2]);out=Path(sys.argv[3])
    out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    rep=dict(status='entered',old_shoulder_PDE_steps=0,old_bridge_or_disk_steps=0,fit=[],physical=[])
    def save():
        rep['elapsed_ns']=time.perf_counter_ns()-start
        (out/'summary.tmp').write_text(json.dumps(plain(rep),allow_nan=False,indent=2)+'\n')
        (out/'summary.tmp').replace(out/'summary.json')
    save()
    try:
        sh=Shoulder(cfg,saved);g,pool=choose(sh,cfg)
        rep.update(registered_input=sh.input,frozen_metric=pool[0],candidate_metrics=pool)
        rep['goal']=dict(diameter_upper_needed=2.50,sufficient_closed_radius_above=.25,
                        material_quarter_bound=.7518,source_received_as='fixed finite approximation of the proven shoulder')
        save()
        disk=FullDisk(g,sh.spect,cfg)
        control=np.zeros(disk.ncol);control[0]=1.
        rep['frozen_spectrum_and_moments']=archive(out,'hard-signed-moment-data',
              signed_input_H_Qplus_Qminus=sh.spect,moment_factors=np.concatenate([m.factor for m in disk.modes]),
              mode_sizes=np.array([len(m.factor) for m in disk.modes]),abc=[g.a,g.b,g.cut],
              q_raised_power_coefficients=g.co,outer_p_v_acc=g.outer)
        save()
        control=train(disk,cfg,control,out,rep['fit'],save)
        rep['control']=archive(out,'frozen-whole-disk-H',control=control)
        u=TAU*(np.arange(cfg['boundary_hold_angles'])+.418)/cfg['boundary_hold_angles']
        H,A,B=disk.fields(np.array([1.]),u,control,cfg['extra_check_buffer'])
        # The two signed coefficients at the rim have separate reconstructions, independent of the solver's integration.
        hh=np.zeros_like(u);qq=np.zeros(len(u),complex)
        for j,(hc,pc,nc) in enumerate(sh.spect):
            zz=np.exp(2j*j*u)
            hh+=(hc*2*zz.real if j else hc)
            qq+=(pc*zz+nc*zz.conjugate() if j else nc)
        rep['rim_signed_H_ReQ_ImQ']=[np.max(abs(H[0]-hh)),np.max(abs(A[0]-qq.real/sh.p**2)),
                                      np.max(abs(B[0]-qq.imag/sh.p**2))]
        p,v,K=g.geometry(np.array([1.]));rep['complete_metric_seam_p_v_acc']=[p[0]-sh.p,-v[0]-sh.v,-K[0]*p[0]-sh.acc]
        save()
        # The high-angle read resolves every retained quadratic product in the fitted shape.
        # Use the identical moment factors and coefficients while raising only quadrature and sampling.
        nr,na=cfg['full_shape_held']
        rd=np.unique(np.r_[(1-np.cos(np.linspace(0,np.pi,nr)))/2,np.sqrt(g.cut)])
        ua=np.pi*(np.arange(na)+.217)/na
        Hl,Al,Bl=disk.fields(rd,ua,control,cfg['extra_check_buffer'])
        K=g.geometry(rd)[2];eg=Hl*Hl-Al*Al-Bl*Bl-K[:,None]
        kap=abs(Hl)+np.hypot(Al,Bl);ii=np.unravel_index(np.argmax(abs(eg)),eg.shape)
        rep['high_angle_held_shape']=dict(radial=len(rd),half_angles=na,retained_mode=cfg['input_highest_original_mode'],
                   Gauss_max=np.max(abs(eg)),Gauss_RMS=np.sqrt(np.mean(eg*eg)),radial_angle_of_max=[rd[ii[0]],ua[ii[1]]],
                   kappa=np.max(kap),sphere_core_Gauss_max=np.max(abs(eg[rd**2<=g.cut])),
                   finite_shape=archive(out,'independent-high-angle-signed-shape',r=rd,u=ua,H=Hl,ReQ_over_W=Al,ImQ_over_W=Bl,
                                        K=K,gauss=eg))
        save()
        height=None
        for idx,layout in enumerate(cfg['physical_development_grids']):
            world=World(disk,sh,control,cfg,layout,height)
            if height is None:height=world.height
            rep['physical'].append(pose_audit(world,cfg,out,idx));save()
            print('WHOLE_MIXED_DISK',idx,json.dumps(plain(rep['physical'][-1]),allow_nan=False),flush=True)
        rep['status']='complete'
    finally:save()
    print('ACTUAL_COMPLETE_MIXED_DISK',json.dumps(plain(rep),allow_nan=False),flush=True)


if __name__=='__main__':
    main()
