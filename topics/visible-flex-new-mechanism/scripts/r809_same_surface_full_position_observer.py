"""R809. Full fixed-material finite residual and whole-shell observations of one C2 development."""
import numpy as np
from r703_material_geometry_observer import cones,barrier
from r761_unrestricted_frame_and_solid import cap_fields,projected_geodesic_rows
from r773_finite_height_physical_rows import rigid_and_shell


def indexed(count,want):
    return np.unique(np.rint(np.linspace(0,count-1,min(want,count))).astype(int))


def quadrature(r):
    r=np.asarray(r);h=np.diff(r)
    return np.r_[h[0],h[:-1]+h[1:],h[-1]]/2


def rigid(r,phi,theta,C,spin):
    P,T,_=cap_fields(phi+spin,theta)
    return (C+r*P,P,T,np.zeros_like(P),T/r,-P/r)


def attach_caps(six,phi,data,C,spin):
    la,rb=data['mat']['r'][[0,-1]];theta=data['theta']
    inner=rigid(la,phi,theta,C,spin);outer=rigid(rb,phi,0.,np.zeros(3),0.)
    return tuple(np.concatenate((v[None],z,w[None])) for v,z,w in zip(inner,six,outer,strict=True))


def local_components(six,E,theta):
    P,T=six[1:3];dot=lambda a,b:np.sum(a*b,axis=-1)
    e=E[:,None]
    a=dot(P,P)/e-1.;b=dot(P,T)/np.sqrt(e);c=dot(T,T)-1.
    ps,forms=cones(six,theta)
    if not all(np.isfinite(v).all() for v in (*forms,*ps)):
        raise FloatingPointError('Singular developed physical fundamental forms.')
    return a,b,c,ps


class Reading:
    def __init__(self,source,field,work_indices,independent_indices,angles,options):
        self.source,self.field=source,field;self.indices=(work_indices,independent_indices)
        self.angles=angles;self.opt=options

    def rows(self,state,level,full):
        src=self.source;ii=self.indices[level]
        r=src['ordinary_r'][ii];E=src['ordinary_E'][ii]
        phi=2*np.pi*np.arange(self.angles[level])/self.angles[level]
        actual=state['sewn'].read(r,phi)
        six=actual['six'];theta=src['theta'];C=state['cap_center']
        a,b,c,ps=local_components(six,E,theta)
        weight=np.sqrt(quadrature(r)*r*np.sqrt(E));weight/=np.linalg.norm(weight)
        pw=weight[:,None]/np.sqrt(len(phi))
        residual=[(pw*v).ravel() for v in (a,np.sqrt(2.)*b,c)]
        residual.extend((self.opt['shape_weight']*pw*barrier((.13 if k<4 else .23)-v,.003)).ravel()
                        for k,v in enumerate(ps))
        # The structural equations live at genuine auxiliary angle, independent
        # of the inverse material labels of the position rows above.
        st=state['st'];cr=self.field.r
        wi=np.sqrt(quadrature(cr)*cr*self.field.m);wi/=np.linalg.norm(wi);wi=wi[:,None]/np.sqrt(len(self.field.psi))
        scale=self.opt['structure_weight'];residual.extend(((scale*wi*cr[:,None]*st['G']).ravel(),
                           (scale*wi*st['H']).ravel(),(wi*barrier(.12-st['J'],.006)).ravel()))
        jump=np.fft.ifft(state['core'].jump*len(self.field.psi),axis=0).real
        coeff=self.opt['pose_weight']*np.array([1.,5.,5.,5.])
        residual.append((jump*coeff/np.sqrt(len(jump))).ravel())
        # Pay actual nonrigid seam jets. Even if corrected in the declared
        # final surface they are not zero in the uncorrected radial primitive.
        for wd,arr in ((state['core'].iw,state['core'].left),(state['core'].ow,state['core'].right)):
            for k,z in enumerate(arr,1):
                val=np.fft.ifft(len(jump)*z,axis=0).real
                residual.append((self.opt['seam_weight']*wd**k*val*coeff/np.sqrt(len(jump))).ravel())
        residual.append(np.asarray([self.opt['pose_weight']*state['cap_spin']]))
        y=np.concatenate(residual)
        if not np.isfinite(y).all():
            raise FloatingPointError('Nonfinite full physical or structural residual.')
        if not full:
            return y,None
        pieces=src['caps'](theta,C)
        fullsix=attach_caps(six,phi,src,C,state['cap_spin'])
        tr=np.r_[src['mat']['r'][0],r,src['mat']['r'][-1]]
        e=np.r_[1.,E,1.]
        g=rigid_and_shell(tr,phi,fullsix,np.asarray([theta]),dict(E=e,center=C,source_z_quadrature_error_bound=src['zerr']),pieces)
        _,length=projected_geodesic_rows(src['physical_length']-src['zerr'],C,16,16,1.,theta)
        # In this finite input the whole retained cap is the actual old profile
        # rigidly translated and material-rotated; it is untouched inside the seam.
        seam=[]
        for idx,side,pp in ((0,0,(np.eye(3),state['pose'][1:],state['pose'][0])),
                            (-1,1,(np.eye(3),np.zeros(3),0.))):
            ring=src['edges'][side]
            old,_=ring.read(phi+pp[2]);target=old[:,0].copy()
            target[0]+=pp[1];radius=ring.r
            for k,div in ((2,radius),(4,radius),(5,radius**2)):
                target[k]/=div
            seam.append([float(np.max(np.linalg.norm(v[idx]-w,axis=-1))) for v,w in zip(six,target,strict=True)])
        ia,ja=np.unravel_index(st['J'].argmin(),st['J'].shape)
        il=int(np.argmin(actual['estimated_all_angle_J_lower']))
        g.update(auxiliary_frame_J_attainer_r_psi=[float(cr[ia]),float(self.field.psi[ja])],
                 literal_J_lower_attainer_r=float(r[il]),rms_plus_shape=float(np.linalg.norm(y)),ordinary_relative_Gram_components=
                 [float(abs(v).max()) for v in (a,b,c)],actual_rim_six=seam,
                 actual_primary_cap_twist=float(state['cap_spin']),angular_norm_bound_max=float(abs(c).max()),
                 true_cap_normalized_metric_upper=[dict(side=s.get('side'),bound=s.get('normalized_metric_operator_upper')) for s in pieces],
                 registered_entire_deep_physical_pass=all(s.get('full_deep_physical_pass',False) for s in pieces),
                 true_pose_length_margin_estimate=float(length-src['zerr']),actual_true_seam_six=seam,
                 auxiliary_frame_J_min=float(st['J'].min()),literal_material_J_min_estimate=float(actual['estimated_all_angle_J_lower'].min()),
                 actual_whole_angle_raw_pose_difference=np.max(abs(jump),axis=0).tolist(),
                 G_H_peaks=[float(abs(st[k]).max()) for k in ('G','H')],center=C.tolist(),theta=float(theta),
                 radius_count=len(r),angles=len(phi),fully_continuous_global_certificate=False)
        return y,g
