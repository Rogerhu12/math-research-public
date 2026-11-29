"""R809. One paid fixed-material transfer and unrestricted world rotations on the ordinary interval.

Arrays for the new base are recoverable output. No parent GN column, pose
selection, complete singular system, or dyadic ray is recomputed here.
"""
import numpy as np
from scipy.interpolate import BPoly,BSpline
from r809_conducted_material_frame import donor_frame,frame_chart,chart_rr,structure,radial_velocity_jet
from r809_one_frame_world_surface import angular,Surface
from r809_paid_rational_rings_and_two_true_seams import paid_row,SewnSurface


def transfer_row(saved,i,r,d,phi,m,mr,keep_native=False):
    ring=paid_row(saved,i,r,d)
    raw,inv=ring.read(phi)
    v=raw[:,0]
    scaled=(v[0],v[1],v[2]/r,v[3],v[4]/r,v[5]/r**2)
    six=np.stack(scaled)[:,None]
    zeros=np.zeros((1,len(phi)))
    x=donor_frame(six,np.array([r]),zeros,zeros+1.)
    physical=structure(np.array([r]),np.array([m]),np.array([mr]),x['R'],x['Rr'],x['Rp'])
    raw2=np.stack((x['R'][0],x['Rr'][0],x['Rp'][0]))[...,:2]
    result=dict(r=np.array(r),phi=phi,raw=raw2.reshape(3,len(phi),6),
                original_paid_true_six=np.stack(scaled),inverse_error=np.array(inv),
                actual_material_reference_J_z=np.stack((np.ones_like(phi),np.zeros_like(phi))),
                old_nonuniform_label_map=saved['material_labels'][i],old_nonuniform_label_J=saved['physical_J'][i],
                parent_material_three_gram=np.stack([x[k][0] for k in ('original_rr','original_mixed','original_angular')]),
                new_material_chart_J_z_G_H=np.stack([physical[k][0] for k in ('J','z','G','H')]),
                native_six_roundtrip=np.asarray(ring.diagnostics['original_label_six_roundtrip']),
                original_map_high_modes=np.array(ring.diagnostics['material_angle_above_degree']),
                original_stored_density_gap=np.array(ring.diagnostics['stored_density_difference']),
                original_minimum_native_J_bound=np.array(ring.j_lower),
                numerator_remainder=np.asarray(ring.diagnostics['numerator_tail_l1']),
                actual_min_speeds=np.array([np.min(x['angular_donor_speed']),
                                             np.min(x['orthogonalized_donor_meridian_speed'])]))
    if keep_native:
        result.update(native_map=ring.h,native_fraction_numerators=np.asarray(ring.num),
                      native_j=ring.j,native_lower=np.array(ring.j_lower))
    return result


def vector_jet(raw,dr,dp,drr):
    h=np.linalg.norm(raw,axis=-1,keepdims=True)
    if np.any(h<=1.e-12) or not np.isfinite(h).all():
        raise FloatingPointError('Singular fitted unconstrained real frame vector.')
    v=raw/h
    dot=lambda x,y:np.sum(x*y,axis=-1,keepdims=True)
    hr,hp=dot(v,dr),dot(v,dp)
    vr=(dr-v*hr)/h;vp=(dp-v*hp)/h
    hrr=(dot(dr,dr)+dot(raw,drr)-hr*hr)/h
    return v,vr,vp,(drr-v*hrr-2*vr*hr)/h


def normalize_frame(v):
    P0,T0=(tuple(q[...,j] for q in v) for j in (0,1))
    T,Tr,Tp,Trr=vector_jet(*T0)
    raw,r,p,rr=P0
    dot=lambda x,y:np.sum(x*y,axis=-1,keepdims=True)
    h=dot(raw,T);hr=dot(r,T)+dot(raw,Tr);hp=dot(p,T)+dot(raw,Tp)
    hrr=dot(rr,T)+2*dot(r,Tr)+dot(raw,Trr)
    P,Pr,Pp,Prr=vector_jet(raw-h*T,r-hr*T-h*Tr,p-hp*T-h*Tp,rr-hrr*T-2*hr*Tr-h*Trr)
    n=np.cross(P,T);nr=np.cross(Pr,T)+np.cross(P,Tr);np_=np.cross(Pp,T)+np.cross(P,Tp)
    nrr=np.cross(Prr,T)+2*np.cross(Pr,Tr)+np.cross(P,Trr)
    return [np.stack(x,axis=-1) for x in ((P,T,n),(Pr,Tr,nr),(Pp,Tp,np_),(Prr,Trr,nrr))]


class Base:
    def __init__(self,r,raw):
        """raw is (nr,3,nphi,6), true value/dr/dphi of two vectors at fixed parent material angle.

        The second nodal slope is a centred estimate from paid first slopes,
        used to DEFINE this new C2 base. It is never identified with a saved
        third derivative of the previous material immersion.
        """
        self.r=np.asarray(r,float)
        if raw.ndim!=4 or raw.shape[:2]!=(len(r),3) or raw.shape[-1]!=6 or raw.shape[2]%2==0:
            raise ValueError('Incomplete full-angle donor-frame transfer.')
        if len(r)<3 or np.any(np.diff(r)<=0):
            raise ValueError('The true ordinary source needs its own ordered radial nodes.')
        n=raw.shape[2];self.freq=np.fft.fftfreq(n,1/n)
        z=np.fft.fft(raw[:,:2],axis=2)/n
        h=np.gradient(z[:,1],self.r,axis=0,edge_order=2)
        self.spline=BPoly.from_derivatives(self.r,[[u,v,a] for (u,v),a in zip(z,h,strict=True)])
        self.angular_jet_transfer_gap=float(np.max(abs(np.fft.ifft(
          n*(1j*self.freq)[None,:,None]*z[:,0],axis=1).real-raw[:,2])))

    def frame(self,r,psi):
        z=self.spline(r);zr=self.spline(r,nu=1);zrr=self.spline(r,nu=2)
        def one(v,k):
            a=angular(v,self.freq,psi,k)
            return a.reshape((*a.shape[:-1],3,2))
        return normalize_frame((one(z,0),one(zr,0),one(z,1),one(zrr,0)))


def modes(psi,k):
    return np.stack([np.ones_like(psi)]+[f(j*psi) for j in range(1,k+1) for f in (np.cos,np.sin)],axis=-1),np.stack(
            [np.zeros_like(psi)]+[z for j in range(1,k+1) for z in (-j*np.sin(j*psi),j*np.cos(j*psi))],axis=-1)


class Design:
    def __init__(self,a,b,spans,k):
        self.spans,self.k,self.a,self.b=spans,k,a,b
        self.t=np.r_[[a]*5,np.linspace(a,b,spans+1),[b]*5]
        self.nb=len(self.t)-6
        self.spline=BSpline(self.t,np.eye(self.nb),5)
        self.size=4+3*(2*k+1)*self.nb

    def split(self,x):
        x=np.asarray(x)
        if x.shape!=(self.size,):
            raise ValueError('Missing a real rotation, center or material-spin coordinate.')
        return x[:4],x[4:].reshape(self.nb,2*self.k+1,3)

    def expand(self,previous,x):
        pose,raw=previous.split(x);out=np.zeros(self.size);p,u=self.split(out);p[:]=pose
        old=BSpline(previous.t,raw,5)
        for knot in self.t[6:-6]:
            if not np.any(abs(old.t-knot)<1.e-15):
                old=old.insert_knot(knot)
        if len(old.c)!=self.nb or len(self.t)!=len(old.t) or np.max(abs(old.t-self.t))>1.e-15 or self.k<previous.k:
            raise ValueError('Incompatible true local frame refinement.')
        u[:,:raw.shape[1]]=old.c
        return out


class Field:
    def __init__(self,base,design,r,E,Ep,n,cut_rings,widths,center,old_spin):
        self.base,self.D=base,design
        self.r=np.asarray(r,float);self.E=np.asarray(E,float);self.Ep=np.asarray(Ep,float)
        self.m=np.sqrt(self.E);self.mr=self.Ep/(2*self.m)
        self.psi=2*np.pi*np.arange(n)/n
        if n%2==0 or n<2*design.k+1 or np.any(self.E<=0.):
            raise ValueError('Incomplete full-angle field or nonpositive old material.')
        self.F=base.frame(self.r,self.psi)
        self.bs=[design.spline(self.r,nu=k) for k in range(3)]
        self.modes=modes(self.psi,design.k)
        self.rings=cut_rings;self.center=np.asarray(center,float);self.old_spin=float(old_spin)
        self.widths=widths

    def at(self,x):
        pose,q=self.D.split(x)
        def val(i,j):
            return np.einsum('ri,uj,ijc->ruc',self.bs[i],self.modes[j],q,optimize=True)
        y,yr,yp,yrr=val(0,0),val(1,0),val(0,1),val(2,0)
        R,Rr,Rp=frame_chart(self.F[:3],yr,yp,y)
        Rrr=chart_rr(self.F[0],self.F[1],self.F[3],y,yr,yrr)
        st=structure(self.r,self.m,self.mr,R,Rr,Rp)
        zr,vr=radial_velocity_jet(st,Rrr)
        velocity=np.concatenate((st['z'][...,None],st['V']),axis=-1)
        velocity_r=np.concatenate((zr[...,None],vr),axis=-1)
        endpoint=[];cap_poses=((np.eye(3),pose[1:],pose[0]),(np.eye(3),np.zeros(3),0.))
        from r809_paid_rational_rings_and_two_true_seams import jets_after_pose
        for ring,p0 in zip(self.rings,cap_poses,strict=True):
            truth,_=jets_after_pose(ring,self.psi,p0)
            ja=np.zeros((3,len(self.psi),4))
            ja[...,1:]=truth[:,0]
            endpoint.append(ja)
        core=Surface(self.r,velocity,velocity_r,*endpoint,*self.widths)
        sewn=SewnSurface(core,*self.rings,*self.widths,*cap_poses)
        return dict(st=st,core=core,sewn=sewn,pose=pose,
                    cap_center=self.center+pose[1:],cap_spin=self.old_spin+pose[0],
                    actual_coordinate=y,actual_coordinate_r=yr,actual_coordinate_psi=yp)
