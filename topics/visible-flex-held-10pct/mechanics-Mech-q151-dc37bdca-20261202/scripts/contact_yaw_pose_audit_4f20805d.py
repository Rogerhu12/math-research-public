"""Five admissible pose variations of saved q151 held states, with physical upper yaw fixed.

No equilibration. Coordinates are translations at the upper centroid (mm) and
two tilt angles times --lever (mm). Gradients are potential derivatives.
"""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.spatial.transform import Rotation

from contact_cycle_4f20805d import left_jacobian
from contact_readback_4f20805d import model_class
from contact_waist_4f20805d import Contact, SIGNS, skin
from phase_enrichment_4f20805d import phase_angles
from q151_ritz import D


def digest(path):
    with Path(path).open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def rz(a):
    return Rotation.from_rotvec([0.,0.,a]).as_matrix()


def skew(a):
    x,y,z=a
    return np.array([[0.,-z,y],[z,0.,-x],[-y,x,0.]])


def correlation(T,H):
    # Sum conj(p_x+i p_y) * ((TY)_x+i(TY)_y), reference p centered.
    return complex(H[0]@T[0]+H[1]@T[1], H[0]@T[1]-H[1]@T[0])


def translation_matrix(cp,x,Q,shift,d,k):
    """Exact fixed-quadrature Hessian of sphere penalty under translation."""
    centers=cp.rest_centers.copy()
    centers[:,1]+=SIGNS*d
    F=np.zeros(3)
    H=np.zeros((3,3))
    energy=0.
    active=0
    mindist=np.inf
    for band in cp.bands:
        i,j=band.candidates(x,(centers-shift)@Q,cp.radius,cp.shell.h)
        if not len(i):
            continue
        z=x[:band.nbase].reshape(band.coeff_shape)
        jets=[]
        for kjet,(a,b) in enumerate(((0,0),(1,0),(0,1))):
            m=band.B[a][i]*band.H[b][j,:,None]
            jets.append(band.ref[kjet,i,j]+np.einsum('amk,mkc->ac',m,z,optimize=True)
                        +band.extra[kjet][i,j]@x[band.nbase:])
        P=skin(jets,band.sign[i,j],cp.shell.h)[0]@Q.T+shift
        for center in centers:
            vec=P-center
            r=np.linalg.norm(vec,axis=1)
            g=cp.radius-r
            mindist=min(mindist,float(np.min(abs(g))))
            use=g>0
            if not np.any(use):
                continue
            if np.any(r[use]<=1.e-12):
                raise ValueError('degenerate sphere normal')
            w=k*band.weights[i[use],j[use]]
            n=vec[use]/r[use,None]
            gap=g[use]
            ratio=gap/r[use]
            F-=np.einsum('i,ij->j',w*gap,n)
            H+=np.einsum('i,ij,ik->jk',w*(1+ratio),n,n)-np.eye(3)*(w@ratio)
            energy+=.5*float(w@(gap*gap))
            active+=int(use.sum())
    return energy,F,H,active,(mindist if np.isfinite(mindist) else None)


class HeldPose:
    def __init__(self,sh,cp,p,x,d,angle,lever):
        self.sh,self.cp,self.p,self.x,self.d,self.angle,self.lever=sh,cp,p,x,d,angle,lever
        self.R=rz(angle)
        g=sh.grid
        Y=sh.jets(x)[0]
        w=[]
        ref=[]
        rows=[]
        for side in (1,-1):
            support=(g.d<=.1*D)&(g.side==side)
            wp=sh.weights*support[:,None]
            wp=wp/wp.sum()
            w.append(wp)
            ref.append(g.y0[0]-np.einsum('ru,ruc->c',wp,g.y0[0]))
            rows.append(sh.frame(support[:,None]))
        self.center=np.einsum('ru,ruc->c',w[0],Y)
        self.U0,self.G0=sh.energy_gradient(x)
        def moments(field):
            return np.array([np.einsum('ru,ruc,rud->cd',a,b,field,optimize=True) for a,b in zip(w,ref)])
        self.H=moments(Y)
        self.sync=p['end']=='sync'
        self.v=np.zeros_like(x)
        self.V=np.zeros_like(self.H)
        if self.sync:
            # One deterministic body displacement, top six frame rows zero.
            # Normalize to unit bottom projected-angle rate at the stored pose.
            A,lo=rows[0],rows[1][-1]
            v=lo-A.T@np.linalg.lstsq(A.T,lo,rcond=None)[0]
            denom=lo@v
            if denom<1.e-20:
                raise ValueError('lower yaw unavailable in upper-frame nullspace')
            self.v=v*(correlation(np.eye(3),self.H[1]).real/denom)
            self.V=moments(sh.basis.apply(self.v)[0])
        self.finger=.5*p['finger_stiffness']*float(d@d) if p['gap']=='compliant' else 0.

    def map(self,z):
        r=np.r_[z[3:]/self.lever,0.]
        T=Rotation.from_rotvec(r).as_matrix()
        b=np.array([correlation(T,H) for H in self.H])
        c=np.array([correlation(T,V) for V in self.V])
        a=0.
        if self.sync:
            for _ in range(8):
                h=b+a*c
                f=(h[1]*h[0].conjugate()).imag
                if abs(f)<=3.e-14*abs(h[0]*h[1]):
                    break
                slope=(c[1]*h[0].conjugate()+h[1]*c[0].conjugate()).imag
                if abs(slope)<1.e-13*abs(h[0]*h[1]):
                    raise ValueError('singular lower yaw compensation')
                a-=f/slope
        h=b+a*c
        if abs(h[0])<1.e-12 or self.sync and (abs(h[1])<1.e-12 or
                (h[1]/h[0]).real<=0 or abs(np.angle(h[1]/h[0]))>1.e-10):
            raise ValueError('singular or improper projected mean yaw')
        S=rz(self.angle-np.angle(h[0]))
        Q=S@T
        shift=self.R@self.center+z[:3]-Q@self.center
        axes=left_jacobian(r)[:,:2]
        count=2 if self.sync else 1
        angles=np.array([[np.imag(correlation(skew(v)@T,self.H[i]+a*self.V[i])/h[i])
                          for v in axes.T] for i in range(count)])
        da=np.zeros(2)
        if self.sync:
            phia=np.imag(c/h)
            if abs(phia[1]-phia[0])<1.e-12:
                raise ValueError('degenerate bottom phase coordinate')
            da=-(angles[1]-angles[0])/(phia[1]-phia[0])
        du=angles[0]+np.imag(c[0]/h[0])*da
        omega=S@axes-np.outer([0.,0.,1.],du)
        return a,Q,shift,omega,da,h

    def evaluate(self,z):
        a,Q,shift,omega,da,h=self.map(z)
        x=self.x+a*self.v
        U,gx=(self.U0,self.G0) if a==0. else self.sh.energy_gradient(x)
        contact,gc,_,_,stats=self.cp.value(x,self.angle,self.d,self.p['penalty'],Q@self.R.T,shift)
        F=np.asarray(stats['pose_force_N'])
        M=np.asarray(stats['pose_moment_Nmm'])-np.cross(Q@self.center,F)
        tilt=M@omega+(gx+gc)@self.v*da
        G=np.r_[F,tilt/self.lever]
        return U+contact+self.finger,G,dict(contact_Nmm=contact,force_N=F.tolist(),
            moment_at_upper_centroid_Nmm=M.tolist(),tilt_derivative_Nmm=tilt.tolist(),
            normalization_angular_rate_axes=omega.T.tolist(),compensation_da_dtilt=da.tolist(),
            lower_yaw_shape_coordinate=a,upper_yaw_error_rad=float(np.angle(
                np.exp(-1j*self.angle)*correlation(Q,self.H[0]+a*self.V[0]))),
            lower_relative_yaw_rad=float(np.angle(h[1]/h[0])) if self.sync else None)

    def audit(self,step,curvature):
        zero=np.zeros(5)
        u,g,info=self.evaluate(zero)
        a,Q,shift,_,_,_=self.map(zero)
        cp,F,H,count,edge=translation_matrix(self.cp,self.x+a*self.v,Q,shift,self.d,self.p['penalty'])
        val,vec=np.linalg.eigh(H)
        info.update(total_J=u/1000,scaled_gradient_N=g.tolist(),active_nodes=count,
            candidate_min_abs_gap_mm=edge,analytic_translation_H_N_per_mm=H.tolist(),
            translation_eigenvalues_N_per_mm=val.tolist(),least_translation_axis=vec[:,0].tolist(),
            duplicate_contact_energy_abs_Nmm=abs(cp-info['contact_Nmm']),
            duplicate_contact_force_error_N=float(np.linalg.norm(F-g[:3])))
        if not curvature:
            return info
        hs=[]
        checks=[]
        for ds in (step,step/2):
            cols=[]
            slopes=[]
            for direction in np.eye(5):
                up,gp,_=self.evaluate(ds*direction)
                um,gm,_=self.evaluate(-ds*direction)
                cols.append((gp-gm)/(2*ds))
                slopes.append((up-um)/(2*ds))
            A=np.asarray(cols).T
            sym=(A+A.T)/2
            hs.append(sym)
            checks.append(dict(step_mm=ds,gradient_fd_error_inf_N=float(np.max(abs(g-slopes))),
                H_skew_inf_N_per_mm=float(np.max(abs(A-A.T))),
                analytic_translation_error_inf_N_per_mm=float(np.max(abs(H-sym[:3,:3])))))
        lam,V=np.linalg.eigh(hs[1])
        v=V[:,0]
        errs=float(np.linalg.norm((hs[1]-hs[0])@v))
        paired=[]
        for ds in (step,step/2):
            up=self.evaluate(ds*v)[0]
            um=self.evaluate(-ds*v)[0]
            paired.append((up+um-2*u)/ds**2)
        tol=max(2.e-5,5*errs,5*abs(lam[0]-paired[-1]))
        info.update(five_pose_H_N_per_mm=hs[1].tolist(),five_eigenvalues_N_per_mm=lam.tolist(),
            five_least_direction=v.tolist(),halfstep_eigendirection_discrepancy_N_per_mm=errs,
            paired_energy_curvatures_N_per_mm=paired,numeric_tolerance_N_per_mm=tol,
            negative_on_admissible_trial=bool(lam[0]<-tol),verification=checks)
        return info


def indices(option,rows):
    if option=='all':
        return list(range(len(rows)))
    if option=='none':
        return []
    if option=='critical':
        picked={0,len(rows)-1,int(np.argmax([r['total_potential_J'] for r in rows])),
                int(np.argmax([abs(r['drive_torque_Nm']) for r in rows]))}
        for deg in (45.,90.,135.,180.,270.,360.):
            matches=[i for i,r in enumerate(rows) if np.isclose(r['theta_deg'],deg,rtol=0,atol=1.e-8)]
            picked.update(matches)
        return sorted(picked)
    ids=sorted(set(map(int,option.split(','))))
    if not ids or ids[0]<0 or ids[-1]>=len(rows):
        raise ValueError('state index outside saved prefix')
    return ids


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cycle',type=Path,required=True)
    p.add_argument('--states',type=Path,required=True)
    p.add_argument('--cache',required=True)
    p.add_argument('--grid-dir')
    p.add_argument('--frozen-free-shell',type=Path)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--indices',default='all')
    p.add_argument('--curvature-indices',default='critical')
    p.add_argument('--contact-radial',type=int)
    p.add_argument('--contact-angular',type=int)
    p.add_argument('--step-mm',type=float,default=.02)
    p.add_argument('--lever-mm',type=float,default=30.)
    args=p.parse_args()
    if min(args.step_mm,args.lever_mm)<=0:
        p.error('positive finite difference step and angular length scale required')
    data=json.loads(args.cycle.read_text())
    par=data['parameters']
    rows=data['states']
    here=Path(__file__).resolve().parent
    Shell,model=model_class(data,here,args.frozen_free_shell)
    sh=Shell(args.cache,par['nr'],par['nt'],par['K'],par['M'],par['h'],
             angles=phase_angles(par.get('family_step_deg',15.)),grid_dir=args.grid_dir)
    if sh.size!=data['n_shell_dofs'] or ('raw_angles_deg' in data and list(sh.angles)!=data['raw_angles_deg']):
        raise ValueError('saved phase basis differs from the native reader')
    nr=args.contact_radial or par['contact_radial']
    nu=args.contact_angular or par['contact_angular']
    cp=Contact(sh,nr,nu,par['radius'])
    if not np.allclose(cp.rest_centers,data['rest_centers_mm'],rtol=0,atol=1.e-10):
        raise ValueError('saved sphere centers and sampled reference geometry differ')
    src=[Path(__file__),here/'contact_cycle_4f20805d.py',here/'contact_waist_4f20805d.py',
         here/'contact_readback_4f20805d.py',here/'phase_enrichment_4f20805d.py']
    out=dict(cycle_sha256=digest(args.cycle),states_sha256=digest(args.states),
             replay_source_sha256={f.name:digest(f) for f in src},producer_source_sha256=data['model_source_sha256'],
             native_shell_sha256=model,parameters=par,contact_radial_panels=nr,contact_angular_nodes=nu,
             lever_mm=args.lever_mm,step_mm=args.step_mm,
             pose_coordinates='upper centroid laboratory translations plus two body tilts times lever; laboratory projected material yaw held',
             scope='admissible restricted trials at fixed finger travel; full coupled stability requires shape/finger relaxation',
             states=[])
    selected=indices(args.indices,rows)
    expensive=set(indices(args.curvature_indices,rows))
    args.out.parent.mkdir(parents=True,exist_ok=True)
    with np.load(args.states,allow_pickle=False) as z:
        if 'metadata' in z:
            meta=json.loads(z['metadata'].item())
            if meta['model_source_sha256']!=data['model_source_sha256'] or meta['parameters']!=par:
                raise ValueError('archive and JSON provenance differ')
        if (z['x'].shape!=(len(rows),sh.size) or z['d'].shape!=(len(rows),2) or
                not np.allclose(z['theta_deg'],[r['theta_deg'] for r in rows],rtol=0,atol=1.e-9)):
            raise ValueError('saved coefficient shapes or angle sequence differ')
        X,Df=z['x'],z['d']
        for i in selected:
            row=rows[i]
            trial=HeldPose(sh,cp,par,X[i],Df[i],np.deg2rad(row['theta_deg']),args.lever_mm)
            result=trial.audit(args.step_mm,i in expensive)
            out['states'].append(dict(index=i,direction=row['direction'],theta_deg=row['theta_deg'],
                    native_total_J=row['total_potential_J'],**result))
            temp=args.out.with_suffix(args.out.suffix+'.tmp')
            temp.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
            temp.replace(args.out)
            print(i,row['theta_deg'],result['scaled_gradient_N'],result['translation_eigenvalues_N_per_mm'][0],flush=True)


if __name__=='__main__':
    main()
