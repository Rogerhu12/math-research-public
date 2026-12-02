"""Nonlinear fixed-material normal graph continuation from an actual smooth F,U,W archive."""
import argparse
from math import ceil
import hashlib
import json
import os
from pathlib import Path
import time
for var in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[var]=os.environ.get('TORUS_BLAS_THREADS','1')
import numpy as np
from scipy.spatial.distance import pdist
from torsion_helix_skin_global_smooth_shape import Spec,Surface,TAU,grid,qtile,mat_lower,eval_geometry,dot
from torsion_helix_true_band_minimax import ScientificCheckpoint,json_safe


def stored(m,c):
    s=Spec.__new__(Spec);s.m=m;s.coeff=c;s.k=int(ceil(np.max(np.linalg.norm(m,axis=1))-1.e-10))
    return s


def jet(s,q,order=2):
    m=s.m;ex=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)][:1 if order==0 else 3 if order==1 else 6]
    bank=np.hstack([s.coeff*((1j*TAU*m[:,0])**i*(1j*TAU*m[:,1])**j)[:,None] for i,j in ex])
    vals=[]
    for start in range(0,len(q),384):
        vals.append((np.exp(1j*TAU*(q[start:start+384]@m.T))@bank).real)
    return np.stack(np.split(np.vstack(vals),len(ex),axis=1),axis=0)


class Basis:
    def __init__(self,k):
        self.k=k
        self.m=np.array([(i,j) for i in range(k+1) for j in range(-k,k+1)
                         if i*i+j*j<=k*k and (i>0 or j>0)],int)
        self.size=1+2*len(self.m)
        self.reg=np.r_[1.,1.+dot(self.m,self.m),1.+dot(self.m,self.m)]

    def jet(self,q,order):
        E=np.exp(1j*TAU*(q@self.m.T));out=[]
        inds=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)][:1 if order==0 else 3 if order==1 else 6]
        for i,j in inds:
            z=E*((1j*TAU*self.m[:,0])**i*(1j*TAU*self.m[:,1])**j)
            out.append(np.column_stack((np.full(len(q),float(i+j==0)),z.real,z.imag)))
        return out


def grams(J):
    return J.swapaxes(-1,-2)@J


def fit_targets(B,data):
    # On a uniform no-alias grid these real Fourier columns are orthogonal.
    return (B.T@data)/np.sum(B*B,axis=0)[:,None]


class Base:
    def __init__(self,S,orient,L,k):
        self.S=S;self.orient=orient;self.L=L;self.basis=Basis(k)
        n=4*S.k+5
        cross=orient*np.cross(S.val(n,1,0),S.val(n,0,1))
        self.normal_scale=float(np.median(np.linalg.norm(cross,axis=2)))
        self.C=Spec(cross/self.normal_scale,2*S.k)
        self.K=max(S.k,2*S.k+k)

    def shape(self,z):
        n=2*self.K+5;q=grid(n).reshape(-1,2)
        a=(self.basis.jet(q,0)[0]@z[0]).reshape(n,n)
        return Spec(self.S.val(n)+a[:,:,None]*self.C.val(n),self.K)


class Problem:
    def __init__(self,base,q,weights=None):
        self.base=base;self.q=q;self.B=base.basis.jet(q,1)
        self.F=jet(base.S,q,1);X=self.F[1:].transpose(1,2,0)
        self.inverse=np.linalg.inv(np.linalg.cholesky(grams(X))).swapaxes(-1,-2)
        W=np.linalg.norm(np.cross(X[:,:,0],X[:,:,1]),axis=1)
        self.w=np.sqrt(W/W.sum()) if weights is None else np.asarray(weights)
        self.eye=np.eye(2);self.n=len(q)

    def calculate(self,z,jac=False):
        b=self.B;d=b[0]@z[1:].T;s=self.q+d
        J=self.eye+np.stack((b[1]@z[1:].T,b[2]@z[1:].T),axis=2)
        first=jet(self.base.S,s,2 if jac else 1)
        C=jet(self.base.C,s,2 if jac else 1)
        at=self.base.basis.jet(s,2 if jac else 1);av=[v@z[0] for v in at]
        H=first[0]+av[0][:,None]*C[0]
        G=first[1:3]+np.stack([av[j][:,None]*C[0]+av[0][:,None]*C[j] for j in (1,2)])
        T=J@self.inverse
        Y=G.transpose(1,2,0)@T
        de=grams(Y)-self.eye
        vec=np.column_stack((de[:,0,0],de[:,1,1],np.sqrt(2.)*de[:,0,1]))
        ev=np.max(abs(np.linalg.eigvalsh(de)),axis=1)
        out=dict(H=H,op=ev,res=(vec*self.w[:,None]).ravel(),chart_det=np.linalg.det(J),
                 height=av[0]*np.linalg.norm(C[0],axis=1))
        if not jac:return out
        Hess=[]
        for i,j,h in ((1,1,3),(1,2,4),(2,2,5)):
            Hess.append(first[h]+av[h][:,None]*C[0]+av[i][:,None]*C[j]+
                          av[j][:,None]*C[i]+av[0][:,None]*C[h])
        dims=self.base.basis.size;Jout=np.empty((self.n,3,3*dims));jx=[]
        V1=Y[:,:,0];V2=Y[:,:,1]
        def add_block(dY0,dY1,slot):
            # Derivatives represented as (samples,physical component,basis mode).
            h0=np.einsum('ni,nik->nk',V1,dY0);h1=np.einsum('ni,nik->nk',V2,dY1)
            h2=np.einsum('ni,nik->nk',V1,dY1)+np.einsum('ni,nik->nk',V2,dY0)
            Jout[:,:,slot:slot+dims]=self.w[:,None,None]*np.stack((2*h0,2*h1,np.sqrt(2.)*h2),axis=1)
        def outer(x,basis):return x[:,:,None]*basis[:,None,:]
        da=[outer(C[0],at[i])+outer(C[i],at[0]) for i in (1,2)]
        add_block(*(da[0]*T[:,0,j,None,None]+da[1]*T[:,1,j,None,None] for j in range(2)),0)
        jx.append(outer(C[0],at[0]))
        for i,second in enumerate(((Hess[0],Hess[1]),(Hess[1],Hess[2]))):
            dd=[]
            for j in range(2):
                dB=b[1]*self.inverse[:,0,j,None]+b[2]*self.inverse[:,1,j,None]
                dd.append(outer(second[0]*T[:,0,j,None]+second[1]*T[:,1,j,None],b[0])+outer(G[i],dB))
            add_block(dd[0],dd[1],(i+1)*dims)
            jx.append(outer(G[i],b[0]))
        out['J']=Jout.reshape(3*self.n,3*dims);out['Jpos']=np.concatenate(jx,axis=2)
        return out


def chart_path(base,z0,z1,n):
    q=grid(n).reshape(-1,2);b=base.basis.jet(q,1)
    def J(z):
        return np.eye(2)+np.stack((b[1]@z[1:].T,b[2]@z[1:].T),axis=2)
    A,B=J(z0),J(z1)
    values=[np.linalg.det(A),.5*(np.linalg.det(A+B)-np.linalg.det(A)-np.linalg.det(B)),np.linalg.det(B)]
    out=[]
    freq=np.rint(np.fft.fftfreq(n)*n);ks=freq[:,None]**2+freq[None,:]**2
    if n<=4*base.basis.k:raise ValueError('Grid aliases the material Jacobian determinant')
    for v in values:
        tail=TAU**2*np.sum(abs(np.fft.fft2(v.reshape(n,n))/n**2)*ks)/(8*n*n)
        out.append(float(v.min()-tail))
    return out


def solid(spec):
    n=5*spec.k+3;p=spec.val(n);x=spec.val(n,1,0);y=spec.val(n,0,1)
    w=dot(p,np.cross(x,y));volume=np.mean(w)/3.
    if abs(volume)<1.e-12:return dict(signed_volume=volume)
    mass_center=np.einsum('ab,abj->j',w,p)/(4*n*n*volume)
    moment=np.einsum('ab,abi,abj->ij',w,p,p)/(5*n*n*volume)
    cov=moment-np.outer(mass_center,mass_center)
    return dict(no_alias_grid=n,signed_volume=volume,absolute_volume=abs(volume),centroid=mass_center,
                centered_inertia_spectrum=np.linalg.eigvalsh(cov))


def fit_u(base,U,q):
    b=base.basis.jet(q,0)[0];F=jet(base.S,q,1);C=jet(base.C,q,0)[0]
    v=jet(U,q,0)[0]
    a=dot(v,C)/dot(C,C)
    DF=F[1:3].transpose(1,2,0)
    X=np.linalg.solve(grams(DF),np.einsum('nki,nk->ni',DF,v)[:,:,None])[:,:,0]
    return fit_targets(b,np.column_stack((a,X))).T


def actual_chord(P,z,with_jac):
    s=P.calculate(z,with_jac);a,b=s['H'];e=a-b
    length=np.linalg.norm(e)
    if length<1.e-10:raise ArithmeticError('The material chord collapsed')
    return (length,e@(s['Jpos'][0]-s['Jpos'][1])/length) if with_jac else length


def fit(stage,train,anchors,z_start,target,D,reg,steps,detfloor,heightmax):
    z=z_start.copy();w=8./D
    penalty=reg*np.tile(train.base.basis.reg,3)
    history=[];lam=4.e-5
    def merit(s,ch,zz):
        return np.linalg.norm(np.r_[s['res'],w*(ch-target),penalty*zz.ravel()])
    for j in range(steps):
        s=train.calculate(z,True);ch,dc=actual_chord(anchors,z,True)
        old=merit(s,ch,z);J=s['J'];grad=J.T@s['res']+penalty**2*z.ravel()
        M=J.T@J+np.diag(penalty**2+lam)
        sol=np.linalg.solve(M,np.column_stack((-grad,dc)))
        dx=sol[:,0]+sol[:,1]*(target-ch-dc@sol[:,0])/max(dc@sol[:,1],1.e-17)
        accepted=False
        for frac in (1.,.55,.27,.12,.055,.021):
            zz=z+frac*dx.reshape(z.shape)
            test=train.calculate(zz);cc=actual_chord(anchors,zz,False)
            val=merit(test,cc,zz)
            if test['chart_det'].min()>detfloor and max(abs(test['height']))<heightmax and val<old-1.e-12:
                z=zz;accepted=True;lam=max(1.e-7,lam*.65);break
        history.append(dict(iteration=j,objective=old,material_chord=ch,
                 independent_components_RMS=np.linalg.norm(s['res']),sample_metric_peak=s['op'].max(),
                 accepted=accepted,step_fraction=frac if accepted else 0.))
        if not accepted:
            lam*=8
            if lam>4.:break
    return z,history



def displacement_spec(base,z):
    n=2*base.basis.k+3;b=base.basis.jet(grid(n).reshape(-1,2),0)[0]
    return Spec((b@z[1:].T).reshape(n,n,2),base.basis.k)


def mixed_bounds(base,z0,z1,P,nt):
    # The physical chart and its reparametrization each vary linearly with
    # interpolation time even though their composition does not.
    H0=base.shape(z0);H1=base.shape(z1)
    Hdiff=stored(H0.m,H1.coeff-H0.coeff)
    d0=displacement_spec(base,z0);d1=displacement_spec(base,z1)
    dd=stored(d0.m,d1.coeff-d0.coeff)
    a=[max(H0.bound(i),H1.bound(i)) for i in range(4)]
    j=[max(d0.bound(i),d1.bound(i)) for i in range(4)];j[1]+=1.
    f=base.S
    y1=a[1]*j[1];y2=a[2]*j[1]**2+a[1]*j[2]
    y3=a[3]*j[1]**3+3*a[2]*j[1]*j[2]+a[1]*j[3]
    T1=(Hdiff.bound(1)+a[2]*dd.bound(0))*j[1]+a[1]*dd.bound(1)
    T2=((2*Hdiff.bound(2)*dd.bound(0)+a[3]*dd.bound(0)**2)*j[1]+
          2*(Hdiff.bound(1)+a[2]*dd.bound(0))*dd.bound(1))
    err_time=(T1*T1+y1*T2)/(4*nt*nt)
    ng=int(round(np.sqrt(P.n)))
    err_space=(y2*y2+y1*y3+f.bound(2)**2+f.bound(1)*f.bound(3))/(2*ng*ng)
    # Obtain a much sharper lower bound for baseline g using its finite Fourier spectrum.
    from torsion_helix_skin_global_smooth_shape import bilinear_tail
    nc=max(256,ng,4*f.k+5)
    G=grams(np.stack((f.val(nc,1,0),f.val(nc,0,1)),axis=-1))
    emin=bilinear_tail(G,nc);m0=float(np.linalg.eigvalsh(G)[...,0].min()-emin)
    # The relative sampled bounds use P.inverse, so a lower bound for the
    # raw baseline metric converts interpolation errors back to a relative norm.
    sample=0.
    for t in np.linspace(0.,1.,nt+1):
        val=P.calculate((1.-t)*z0+t*z1);sample=max(sample,float(val['op'].max()))
    # Linear spatial interpolation of sampled inequalities includes the same
    # interpolation error of G. Recompute its tail on the actual sampling grid.
    if ng>4*f.k:
        G0=grams(np.stack((f.val(ng,1,0),f.val(ng,0,1)),axis=-1))
        ephys=bilinear_tail(G0,ng)
    else:ephys=(f.bound(2)**2+f.bound(1)*f.bound(3))/(2*ng*ng)
    ub=sample+(err_space+err_time+sample*ephys)/m0 if m0>0 else None
    return dict(sampled_all_three_metric_peak=sample,uniform_full_space_time_upper=ub,
                time_raw_matrix_interpolation_tail=err_time,space_raw_matrix_interpolation_tail=err_space,
                reference_global_metric_lower=m0,time_intervals=nt,spatial_nodes=ng)


def shape_control():
    n=36;q=grid(n)
    x,y=TAU*q[:,:,0],TAU*q[:,:,1];R=1.;a=.29
    p=np.stack(((R+a*np.cos(y))*np.cos(x),(R+a*np.cos(y))*np.sin(x),a*np.sin(y)),axis=2)
    spec=Spec(p,3);b=Base(spec,1.,np.eye(2),2)
    P=Problem(b,grid(15).reshape(-1,2))
    sz=b.basis.size;j=np.arange(3*sz)
    z=(.003*np.cos(.62*j)).reshape(3,sz);direction=(.17*np.sin(.43*j+.17)).reshape(3,sz)
    out=P.calculate(z,True);h=2.e-6
    a1=P.calculate(z+h*direction);a0=P.calculate(z-h*direction)
    fd=(a1['res']-a0['res'])/(2*h);pred=out['J']@direction.ravel()
    err=np.linalg.norm(fd-pred)/max(np.linalg.norm(pred),1.e-15)
    pos=(a1['H']-a0['H'])/(2*h);poserr=np.max(abs(pos-np.einsum('nik,k->ni',out['Jpos'],direction.ravel())))
    mom=solid(spec);theory=2*np.pi*np.pi*R*a*a
    if err>2.e-7 or poserr>2.e-7 or abs(mom['absolute_volume']-theory)>5.e-11:
        raise ArithmeticError('Finite normal-graph Jacobian or exact solid moment checks failed')
    return dict(relative_tensor_jacobian=err,physical_point_jacobian=poserr,
                round_torus_volume=mom['absolute_volume'],expected_volume=theory)


def run():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--smooth-state',required=True);ap.add_argument('--state-radius-return',required=True)
    ap.add_argument('--field-cutoff',type=int,default=4);ap.add_argument('--training',type=int,default=25)
    ap.add_argument('--verification',type=int,default=56);ap.add_argument('--reach-stride',type=int,default=2)
    ap.add_argument('--steps',type=float,nargs='+',default=[.005,.025,.08,.18,.34,.55])
    ap.add_argument('--iterations',type=int,default=9);ap.add_argument('--regularization',type=float,default=.0003)
    ap.add_argument('--max-height-over-D',type=float,default=.15);ap.add_argument('--chart-det-floor',type=float,default=.08)
    ap.add_argument('--time-cells',type=int,default=3)
    ap.add_argument('--checkpoint-file',default='normal_graph_continue.jsonl')
    ap.add_argument('--save-state')
    o=ap.parse_args()
    if (min(o.steps)<=0 or np.any(np.diff(o.steps)<=0) or o.training<=2*o.field_cutoff or
        o.verification<=2*o.field_cutoff or min(o.time_cells,o.iterations)<1):ap.error('Invalid continuation controls')
    cp=ScientificCheckpoint(o.checkpoint_file);start=time.perf_counter_ns()
    try:
        ctrl=shape_control();cp.save('finite_normal_graph_and_solid_moment_oracle',ctrl)
        with np.load(o.smooth_state,allow_pickle=False) as row:
            S=stored(row['initial_modes'],row['initial_coeff'])
            U=stored(row['velocity_modes'],row['velocity_coeff'])
            W=stored(row['acceleration_modes'],row['acceleration_coeff'])
            ori=float(row['normal_orientation']);L=row['L'];labs=row['chord_labels']
        D=json.loads(Path(o.state_radius_return).read_text())['best']['D']
        base=Base(S,ori,L,o.field_cutoff)
        training=Problem(base,grid(o.training).reshape(-1,2))
        verification=Problem(base,grid(o.verification).reshape(-1,2))
        anchors=Problem(base,labs)
        force=fit_u(base,U,training.q);vshape=training.calculate(np.zeros_like(force))
        z=np.zeros_like(force)
        ref=S.points(labs);vr=U.points(labs);e=(ref[0]-ref[1])/np.linalg.norm(ref[0]-ref[1])
        slope=e@(vr[0]-vr[1]);source_length=np.linalg.norm(ref[0]-ref[1])
        if abs(slope)<.02*D:raise ArithmeticError('Archived nonrigid chord normalization did not reproduce')
        initial=solid(S);actual_source=eval_geometry(Surface(S,o.verification,ori,L),o.reach_stride)
        cp.save('actual_smooth_shape_and_archived_chord_restored',dict(
            SHA256=hashlib.sha256(Path(o.smooth_state).read_bytes()).hexdigest(),
            source_spectrum_cutoff=S.k,original_chord=source_length,original_rate=slope,D=D,
            source_body=initial,source_smooth_geometry=actual_source,
            determined_normal_graph_height_scale=base.normal_scale))
        out=[];prev=0.
        for h in o.steps:
            target=source_length+h*slope
            if target<=.01*D:break
            zz=z+(h-prev)*force
            init=training.calculate(zz)
            # Warm starts are optional; always begin from an actual geometrically
            # admitted previous state if its extrapolation fails the explicit guards.
            if init['chart_det'].min()<o.chart_det_floor or np.max(abs(init['height']))>o.max_height_over_D*D:
                zz=z.copy()
            ans,iterations=fit(h,training,anchors,zz,target,D,o.regularization,o.iterations,
                                o.chart_det_floor,o.max_height_over_D*D)
            v=verification.calculate(ans);moment=solid(base.shape(ans))
            ng=max(o.verification,2*base.K+7)
            phys=Surface(base.shape(ans),ng,ori,L);geometry=eval_geometry(phys,max(1,ng//36))
            actual=actual_chord(anchors,ans,False)
            lower=max(.5*abs(actual-source_length),
                mat_lower(verification.F[0].reshape(o.verification,o.verification,3),
                          v['H'].reshape(o.verification,o.verification,3)))
            chart=chart_path(base,z,ans,max(88,4*o.field_cutoff+7))
            finite=mixed_bounds(base,z,ans,verification,o.time_cells)
            rec=dict(time=h,previous_time=prev,target_chord=target,actual_chord=actual,
                achieved_absolute_chord_fraction=(actual-source_length)/(target-source_length),
                true_tested_material_lower=lower,sampled_geometry=geometry,shape_solid_moments=moment,
                source_to_current_absolute_volume_difference=abs(moment['absolute_volume']-initial['absolute_volume'])
                    if 'absolute_volume' in moment else None,
                source_to_current_centered_moment_spectrum_difference=(moment['centered_inertia_spectrum']-
                    initial['centered_inertia_spectrum']) if 'centered_inertia_spectrum' in moment else None,
                chart_path_Bernstein_lower=chart,all_sampled_material_Gram=qtile(v['op']),
                entire_interval_metric=finite,sampled_physical_height=qtile(abs(v['height'])),
                last_actual_solver_record=iterations[-1] if iterations else None,iterations=len(iterations))
            cp.save('actual_nonlinear_normal_graph_continuation',rec);out.append(rec)
            if o.save_state:
                d=Path(o.save_state);d.mkdir(parents=True,exist_ok=True)
                np.savez_compressed(d/f'normal_graph_{h:.6g}.npz',source_modes=S.m,source_coeff=S.coeff,
                    normal_modes=base.C.m,normal_coeff=base.C.coeff,field_frequencies=base.basis.m,
                    previous_coeff=z,shape_material_coeff=ans,chord_labels=labs,time=h,
                    marked_L=L,normal_orientation=ori)
            # A genuine continuation remains on the verified degree-one chart.
            if min(chart)<=0 or v['chart_det'].min()<=0:break
            z=ans;prev=h
        print(json.dumps(json_safe(dict(control=ctrl,source_solid=initial,
              source_D=D,source_shape_spectrum=S.k,continuation=out,
              science_ns=time.perf_counter_ns()-start)),sort_keys=True,allow_nan=False),flush=True)
    finally:
        cp.close();print('NONLINEAR_NORMAL_GRAPH_SCIENCE_NS',time.perf_counter_ns()-start,flush=True)


if __name__=='__main__':
    run()
