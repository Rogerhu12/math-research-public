"""Direct scalar Gauss--Codazzi and Euclidean closing problem for the recovered BM helix.

In geodesic gauge the metric is du^2+a(u)^2 ds^2. Set L=II_ss/a,
M=a II_su, N=II_uu. We impose M=-1+psi_s, N=N0+n+psi_u/a
and integrate L_u=psi_ss/a^2+a' N from the genuine open collar. The sole
remaining local equation is a''-M^2/a^3+L*N=0. An exact homogeneous solution
with the same nonzero flux is L0=sign*sqrt(C-a'^2-1/a^2), N0=(a^-3-a'')/L0.
The full torus may have skew period (s,u+U)~(s+h,u). We fit the actual
mid-meridian position AND frame to their reflected values at -s-h. No
inferred period or open geometry is reported as a closed surface.
"""
import argparse
import json
import os
import time

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key]=os.environ.get('TORUS_BLAS_THREADS','1')

import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.optimize import least_squares
import torsion_helix_rolling_center_whole_bvp as roll
import torsion_full_torus_periodic_fit as geom
from torsion_long_rail_scalar_closure_scan import Q0, smoothstep
from torsion_hodge_material_flow import periodic

TAU=2*np.pi


def angular_grid(n):
    return TAU*np.arange(n)/n


class Basis:
    def __init__(self,n,aord,nm,jm,b,core,sign):
        self.n,self.b,self.core,self.sign=n,b,core,sign
        self.z=np.linspace(0.,np.pi,2*n+1)
        self.aord,self.nm,self.jm=aord,nm,jm
        self.C=max(5.,1.+core.row_k**2)
        self.waves=[(2*m,j,typ) for m in range(1,nm+1) for j in range(jm+1)
                    for typ in ([0,1] if j else [0])]
        self.count=aord+(aord+1)+len(self.waves)+1
        def basis(z):
            distance=abs((z+np.pi)%TAU-np.pi)
            z0=.015/b
            cut=smoothstep((distance-z0)/(.79-z0))
            log0=.5*((1-cut)*np.log1p((b*distance)**2)+cut*np.log1p((b*np.sin(z))**2))
            power=np.arange(1,aord+1)
            return log0,cut[:,None]*(1.-np.cos(z[:,None]*power)),cut
        eps=1.8e-4
        original=basis(self.z)
        lo,hi=basis(self.z-eps),basis(self.z+eps)
        self.lb,self.ab,self.cut=original
        self.l1,self.a1,self.c1=[(p-m)/(2*eps*b) for p,m in zip(hi,lo)]
        self.l2,self.a2,_=[(p-2*z+m)/(eps*b)**2 for p,z,m in zip(hi,original,lo)]
        self.radial=self.cut[:,None]*np.cos(self.z[:,None]*np.arange(aord+1))
        self.rad=[]
        for m,j,typ in self.waves:
            if typ:
                f=np.sin(j*self.z);df=j*np.cos(j*self.z)/b
            else:
                f=np.cos(j*self.z);df=-j*np.sin(j*self.z)/b
            self.rad.append((self.cut*f,self.c1*f+self.cut*df))

    def split(self,x):
        a=self.aord
        return x[:a],x[a:2*a+1],x[2*a+1:-1],x[-1]

    def intrinsic(self,t,x):
        coeff,ncoef,waves,twist=self.split(x)
        log=self.lb+self.ab@coeff
        # Trust bounds keep the exponential inside a compact positive range.
        a=np.exp(log)
        ld=self.l1+self.a1@coeff
        ap=a*ld
        app=a*(ld*ld+self.l2+self.a2@coeff)
        exact=self.z*self.b<=.015
        u=self.z[exact]*self.b
        a[exact]=np.hypot(1.,u)
        ap[exact]=u/a[exact];app[exact]=1/a[exact]**3
        rad=self.C-ap*ap-a**-2
        lref=self.sign*np.sqrt(np.maximum(rad,.04))
        nref=(a**-3-app)/lref
        nref[exact]=0.
        angle=t[:,None]+twist*self.z[None,:]
        d=self.core.d
        ps,pss,pu=[np.zeros_like(angle) for _ in range(3)]
        for weight,(m,j,typ),(f,fp) in zip(waves,self.waves,self.rad):
            if typ:
                h=np.cos(m*angle);dh=-m*np.sin(m*angle)
            else:
                h=np.sin(m*angle);dh=m*np.cos(m*angle)
            ps+=weight*dh*f/d
            pss-=weight*(m/d)**2*h*f
            pu+=weight*(h*fp+dh*f*twist/self.b)
        corr=self.radial@ncoef
        n=nref+corr+pu/a
        m=-1.+ps
        # The homogeneous derivative Lref'=a' Nref holds whenever rad>0.
        integrand=pss/a**2+ap*(corr+pu/a)
        valid_reference=bool(np.min(rad)>.04)
        if not valid_reference:
            # On a clipped trial Lref' need not equal a' Nref. Integrate
            # the full first Codazzi equation instead of borrowing that identity.
            integrand=integrand+ap*nref
        integral=cumulative_simpson(integrand,dx=self.z[1]*self.b,axis=1,initial=0.)
        integral[:,exact]=0.
        k=self.core.frame(t)[4]
        l=k[:,None]+integral
        if valid_reference:
            l=l+(lref-lref[0])
        return a,ap,app,rad,l,m,n

    def develop(self,angles,x,full=False):
        a,ap,app,rad,l,m,n=self.intrinsic(angles,x)
        p,t,norm,b,_=self.core.frame(angles)
        frame=np.stack((t,b,norm),axis=-1)
        frames=[frame.copy()] if full else []
        points=[p.copy()] if full else []
        count=len(angles)
        ident=np.broadcast_to(np.eye(3),(count,3,3))
        e2=np.array([0.,1.,0.])
        du=self.b*np.pi/self.n
        for i in range(1,2*self.n,2):
            ww=np.stack((n[:,i],-m[:,i]/a[i]**2,np.zeros(count)),axis=1)
            w=np.zeros((count,3,3))
            w[:,0,2]=ww[:,1];w[:,1,2]=-ww[:,0]
            w[:,2,0]=-ww[:,1];w[:,2,1]=ww[:,0]
            w2=w@w
            ang=du*np.linalg.norm(ww,axis=1)
            s1=du*np.sinc(ang/np.pi)
            s2=.5*du**2*np.sinc(ang/(2*np.pi))**2
            z=ang**2
            s3=np.full(count,du**3/6.)
            ix=ang>1.e-4
            s3[ix]=du**3*(1.-np.sinc(ang[ix]/np.pi))/z[ix]
            s3[~ix]*=1.-z[~ix]/20.
            rot=ident+s1[:,None,None]*w+s2[:,None,None]*w2
            advance=du*e2+s2[:,None]*w[:,:,1]+s3[:,None]*w2[:,:,1]
            p=p+np.einsum('nij,nj->ni',frame,advance)
            frame=frame@rot
            if full:
                frames.append(frame.copy());points.append(p.copy())
        curr=(a,ap,app,rad,l,m,n)
        if full:
            return np.stack(points,axis=1),np.stack(frames,axis=1),curr
        return p,frame,curr

    def data(self,x,angles,full=False):
        twist=x[-1]
        pair=periodic(-angles-TAU*twist)
        t=np.r_[angles,pair]
        p,fr,fields=self.develop(t,x,full)
        a,ap,app,rad,l,m,n=fields
        h=len(angles)
        if full:
            end,frames=p[:,-1],fr[:,-1]
        else:
            end,frames=p,fr
        close=end[:h]-end[h:]@Q0.T
        target=Q0@frames[h:]@np.diag([-1.,-1.,1.])
        closef=frames[:h]-target
        parity=l[:h,-1]-l[h:,-1]
        gauss=app-m*m/a**3+l*n
        tr=l/a+n
        kval=l*n/a-(m/a**2)**2
        curv=.5*(abs(tr)+np.sqrt(np.maximum(tr*tr-4*kval,0.)))
        # Integral of K+ over the complete torus. This must reach at least 4pi
        # for any regular embedded closed candidate, regardless of twist.
        positive=np.maximum(-app,0.)
        curvature_mass=self.core.length*self.b*self.z[1]*np.sum(positive[:-1]+positive[1:])
        return dict(close=close,frame=closef,parity=parity,gauss=gauss,
                    curvature=curv,positive_mass=curvature_mass,radicand=rad,fields=fields,
                    points=p,frames=fr)

    def residual(self,x,angles,weights,predictor):
        d=self.data(x,angles)
        g=d['gauss']
        m=len(angles)
        count=g.size
        wg,wp,wr=weights
        cs=min(self.core.row['mat']/.3,10.)
        r=.1*cs
        # RMS normalization keeps the cost on comparable physical scales
        # when the independent integration meshes are refined.
        parts=[wg*g/np.sqrt(count)*r*r,
               wp*d['close']/np.sqrt(m)/cs,
               .32*wp*d['frame']/np.sqrt(3*m),
               .4*d['parity']/np.sqrt(m)*r,
               wr*np.maximum(0.,r*d['curvature']-.98)/np.sqrt(count),
               .75*np.maximum(0.,.08-d['radicand'])/np.sqrt(len(d['radicand'])),
               np.array([.8*max(0.,1.-d['positive_mass']/(4*np.pi))]),
               .003*(x-predictor)]
        return np.concatenate([z.ravel() for z in parts])

    def measure(self,x,ns,physics):
        t=angular_grid(ns)
        d=self.data(x,t,True)
        a,ap,app,rad,l,m,n=d['fields']
        p=d['points'][:ns];fr=d['frames'][:ns]
        rot=fr.transpose(0,1,3,2)@fr
        sr=np.linalg.norm(rot-np.eye(3),axis=(-2,-1)).max()
        # A true development also reproduces the s-jet transported along each
        # meridian. Gauss residual alone does not imply a small position defect.
        freq=np.fft.fftfreq(ns,1/ns)
        if ns%2==0:freq[ns//2]=0.
        st=np.fft.ifft(1j*freq[:,None,None]*np.fft.fft(p,axis=0),axis=0).real/self.core.d
        su=np.max(np.linalg.norm(st-a[::2][None,:,None]*fr[:,:,:,0],axis=2))
        fdv=np.gradient(p,self.b*np.pi/self.n,axis=1,edge_order=2)
        crosscheck=float(np.max(np.linalg.norm(fdv-fr[:,:,:,1],axis=2)))
        # Independent differences of the actual reconstructed tensors verify
        # both linear equations, including trial profiles outside the regular
        # homogeneous reference chart. The seam of L is tested separately.
        ds=lambda w:np.fft.ifft(1j*freq[:,None]*np.fft.fft(w,axis=0),axis=0).real/self.core.d
        du=lambda w:np.gradient(w,self.b*self.z[1],axis=1,edge_order=2)
        cd1=du(l[:ns])-ds(m[:ns])/a**2-ap*n[:ns]
        cd2=du(m[:ns])-a*ds(n[:ns])
        gc=np.stack((geom.dot(st,st),geom.dot(st,fr[:,:,:,1]),
                     geom.dot(fr[:,:,:,1],fr[:,:,:,1])),axis=-1)
        target=np.stack((a[::2]**2,np.zeros_like(a[::2]),np.ones_like(a[::2])),axis=-1)
        out=dict(s_nodes=ns,half_steps=self.n,half_length=self.b*np.pi,twist_fraction=x[-1],
                 max_sparse_Gauss=float(np.max(abs(d['gauss']))),rms_Gauss=float(np.sqrt(np.mean(d['gauss']**2))),
                 max_transverse_closing_position=float(np.max(np.linalg.norm(d['close'],axis=1))),
                 max_transverse_closing_frame=float(np.linalg.norm(d['frame'],axis=(1,2)).max()),
                 max_II_seam_mismatch=float(np.max(abs(d['parity']))),
                 transported_longitudinal_derivative_error=su,independent_meridian_velocity_error=crosscheck,actual_Gram_error=geom.relative_eigen_error(target,gc),
                 positive_gauss_mass=d['positive_mass'],required_mass=4*np.pi,
                 min_warp=float(a.min()),min_background_radicand=float(rad.min()),
                 analytic_homogeneous_chart=bool(rad.min()>.04),
                 first_Codazzi_difference_Linf=np.max(abs(cd1)),second_Codazzi_difference_Linf=np.max(abs(cd2)),
                 first_Codazzi_difference_RMS=np.sqrt(np.mean(cd1*cd1)),second_Codazzi_difference_RMS=np.sqrt(np.mean(cd2*cd2)),
                 max_abs_principal_from_II=float(np.max(d['curvature'])),frame_orthogonality=float(sr),
                 exact_collar_flux=-1.,homogeneous_C=self.C,background_sign=self.sign)
        if physics:
            # These are both half developments. Until the seam residuals
            # vanish the resulting point cloud is not a closed embedding.
            p0=p.reshape(-1,3);n0=fr[:,:,:,2].reshape(-1,3)
            inds=np.arange(len(p0)).reshape(ns,self.n+1)
            use=inds[:,1:-1].ravel()
            y=np.concatenate((p0,p0[use]@Q0.T))
            nor=np.concatenate((n0,n0[use]@Q0.T))
            diam,rb,di,ri=geom.vertex_pairs(y,nor)
            out.update(two_half_cloud_D=diam,two_half_normal_radius=rb,D_indices=di,normal_indices=ri,
                       prescribed_core_material_lower=self.core.row['mat'],interior_unit_normal_discrepancy=
                       float(np.max(abs(geom.dot(st,fr[:,:,:,2])))))
        return out

def binormal_control(core,n):
    # Run the production Euclidean transport on the known true ribbon,
    # for which position and all three frame vectors are independent oracles.
    class ExactBand(Basis):
        def intrinsic(self,angles,x):
            u=self.b*self.z
            a=np.hypot(1.,u)
            ap=u/a;app=a**-3
            shape=(len(angles),len(u))
            k=self.core.frame(angles)[4]
            return a,ap,app,np.ones_like(a),np.broadcast_to(k[:,None],shape),-np.ones(shape),np.zeros(shape)
    model=ExactBand(n,2,2,2,.18,core,-1)
    angle=angular_grid(20)
    p,fr,_=model.develop(angle,np.zeros(model.count),True)
    p0,t,nn,b,_=core.frame(angle)
    u=model.b*model.z[::2]
    a=np.hypot(1.,u)
    pos=p0[:,None,:]+u[:,None]*b[:,None,:]
    e1=(t[:,None,:]-u[:,None]*nn[:,None,:])/a[:,None]
    e2=np.broadcast_to(b[:,None,:],e1.shape)
    normal=(nn[:,None,:]+u[:,None]*t[:,None,:])/a[:,None]
    desired=np.stack((e1,e2,normal),axis=-1)
    return dict(steps=n,position_error=np.max(abs(pos-p)),frame_error=np.max(abs(desired-fr)))


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--core',type=int,choices=(4,7,1),default=4)
    ap.add_argument('--width-scales',type=float,nargs='+',default=[.23,.32,.43])
    ap.add_argument('--background-signs',type=int,nargs='+',default=[-1,1])
    ap.add_argument('--initial-twists',type=float,nargs='+',default=[0.,.22])
    ap.add_argument('--s-nodes',type=int,default=20)
    ap.add_argument('--v-steps',type=int,default=20)
    ap.add_argument('--fine-s',type=int,default=68)
    ap.add_argument('--fine-v',type=int,default=64)
    ap.add_argument('--meridian-order',type=int,default=3)
    ap.add_argument('--angular-order',type=int,default=3)
    ap.add_argument('--potential-order',type=int,default=3)
    ap.add_argument('--coarse-evals',type=int,default=12)
    ap.add_argument('--refine-evals',type=int,default=24)
    ap.add_argument('--finalists',type=int,default=3)
    ap.add_argument('--checkpoint-file',default=os.environ.get('CODAZZI_CHECKPOINT_FILE','codazzi_half_period_checkpoints.jsonl'))
    opts=ap.parse_args()
    if (min(opts.width_scales)<=.05 or min(opts.v_steps,opts.s_nodes)<12 or
            opts.s_nodes<4*opts.angular_order+2 or opts.fine_s<opts.s_nodes or
            opts.fine_v<opts.v_steps or min(opts.coarse_evals,opts.refine_evals,opts.finalists)<1 or
            min(opts.angular_order,opts.potential_order,opts.meridian_order)<1 or
            max(abs(u) for u in opts.initial_twists)>.495 or any(abs(s)!=1 for s in opts.background_signs)):
        ap.error('Invalid torus mesh, angular bandwidth, or admissible twist')
    start=time.perf_counter_ns()
    cp=roll.ScientificCheckpoint(opts.checkpoint_file)
    try:
        row=next(q for q in roll.RECORDS if q['index']==opts.core)
        core=roll.Core(row)
        core.row_k=(-3.1425587226191007 if opts.core in (1,4) else 1.2810866161253618)
        cp.save('actual_core',dict(source_sha=roll.RETURN_SHA,source_run=46868420228,core=row,
                    recovered_direct_period=core.period,collar_data='a=sqrt(1+u^2), L=k(s), M=-1, N=0'))
        controls=[binormal_control(core,n) for n in (opts.v_steps,opts.fine_v)]
        cp.save('actual_binormal_transport_control',controls)
        if max(v['position_error'] for v in controls)>1.e-7 or controls[-1]['frame_error']>.001:
            raise ArithmeticError('Independent binormal collar position/frame calibration failed')
        ranked=[]
        progress=[]
        angles=angular_grid(opts.s_nodes)
        def make(n,b,sg):
            return Basis(n,opts.meridian_order,opts.angular_order,opts.potential_order,b,core,sg)
        def bounds(model):
            # Large tangential tilts and scalings can be explored. The
            # independent geometric diagnostics always use their actual values.
            na=model.aord
            lim=np.r_[np.array([1.05/(j**1.25) for j in range(1,na+1)]),
                     np.full(na+1,7.),np.array([1.8/(m**1.1) for m,_,_ in model.waves]),.50]
            return -lim,lim
        for b in opts.width_scales:
            for sign in opts.background_signs:
                model=make(opts.v_steps,b,sign)
                lo,hi=bounds(model)
                for twist in opts.initial_twists:
                    x0=np.zeros(model.count)
                    x0[0]=.95*b/core.d
                    x0[-1]=twist
                    target=(1.,1.,.40)
                    fun=lambda x:model.residual(x,angles,target,x0)
                    first=model.measure(x0,opts.s_nodes,False)
                    ans=least_squares(fun,x0,bounds=(lo,hi),max_nfev=opts.coarse_evals,
                              method='trf',ftol=1.e-5,xtol=1.e-6,gtol=2.e-6)
                    state=model.measure(ans.x,opts.s_nodes,False)
                    merit=(.1*row['win']['upper'])**2*state['rms_Gauss']+(
                           state['max_transverse_closing_position']/row['win']['upper']
                           +.4*state['max_transverse_closing_frame']
                           +.15*state['max_II_seam_mismatch']+.15*state['transported_longitudinal_derivative_error'])
                    rec=dict(width_scale=b,sign=sign,start_twist=twist,initial=first,coarse=state,
                             nfev=ans.nfev,initial_cost=.5*np.sum(fun(x0)**2),cost=ans.cost,
                             score=merit,coefficients=ans.x)
                    cp.save('coarse_true_core_BVP',rec)
                    progress.append({k:rec[k] for k in ('width_scale','sign','start_twist','score','cost','nfev')})
                    ranked.append((merit,b,sign,twist,ans.x))
        ranked.sort(key=lambda r:r[0])
        final=[]
        for _,b,sign,twist,pred in ranked[:opts.finalists]:
            nstep=min(opts.fine_v,max(opts.v_steps+8,opts.fine_v//2))
            model=make(nstep,b,sign)
            loc=angular_grid(min(opts.fine_s,max(opts.s_nodes+8,32)))
            lo,hi=bounds(model)
            weights=(1.6,1.2,.52)
            fun=lambda x:model.residual(x,loc,weights,pred)
            ans=least_squares(fun,pred,bounds=(lo,hi),max_nfev=opts.refine_evals,
                              method='trf',ftol=3.e-6,xtol=4.e-7,gtol=8.e-7)
            fixed=[]
            for n,ns in ((nstep,len(loc)),(opts.fine_v,opts.fine_s)):
                model1=make(n,b,sign)
                state=model1.measure(ans.x,ns,n==opts.fine_v)
                fixed.append(state)
                cp.save('fixed_coefficients_independent_grid',dict(width_scale=b,sign=sign,
                        input_twist=twist,coefficients=ans.x,state=state))
            final.append(dict(width_scale=b,sign=sign,input_twist=twist,coefficients=ans.x,
                              cost=ans.cost,nfev=ans.nfev,grids=fixed))
        result=dict(options=vars(opts),source_row=row,original_source=roll.RETURN_SHA,
              flux=-1.,transport_control=controls,coarse_attempts=len(progress),coarse_progress=progress,final=final,
              science_ns=time.perf_counter_ns()-start,
              limits='Direct scalar Gauss, Euclidean seam, transported tangent and signed curvature are measured separately. Two half-clouds need seam and immersion before they constitute any closed embedded surface.')
        print(json.dumps(roll.json_safe(result),allow_nan=False,sort_keys=True),flush=True)
    finally:
        cp.close()
        print('CODAZZI_HALF_PERIOD_EXECUTION_NS',time.perf_counter_ns()-start,flush=True)


if __name__=='__main__':
    main()
