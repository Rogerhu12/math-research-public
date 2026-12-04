"""Keep one embedded world image fixed and vary both material coordinates on the whole annulus."""
from fractions import Fraction as Q
import numpy as np
from scipy.linalg import lstsq
import r938_correct_the_right_curvature_peak_and_the_middle_register_after_three_accepted_world_steps as previous
import r938_enclose_the_signed_cumulative_wide_latitude_azimuth_and_shape_on_every_angular_and_radial_cell as proof
fit,space,local=previous.fit,previous.space,previous.local


class Registration(local.Recentered):
    def __init__(self,surface,physical_controls,original_certificate,op):
        zero_windows=dict(shape_windows=[],latitude_windows=op['latitude_windows'],azimuth_windows=op['azimuth_windows'])
        super().__init__(surface,physical_controls,original_certificate,zero_windows)
        self.frozen_certificate=original_certificate
        # Each new window family wraps the entire previous localized label field.
        # Store its homogeneous part separately for the signed common-subdivision certificate.
        self.homogeneous=[]
        for j in (1,2):
            family=local.Windows([],j==2,self.L)
            family.blocks=self.F[j].blocks;family.n=self.F[j].n
            self.homogeneous.append(family)

    def domain(self,z,op):
        results=[]
        for j in (1,2):
            prior=self.parent_surface
            src=proof.segments(prior.F[j],self.old_z[prior.parts[j]],j)
            src.extend(proof.segments(self.homogeneous[j-1],z[self.parts[j]],j))
            results.append(proof.signed_bounds(src,op['angular_cells'],op['radial_subdivision'],op['integer_bits']))
        ds=1+results[0][0]
        phi=proof.dyadic(self.parent_surface.cert['azimuth'])+results[1][0]
        eta=ds*proof.dyadic(self.parent_surface.cert['height_speed'])
        return dict(passed=bool(min(ds,phi)>0),meridian_register_derivative_lower=str(ds),azimuth_u_lower=str(phi),
            height_speed_lower=str(eta),radius_exact=self.frozen_certificate['radius_exact'],
            physical_radius_ratio_to_recentered_anchor_lower=self.frozen_certificate['horizontal_radius_ratio_lower'],
            signed_enclosures=[r[2] for r in results])


def inspect(layout,z):
    W,V=layout.s.fields(layout.x,layout.u,z)
    cut=layout.choose(W);sample=layout.values(W,cut)[1]
    sample['spatial_balls']=previous.physical_balls(layout,W)
    sample['azimuth_u']=float(np.min(V['phi'][2]))
    sample['a_s_fixed_phi']=float(np.min(V['a'][1]-V['a'][2]*V['phi'][1]/V['phi'][2]))
    rt=fit.collar.roots.read(W,layout.p[:,0],layout.ps,layout.s.lam,layout.s.radius,layout.op['root_eps'])
    return dict(material=sample,radius=fit.collar.root_summary(rt))


def objective(row):
    m=row['material']
    return np.log1p(m['gram'])+.8*np.log1p(m['phase'])+1.4*max(0.,row['radius']['center_ball_incompatible']['maximum'])


def data(grid,z):
    W,V=grid.s.fields(grid.x,grid.u,z);p=grid.p
    dW,_,de,dp=fit.variations(grid.s,grid.x,grid.u,z,W,V,False)
    T,U=W[1],W[2]/p[...,None]
    dT,dU=dW[1],dW[2]/p[...,None,None]
    pairdot=lambda X,dX:np.einsum('...c,...cn->...n',X,dX,optimize=True)
    E=fit.dot(T,T);G=fit.dot(U,U);F=fit.dot(T,U);den=np.sqrt(E*G)
    y=[.5*np.log(E),.5*np.log(G),F/den]
    d=[pairdot(T,dT)/E[...,None],pairdot(U,dU)/G[...,None]]
    d.append((pairdot(U,dT)+pairdot(T,dU))/den[...,None]-y[2][...,None]*(d[0]+d[1]))
    I=np.stack((E,F,F,G),axis=-1).reshape(*E.shape,2,2)
    ev,vec=np.linalg.eigh(I)
    dI=(2*E[...,None]*d[0],pairdot(U,dT)+pairdot(T,dU),2*G[...,None]*d[1])
    def ray(v):
        a,b=v[...,0,None],v[...,1,None]
        return a*a*dI[0]+2*a*b*dI[1]+b*b*dI[2]
    gram=[(np.log(ev[...,i]),ray(vec[...,i])/ev[...,i,None]) for i in range(2)]
    pair=grid.choose(W)[0];a,b=pair[:,:2].astype(int).T;sa,sb,x,yv=pair[:,2:].T;ix=np.arange(len(a))
    def side(site,sg):
        u,v=x,yv*sg;val=E[ix,site]*u*u+2*F[ix,site]*u*v+G[ix,site]*v*v
        dg=u[:,None]**2*dI[0][ix,site]+(2*u*v)[:,None]*dI[1][ix,site]+v[:,None]**2*dI[2][ix,site]
        return val,dg/val[:,None]
    va,da=side(a,sa);vb,db=side(b,sb)
    root=fit.collar.roots.read(W,p[:,0],grid.ps,grid.s.lam,grid.s.radius,grid.op['root_eps'])
    win,Jwin,valid=fit.root_rows(root,V,de,dp,grid.op['root_eps'],grid.s.radius,grid.s.lam)
    return y,d,gram,(np.log(vb/va),db-da),(win[valid],Jwin[valid]),np.concatenate((de[:3],dp[:3]),axis=0)


def propose(work,z,op,index):
    y,J,gram,phase,rwin,register=data(work,z)
    eq=fit.LeastSquares(work.s.n)
    for j in range(3):
        eq.add('actual_tangent_'+str(j),y[j],J[j],op['tangent_weights'][j])
        if j<2:
            eq.add('within_latitude_'+str(j),y[j]-y[j].mean(axis=1,keepdims=True),
                   J[j]-J[j].mean(axis=1,keepdims=True),op['ring_weight'])
    for j in range(2):eq.add('spectral_log_'+str(j),gram[j][0],gram[j][1],op['spectral_weight'][index])
    eq.add('ordered_phase',phase[0],phase[1],op['phase_weight'][index])
    if len(rwin[0]):eq.add('radius_excess',rwin[0],rwin[1],op['radius_weight'][index],True)
    A=np.vstack(eq.rows);b=np.concatenate(eq.rhs);n=work.s.n
    costs=[]
    for J,weight in zip(register,op['coordinate_penalties'],strict=True):
        J=J.reshape(-1,n);costs.append(weight*J/np.sqrt(len(J)))
    A=np.vstack((A,*costs));b=np.pad(b,(0,sum(map(len,costs))))
    col=np.maximum(np.linalg.norm(A,axis=0),op['min_column_norm']);M=A/col
    sol,_,rank,sv=lstsq(np.vstack((M,op['damping'][index]**.5*np.eye(n))),np.r_[b,np.zeros(n)],lapack_driver='gelsd')
    D=sol/col
    # Calibrate the length using *physical* first variations of height and azimuth.
    # This finite working trust serves only to set the new trial amplitudes.
    step=np.max(abs(np.einsum('kwun,n->kwu',register,D)),axis=(1,2))
    scale=min(1.,float(np.min(np.asarray(op['coordinate_trust'])/np.maximum(step,1e-16))))
    return scale*D,dict(physical_columns=n,least_squares_rows=len(A),rank=int(rank),singular_values=[float(sv[-1]),float(sv[0])],
        groups=eq.groups,unscaled_coordinate_maxima=step.tolist(),trial_direction_scale=scale,
        predicted_squared_before=float(b@b),predicted_squared_after=float(np.linalg.norm(A@(scale*D)-b)**2))
