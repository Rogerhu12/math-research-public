"""Center the measured full spherical area of both physical poses and fit a true global registration."""
import numpy as np
from scipy.linalg import solve
from scipy.spatial.transform import Rotation
from numpy.polynomial.legendre import leggauss
from r940b_the_eleven_update_source_and_spatio_temporal_cartesian_fields_on_the_full_sphere import L,reference
from r940b_integrate_the_selected_closed_mean_field_and_fit_both_derivatives_of_the_full_position import cell_rule
from r940b_round_material_boosts_and_latitude_twists_with_actual_displaced_two_jets import coordinate,boost_twist
from r940b_rigid_free_cartesian_modes_and_quadratic_acceleration_on_the_physical_B11_metric import scalar_columns
from r940c_bipolar_green_fields_and_single_pole_regular_cartesian_positions import Elliptic,frame_fields,basis
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def center(P,weight):
    w=weight/np.sum(weight);v=P.copy();boosts=[]
    for _ in range(24):
        m=w@v
        if np.linalg.norm(m)<2e-10:break
        G=np.eye(3)-(v*w[:,None]).T@v
        u=solve(G+.000000001*np.eye(3),-m,assume_a='pos');ell=np.linalg.norm(u)
        if ell==0.:break
        ep=u/ell;z=v@ep
        for scale in (1.,.5,.25,.10):
            length=min(.8,ell)*scale;c,s=np.cosh(length),np.sinh(length);den=c+z*s
            new=(v-z[:,None]*ep)/den[:,None]+((c*z+s)/den)[:,None]*ep
            if np.linalg.norm(w@new)<np.linalg.norm(m):
                v=new;boosts.append((ep,length));break
        else:break
    return boosts,np.linalg.norm(w@v),np.linalg.eigvalsh((v*w[:,None]).T@v)


class Canonical:
    @measured('B11_complete_spatial_pose_positive_area_measure_on_one_round_sphere_quadrature')
    def __init__(self,w,space,donor,k=32,degree=5):
        z,wx=leggauss(2);Y=[];D=[];th=[];ph=[];mass=[]
        for name,cuts in cell_rule():
            raw=((cuts[:-1]+cuts[1:])[:,None]+np.diff(cuts)[:,None]*z)/2
            h=abs(np.diff(cuts))[:,None]*wx/2
            t=np.repeat(raw.ravel(),k);p=np.tile((np.arange(k)+.37)*2*np.pi/k,raw.size)
            ang,ds,_=coordinate(name,t);qw=np.repeat(h.ravel(),k)*abs(ds)*np.sin(ang)*2*np.pi/k
            y=reference(w,name,t,p);base=space.basis(name,t,p)
            ambient=scalar_columns(y,donor['ambient_centres'],donor['ambient_widths'],donor['coordinate_origin'],float(donor['scale']))
            b=np.stack([np.hstack((base[i].toarray(),ambient[i])) for i in (1,2)],axis=1)
            t2=y[:,1:3].copy();t2[:,0]/=ds[:,None];b[:,0]/=ds[:,None]
            Y.append(t2);D.append(b);th.extend(ang);ph.extend(p);mass.extend(qw)
        self.Y=np.vstack(Y);self.cols=np.vstack(D);self.theta=np.array(th);self.p=np.array(ph);self.mass=np.array(mass)
        self.degree=degree;self.rc=None;self.cache={}
    @measured('B11_elliptic_poles_of_the_actual_induced_metric_and_true_area_conformal_center')
    def uniform(self,q):
        key=q.tobytes()
        if key in self.cache:return self.cache[key]
        t=self.Y+self.cols@q;g=t@t.swapaxes(1,2);el=Elliptic(self.theta,self.p,g,self.mass,self.degree)
        unit=np.zeros(el.B.shape[1]);unit[0]=1.;s=el.solve(unit);Y=el.angular(s)
        m=np.sqrt(np.linalg.det(g))/np.sin(self.theta)*self.mass
        boosts,err,moment=center(Y,m);r=dict(f=s['f'],v=s['v'],boosts=boosts,unit=unit)
        diag=dict(total_area=float(m.sum()),unprojected_conjugate_error=s['closure'],finite_area_centre_error=err,
                  centred_covariance_eigenvalues=moment,boosts=len(boosts),gauge_certified=False)
        self.cache[key]=(r,diag);return r,diag
    def mapped(self,P,S,r):
        y=frame_fields(P,S,r['unit'],r['f'],r['v'])
        for unit,rapid in r['boosts']:y=boost_twist(y,unit,[rapid,0.,0.],[0.,0.,0.])
        return y
    @measured('B11_positive_material_map_fit_to_both_centered_physical_charts_and_complete_source_label')
    def register(self,problem,nodes,angle,which,limit):
        S,_=basis(problem.P,self.degree);rr,base=self.uniform(nodes[0]);v0=self.mapped(problem.P,S,rr)[:,0]
        rates=[np.zeros((len(problem.axes),6))];diag=[];v=problem.value
        for j in range(1,len(nodes)):
            rf,info=self.uniform(nodes[j]);y=self.mapped(problem.P,S,rf)
            Q=Rotation.from_rotvec(which*angle*j/(len(nodes)-1)).as_matrix()
            dest=v0@Q.T-y[:,0];J=np.einsum('nid,nik->ndk',y[:,1:3],v)
            A=J.reshape(-1,J.shape[-1]);G=A.T@A
            d=solve(G+np.diag(.0001*np.maximum(1.,np.diag(G))),A.T@dest.ravel(),assume_a='pos')
            c=d.reshape(-1,6);c*=min(1.,limit/max(1e-9,abs(c).sum(axis=0).max()))
            rates.append(c)
            diag.append(info|dict(relative_chart_initial_rms=float(np.sqrt(np.mean(dest**2))),
                       finite_tangent_rms=float(np.sqrt(np.mean((dest-(A@c.ravel()).reshape(dest.shape))**2)))))
        return np.stack(rates),dict(initial=base,phases=diag,material_axis=which,round_rotation=angle)
