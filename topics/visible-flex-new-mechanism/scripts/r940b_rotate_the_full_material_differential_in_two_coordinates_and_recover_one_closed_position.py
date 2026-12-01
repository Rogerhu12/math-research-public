"""Full two-material-coordinate SO(3) fields and a Galerkin exact-part reconstruction on the physical B11 sphere."""
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from scipy.spatial.transform import Rotation
from r940b_the_eleven_update_source_and_spatio_temporal_cartesian_fields_on_the_full_sphere import (
    Fields,T,L,meridian,reference)
from r940b_rigid_free_cartesian_modes_and_quadratic_acceleration_on_the_physical_B11_metric import scalar_columns
from r940b_positive_time_frames_on_actual_nonaffine_keyframes_with_material_chords import to_matrix,sqrt_matrix
from r940_joint_endpoint_design_and_squared_chord_growth import design
from r940_sparse_five_material_label_chords_for_two_changing_endpoints import five_material_chord
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def round_data(name,t,p):
    r,r1,r2=meridian(name,t)
    if name=='upper-disk':r,r1,r2=T+1.13-1.13*r,-1.13*r1,-1.13*r2
    else:r,r1,r2=T*r,T*r1,T*r2
    scale=np.pi/(T+1.13);return scale*r,scale*r1,scale*r2


def spin_basis(t,p):
    s,c=np.sin(t),np.cos(t);co,si=np.cos(p),np.sin(p)
    n=np.stack((s*co,s*si,c),axis=1);e=np.stack((c*co,c*si,-s),axis=1);b=np.stack((-si,co,np.zeros_like(t)),axis=1)
    one=np.ones(len(n));zero=np.zeros(len(n));out=[(one,zero,zero)]
    for j in range(3):out.append((n[:,j],e[:,j],b[:,j]))
    for j,k in ((0,1),(1,2),(0,2),(0,0),(2,2)):
        out.append((n[:,j]*n[:,k],e[:,j]*n[:,k]+n[:,j]*e[:,k],b[:,j]*n[:,k]+n[:,j]*b[:,k]))
    for a in ((.8,.4,.5),(-.7,.3,.6),(.1,-.95,.3),(.55,.1,-.82),(-.6,-.6,-.52),(.15,.82,-.55)):
        u=np.array(a)/np.linalg.norm(a);rate=4.;v=np.exp(rate*(n@u-1))
        out.append((v,rate*v*(e@u),rate*v*(b@u)))
    return np.stack(out,axis=-1).transpose(1,0,2)


def push_omega(omega,v):
    # Left-trivialized differential of exp([omega]); input may vary by point.
    size=np.linalg.norm(omega,axis=1);s2=size*size
    a=np.full_like(size,.5);b=np.full_like(size,1/6);use=size>1.e-4
    a[use]=2*(np.sin(size[use]/2)/size[use])**2
    b[use]=(1.-np.sin(size[use])/size[use])/s2[use]
    a[~use]-=s2[~use]/24;b[~use]-=s2[~use]/120
    z=np.cross(omega,v);return v+a[:,None]*z+b[:,None]*np.cross(omega,z)


class Projection:
    @measured('B11_actual_material_round_connection_and_all_scalar_gradient_columns_for_the_rotated_one_form')
    def __init__(self,w,d,radial=11,azimuths=33):
        f=Fields();xg,wg=np.polynomial.legendre.leggauss(radial);rows=[];weights=[];allB=[];rot=[];old=[];lap0=[];lapB=[]
        for name,left,right in (('lower-flat',0.,.32),('lower',0.,1.),('tube',0.,L),('upper',0.,1.),('upper-flat',1.13,1.16),('upper-disk',0.,1.13)):
            r=(left+right)/2+(right-left)*xg/2
            t,p=np.meshgrid(r,2*np.pi*(np.arange(azimuths)+.349)/azimuths,indexing='ij');t=t.ravel();p=p.ravel()
            a,at,att=round_data(name,t,p);sa=np.sin(a)
            if np.min(sa)<=0 or np.min(abs(at))<1.e-9:raise ArithmeticError('unresolved regular round material area cell')
            y=reference(w,name,t,p)
            physical=scalar_columns(y,d['ambient_centres'],d['ambient_widths'],d['coordinate_origin'],float(d['scale']))
            base=[np.hstack((b.toarray(),c)) for b,c in zip(f.basis(name,t,p),physical,strict=True)]
            allB.append([base[0],base[1]/at[:,None],base[2]/sa[:,None]])
            drift=np.cos(a)/(sa*at)-att/at**3
            lap0.append(y[:,3]/at[:,None]**2+drift[:,None]*y[:,1]+y[:,5]/sa[:,None]**2)
            lapB.append(base[3]/at[:,None]**2+drift[:,None]*base[1]+base[5]/sa[:,None]**2)
            old.append(y[:,0]);rows.append(np.stack((y[:,1]/at[:,None],y[:,2]/sa[:,None]),axis=1))
            weights.append(np.repeat(wg*(right-left)/2,azimuths)*abs(at)*sa*2*np.pi/azimuths)
            rot.append(spin_basis(a,p))
        self.lapX=np.concatenate(lap0);self.lapB=np.concatenate(lapB)
        self.X=np.concatenate(old);self.T=np.concatenate(rows);self.w=np.concatenate(weights);self.w/=self.w.sum()
        self.B0,self.B1,self.B2=(np.concatenate(v) for v in zip(*allB,strict=True));self.U=np.stack((self.B1,self.B2),axis=1)
        self.H,self.H1,self.H2=np.concatenate(rot).transpose(1,0,2);self.r=self.H.shape[1]
        M=np.einsum('n,nik,nis->ks',self.w,self.U,self.U,optimize=True)
        gauge=self.w@self.B0;M+=np.outer(gauge,gauge)+2.e-9*np.eye(M.shape[0])
        self.factor=cho_factor(M);self.fit=cho_factor((self.H*self.w[:,None]).T@self.H+1.e-8*np.eye(self.r))
        self.source_quadrature=dict(n=len(self.w),radial_per_complete_patch=radial,azimuths=azimuths,pieces=6,
                                    finite_regularized_Galerkin_projection=True,continuous_error_verified=False)

    def recover(self,T):
        tail=T.shape[3:];w=self.w.reshape(-1,1,1,*([1]*len(tail)))
        rhs=np.einsum('nik,nicj->kcj',self.U,(T*w).reshape(len(self.w),2,3,-1),optimize=True)
        x=cho_solve(self.factor,rhs.reshape(len(rhs),-1))
        return x.reshape(len(rhs),3,*tail)

    def position(self,node,S):
        return (self.X+self.B0@node)@S,(self.T+self.U@node)@S

    def attitude(self,node,S):
        _,Z=self.position(node,S);T=self.T
        cross=Z.swapaxes(1,2)@T;u,_,vh=np.linalg.svd(cross);u[:,:,-1]*=np.linalg.det(u@vh)[:,None]
        vec=Rotation.from_matrix(u@vh).as_rotvec()
        return cho_solve(self.fit,self.H.T@(self.w[:,None]*vec))

    def read(self,v):
        omega=self.H@v;matrix=Rotation.from_rotvec(omega).as_matrix();A=self.T@matrix.swapaxes(1,2)
        s=push_omega(omega,self.H1@v);t=push_omega(omega,self.H2@v)
        f=np.cross(s,A[:,1])-np.cross(t,A[:,0])
        return A,f

    @measured('B11_low_curl_two_material_spin_and_true_projected_joint_endpoint_and_five_label_responses')
    def directions(self,node,P,D,scale):
        S=sqrt_matrix(P);y,T=self.position(node,S);v=self.attitude(node,S);A,f=self.read(v)
        omega=self.H@v;M=self.r*3;nc=len(self.w);cols=np.zeros((nc,2,3,M));jac=np.empty((nc,3,M))
        eye=np.eye(M).reshape(M,self.r,3);step=2.e-5
        for j,h in enumerate(eye):
            w=push_omega(omega,self.H@h);cols[:,:,:,j]=np.cross(w[:,None,:],A)
            jac[:,:,j]=(self.read(v+step*h)[1]-self.read(v-step*h)[1])/(2*step)
        dc=self.recover(cols);dy=np.einsum('nm,mcj->ncj',self.B0,dc,optimize=True)
        record=design(self.X,y);hit,_=five_material_chord(self.X,y)
        rows=[];detail=[]
        if record:
            for i,k,value in record['signed_pairs']:
                rows.append(np.sign(value if value else 1.)*2*(y[i]-y[k])@(dy[i]-dy[k])/D**2);detail.append(('squared_chord',i,k))
        if hit is not None:
            rows.append(hit['direction']@np.einsum('n,ncm->cm',hit['weights'],dy[hit['indices']])/D);detail.append(('five_labels',hit['indices']))
        C=jac.reshape(-1,M);mass=np.repeat(self.w,3)
        H=(C*mass[:,None]).T@C
        N=(self.H*self.w[:,None]).T@self.H+(self.H1*self.w[:,None]).T@self.H1+(self.H2*self.w[:,None]).T@self.H2
        factor=cho_factor(H+.035*np.kron(N,np.eye(3))+.002*np.eye(M))
        fix=-cho_solve(factor,C.T@(mass*f.ravel())).reshape(self.r,3)
        gain=[]
        for row in rows:
            z=cho_solve(factor,row).reshape(self.r,3)
            # The numerical eigen/projection selects directions only. Positions below are integrated again at finite amplitude.
            mm=np.linalg.norm(self.H@z,axis=1).max()
            if mm>1e-10:gain.append(z/mm)
        broad=np.zeros_like(v);broad[1,1]=.85;broad[3,0]=-.95;broad[5,2]=.65
        mm=np.linalg.norm(self.H@broad,axis=1).max();gain.append(broad/mm)
        corr=[fix]+[fix+scale*e for e in gain]+[fix-scale*gain[-1]]
        return corr,dict(original_rotation=v,physical_sources=detail,joint_design=record,five_witness=hit,
                         finite_curl_max=float(np.linalg.norm(f,axis=1).max()),
                         finite_projection_rms=float(np.sqrt(np.einsum('n,nic,nic->',self.w,A-T,A-T))))

    @measured('B11_nonlinear_full_material_rotations_and_each_true_Keyframe_Cartesian_Dirichlet_update')
    def bodies(self,nodes,frame,delta):
        P=to_matrix(frame);ans=[nodes[0].copy()];read=[]
        for k in range(1,len(nodes)):
            S=sqrt_matrix(P[k]);_,T=self.position(nodes[k],S);v=self.attitude(nodes[k],S)+k/(len(nodes)-1)*delta
            A,f=self.read(v);dz=self.recover(A-T)@np.linalg.inv(S)
            out=nodes[k]+dz;Z=self.position(out,S)[1]
            e=np.linalg.norm((Z-A).reshape(len(self.w),-1),axis=1);c=np.linalg.norm(f,axis=1)
            omega=self.H@v;rot=Rotation.from_rotvec(omega).as_matrix()
            divA=np.einsum('nij,nj->ni',rot,self.lapX)+np.cross(push_omega(omega,self.H1@v),A[:,0])+np.cross(push_omega(omega,self.H2@v),A[:,1])
            div=np.linalg.norm((self.lapX+self.lapB@out)@S-divA,axis=1)
            read.append(dict(keyframe=k,round_curl_max=float(c.max()),actual_round_divergence_residual_max=float(div.max()),
                             derivative_mismatch_max=float(e.max()),
                             derivative_mismatch_rms=float(np.sqrt(self.w@(e*e)))))
            ans.append(out)
        return np.stack(ans),read

    @measured('B11_actual_chart_divergence_curl_and_three_Gram_of_the_returned_physical_keyframes')
    def replay(self,nodes,frame):
        P=to_matrix(frame);lo=[];ref=self.T@self.T.swapaxes(1,2)
        L=np.linalg.inv(np.linalg.cholesky(ref))
        for k,q in enumerate(nodes):
            S=sqrt_matrix(P[k]);_,Z=self.position(q,S);v=self.attitude(q,S)
            A,f=self.read(v);omega=self.H@v;rot=Rotation.from_rotvec(omega).as_matrix()
            divA=np.einsum('nij,nj->ni',rot,self.lapX)+np.cross(push_omega(omega,self.H1@v),A[:,0])+np.cross(push_omega(omega,self.H2@v),A[:,1])
            r=(self.lapX+self.lapB@q)@S-divA
            true=L@Z;g=true@true.swapaxes(1,2)
            lo.append(dict(keyframe=k,degree_of_angular_field=self.r,finite_curl_max=float(np.linalg.norm(f,axis=1).max()),
               finite_divergence_residual_max=float(np.linalg.norm(r,axis=1).max()),
               finite_true_gram_error=float(np.max(abs(np.linalg.eigvalsh(g)-1.))),
               rotation_coefficients=v,continuous_bounds_verified=False))
        return dict(rule=self.source_quadrature,sampled_min_base_singular_value=float(np.sqrt(np.linalg.eigvalsh(ref)[:,0].min())),nodes=lo)
