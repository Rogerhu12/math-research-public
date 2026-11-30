"""Physical sphere shear columns and jointly compatible finite material and Cartesian motions."""
import numpy as np
from scipy.linalg import solve
from r940b_round_material_boosts_and_latitude_twists_with_actual_displaced_two_jets import material,transform_columns,transformed
from r940b_rigid_free_cartesian_modes_and_quadratic_acceleration_on_the_physical_B11_metric import pack,sites
from r940b_recover_the_two_frame_proposals_with_exact_material_anchors_and_spatial_polar_correction import at_fraction
from r940b_leave_the_stationary_physical_metric_along_a_full_time_quadratic_spatial_path import geometry,label
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def six_hessian(y):return y[:,[3,4,4,5]].reshape(-1,2,2,3)


def axes():
    v=np.array([[1,0,0],[0,1,0],[0,0,1],[1,1,1],[1,-1,1],[1,1,-1],[-1,1,1],[0,1,1]],dtype=float)
    return v/np.linalg.norm(v,axis=1)[:,None]


class Coupled:
    @measured('B11_all_material_velocity_columns_and_true_nonrigid_spatial_coordinates_for_the_same_closed_body')
    def __init__(self,grid,indices,donor,space):
        self.a=grid;self.origin=grid.Y;self.L=grid.L;self.axes=axes()
        self.P=material(grid.g.names[indices],grid.g.material[indices])
        S=self.P[:,1:3];h=S@S.swapaxes(1,2);U=np.linalg.solve(h,S)
        C=transform_columns(self.P,self.axes)
        self.value=np.einsum('nid,ndm->nim',U,C[:,0])
        sub=C[:,1:3]-np.einsum('nkid,nkm->nidm',six_hessian(self.P),self.value)
        self.first=np.einsum('nkd,nidm->nikm',U,sub)
        self.nmap=self.value.shape[-1]
        # Whole Cartesian columns use the existing physical Gaussian basis, with no change of the reference g.
        self.indices=space.count+4+np.linspace(0,len(donor['ambient_centres'])-1,14,dtype=int)
        self.spatial=np.stack(grid.B[1:3],axis=1)[:,:,self.indices]
    @measured('B11_full_sphere_trace_free_registered_metric_and_actual_position_joint_system')
    def solve(self,nodes,amplification,target,trust,pure):
        rates=[np.zeros((len(self.axes),6))];positions=[nodes[0].copy()]
        for j in range(1,len(nodes)):
            q=nodes[j]*amplification;y=self.a.Y+self.a.delta(q);T=y[:,1:3];B=self.L@T
            first=np.einsum('nkid,nkm->nidm',six_hessian(y),self.value)+np.einsum('nkd,nikm->nidm',T,self.first)
            if not pure:
                cols=np.einsum('nil,jd->nidlj',self.spatial,np.eye(3)).reshape(len(y),2,3,-1)
                first=np.concatenate((first,cols),axis=-1)
            dz=np.einsum('nij,njdk->nidk',self.L,first)
            J=np.einsum('nidk,njd->nijk',dz,B);J=J+J.swapaxes(1,2)
            h=B@B.swapaxes(1,2);err=h-np.eye(2)
            Z=np.stack((J[:,0,0]-J[:,1,1],2*J[:,0,1],target*(J[:,0,0]+J[:,1,1])),axis=1)
            r=np.stack((err[:,0,0]-err[:,1,1],2*err[:,0,1],target*(err[:,0,0]+err[:,1,1])),axis=1)
            m=np.max(abs(np.linalg.eigvalsh(err)),axis=1);w=.12+(m/max(1.e-8,m.max()))**3
            Jw=(Z*np.sqrt(w[:,None,None])).reshape(-1,Z.shape[-1]);rhs=(r*np.sqrt(w[:,None])).ravel()
            hess=Jw.T@Jw;reg=.0015*np.maximum(np.diag(hess),.05)
            d=solve(hess+np.diag(reg),-Jw.T@rhs,assume_a='pos')
            a=d[:self.nmap].reshape(-1,6)
            scale=min(1.,trust/max(abs(a).sum(axis=0).max(),1.e-12))
            a=a*scale
            if not pure:
                xyz=d[self.nmap:].reshape(-1,3)*scale
                xyz*=min(1.,.025*self.a.D/max(1.e-12,np.linalg.norm(xyz,axis=1).max()))
                q=q.copy();q[self.indices]+=xyz
            rates.append(a);positions.append(q)
        return np.stack(positions),np.stack(rates)


@measured('B11_true_registered_material_labels_both_orthogonal_components_and_current_shape_curvature')
def replay(actual,a,raw_points,nodes,rates,old_contacts,D,count,full):
    g=a.g;all_labels=a.ids;inds=np.arange(len(all_labels));zero=a.Y[:,0]
    ref=sites(g,670) if full else np.linspace(0,len(all_labels)-1,min(len(all_labels),420),dtype=int)
    worst=0.;worstk=0.;ball=None;low=0.;up=0.;records=[];Jmin=np.inf
    for s in np.linspace(0,1,count):
        q=at_fraction(nodes,s);c=at_fraction(rates,s);raw=a.Y+a.delta(q)
        mapped=transformed(raw_points,axes(),c)
        if np.any(c):
            z=np.vstack([actual.at(mapped[i:i+384],q) for i in range(0,len(raw),384)])
        else:z=raw
        original_sphere=raw_points[:,1:3]
        moved_sphere=mapped[:,1:3];J=np.linalg.norm(np.cross(moved_sphere[:,0],moved_sphere[:,1]),axis=1)/np.linalg.norm(np.cross(original_sphere[:,0],original_sphere[:,1]),axis=1)
        Jmin=min(Jmin,float(J.min()))
        e,K,_,_,_=spectra(z,a.h);ee=np.max(abs(e),axis=1);kk=np.max(abs(K),axis=1)*(.1*D)
        k=int(np.argmax(ee));m=int(np.argmax(kk))
        reg=registration(zero[ref],z[ref,0],22 if full else 10) if s else dict(lower=0.,finite_upper=0.)
        row=dict(t=s,eta=float(ee[k]),curvature=float(kk[m]),material_metric_peak=label(g,int(all_labels[k])),
                 material_curvature_peak=label(g,int(all_labels[m])),lower=reg['lower'],finite_upper=reg['finite_upper'])
        low=max(low,row['lower']);up=max(up,row['finite_upper']);worst=max(worst,row['eta']);worstk=max(worstk,row['curvature'])
        if full:
            # The re-registration cannot erase the original physical 104-angle bad labels. Both clouds are read.
            pp,pr=geometry(g,raw,D);qq,pr2=geometry(g,z,D)
            e0,k0,_,_,normal=spectra(raw,a.h);worstk=max(worstk,float(np.max(abs(k0)))*.1*D)
            ob=[]
            for branch,i,l,sign in old_contacts:
                v=raw[l,0]-raw[i,0];de=2*sign*(.1*D)*(g.orientation[i]*normal[i])@v-v@v
                ob.append(dict(branch=branch,sign=sign,source=label(g,i),target=label(g,l),defect=float(de)))
            cur=max([pp['defect'],qq['defect']]+[x['defect'] for x in ob])
            ball=cur if ball is None else max(ball,cur)
            row.update(raw_pair=pp,registered_pair=qq,previous_physical_contacts=ob)
        records.append(row)
    if not np.isfinite([worst,worstk,low,up,Jmin]).all():raise ValueError('nonfinite registered motion')
    return dict(eta=worst,curvature=worstk,ball=ball,lower=low,finite_upper=up,sampled_ratio=low/D,D=D,
                smallest_sampled_sphere_J=Jmin,phases=records,full_material_sphere_verified=False)
