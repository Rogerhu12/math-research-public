"""Trace geodesics of the saved mixed physical disk from its actual pole to the full rim."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import BSpline, PchipInterpolator

from joined_material import member
from green_mixed_parent import raddesign
from axial_lengths import interior


class World:
    def __init__(self, data, amplitude):
        self.C = data['parent_fourier'].copy()
        self.C[:,1:-1] *= 2
        self.cs = (data['added_bspline'] * data['scale'][...,None]).copy()
        self.cs[1:] *= 2
        self.cs[0,:2] = 0
        self.cs[1,:1] = 0
        self.cs[2,:1] = 0
        self.ctrl = amplitude * data['axis_control_coefficients']
        p = int(data['parts'])
        knots = np.r_[np.zeros(3),np.linspace(0,1,p+1),np.ones(3)]
        self.sp = BSpline(knots,np.eye(len(knots)-4),3)
        self.k = np.arange(self.C.shape[1])
        self.shape = data['arc_constants']
        self.h = data['mixed_log_density_coefficients']
        t = np.linspace(0,1,32769)
        tm = np.maximum(1.e-10,t)
        b,Kg,rho,f,_ = raddesign(tm,self.shape,self.h)
        l = self.shape[3]*cumulative_simpson(np.exp(b/2),x=t,initial=0)
        J = self.shape[3]*f*np.exp(b/2)
        J[0] = 0
        self.target_j = PchipInterpolator(l,J)
        self.target_k = PchipInterpolator(l,Kg)
        self.target_length = float(l[-1])
        self.breaks = np.unique(np.r_[np.sqrt(np.linspace(0,1,p+1)),np.linspace(0,1,15)])
        self.cache = {}

    def radial(self,r):
        z = self.cache.get(r)
        if z is not None:
            return z
        # Evaluation uses every retained mode whose radial power exceeds 1e-38.
        nk = len(self.k) if r >= 1 else min(len(self.k),max(len(self.cs)+1,int(np.log(1e-38)/np.log(r))+2))
        n = self.k[:nk]
        x = r*r
        t = 1-x
        c = self.C[:,:nk]
        b = sum(c[j]*t**j for j in range(5))
        bx = -sum(j*c[j]*t**(j-1) for j in range(1,5))
        bxx = sum(j*(j-1)*c[j]*t**(j-2) for j in range(2,5))
        for v,j in ((b,0),(bx,1),(bxx,2)):
            v[:len(self.cs)] += np.einsum('i,nid->nd',self.sp(x,j)[:-3],self.cs)
        rn = (r**n)[:,None]
        m = n[:,None]
        F = rn*b
        U = 1j*m*F
        V = rn*(m*b+2*x*bx)
        VV = rn*(m*(m-1)*b+(4*m+2)*x*bx+4*x*x*bxx)
        jets = np.concatenate([V/r,U/r,VV/(r*r),(1j*m*V-U)/(r*r),(-m*m*F+V)/(r*r)],axis=1)
        br = [v[0]@self.ctrl for v in interior(np.array([r]))]
        z=(n,jets,br)
        if len(self.cache)>14:
            self.cache.clear()
        self.cache[r]=z
        return z

    def jets(self,r,u):
        n,ff,br = self.radial(r)
        z = np.exp(1j*np.outer(u,n))
        a = (z@ff).real.reshape(len(u),5,3)
        for i in range(4):
            ang=u-i*np.pi/2
            co=np.maximum(np.cos(ang),0)
            sn=np.sin(ang)
            f=co**4; fp=-4*co**3*sn; fpp=12*co**2*sn**2-4*co**4
            P,D,DD=[k[i] for k in br]
            a[:,0]+=f[:,None]*D
            a[:,1]+=fp[:,None]*P/r
            a[:,2]+=f[:,None]*DD
            a[:,3]+=fp[:,None]*(D/r-P/(r*r))
            a[:,4]+=fpp[:,None]*P/(r*r)+f[:,None]*D/r
        return np.moveaxis(a,1,0)

    def derivatives(self,r,s):
        u,angle,length,j,jp = s.T
        R,H,RR,RH,HH=self.jets(r,u)
        mul=lambda a,b: np.einsum('ij,ij->i',a,b)
        g00=mul(R,R);g01=mul(R,H);g11=mul(H,H)
        n=np.cross(R,H);jac2=mul(n,n)
        normal=n/np.sqrt(np.maximum(jac2,1e-24))[:,None]
        diff=angle-u
        ca=np.cos(diff);sa=np.sin(diff)
        d2=(ca*ca)[:,None]*RR+(2*sa*ca)[:,None]*RH+(sa*sa)[:,None]*HH
        q0=mul(R,d2);q1=mul(H,d2)
        c0=(g11*q0-g01*q1)/jac2
        c1=(g00*q1-g01*q0)/jac2
        K=(mul(RR,normal)*mul(HH,normal)-mul(RH,normal)**2)/jac2
        v=ca[:,None]*R+sa[:,None]*H
        speed=np.sqrt(mul(v,v))
        den=np.maximum(ca,.05)
        vl=speed/den
        du=sa/(r*den);dangle=(sa*c0-ca*c1)/den
        ans=np.stack([du,dangle,vl,jp*vl,-K*j*vl],axis=1)
        return ans,(ca,np.sqrt(jac2),K,R,H,v/speed[:,None])

    def trace(self,N,steps):
        u0=2*np.pi*np.arange(N)/N
        r0=.8e-4*512/steps
        R=self.jets(r0,u0)[0]
        l0=r0*np.linalg.norm(R,axis=1)
        s=np.stack([u0,u0,l0,l0,np.ones(N)],axis=1)
        grid=np.unique(np.r_[np.linspace(r0,1,steps+1),self.breaks[(self.breaks>r0)&(self.breaks<1)]])
        alive=np.ones(N,bool);failed=np.full(N,np.nan)
        smallest=np.ones(N);jratio=np.ones(N);kdiff=np.zeros(N);log_j=np.zeros(N)
        rows=[];rr=[]
        for i,(r,t) in enumerate(zip(grid,grid[1:])):
            h=t-r;m=(t+r)/2
            k1,b1=self.derivatives(r,s)
            k2,b2=self.derivatives(m,s+h*k1/2)
            k3,b3=self.derivatives(m,s+h*k2/2)
            k4,b4=self.derivatives(t,s+h*k3)
            cc=np.minimum.reduce([v[0] for v in (b1,b2,b3,b4)])
            bad=alive&((cc<.09)|(~np.isfinite(cc)))
            failed[bad]=r
            alive &= ~bad
            upd=s+h*(k1+2*k2+2*k3+k4)/6
            s[alive]=upd[alive]
            smallest[alive]=np.minimum(smallest[alive],cc[alive])
            mask=alive&(s[:,2]<self.target_length)
            length=s[mask,2];target=self.target_j(length)
            ratio=s[mask,3]/target
            jratio[mask]=np.minimum(jratio[mask],ratio)
            log_j[mask]=np.maximum(log_j[mask],2*abs(np.log(np.maximum(ratio,1e-15))))
            kdiff[mask]=np.maximum(kdiff[mask],abs(b4[2][mask]-self.target_k(length)))
            if i%4==0 or i==len(grid)-2:
                rows.append(s.copy());rr.append(t)
        _,end=self.derivatives(1.,s)
        R,H,T=end[3:]
        tangent=np.einsum('ij,ij->i',T,H)
        crossspeed=np.linalg.norm(np.cross(T,H),axis=1)
        report=dict(angles=N,nominal_steps=steps,complete=int(alive.sum()),radial_projection_floor=float(smallest[alive].min()),
                    first_stopped_radius=float(np.nanmin(failed)) if not alive.all() else None,
                    ray_lengths=[float(s[alive,2].min()),float(s[alive,2].max())],target=self.target_length,
                    least_Jacobi_to_target_ratio=float(jratio[alive].min()),maximum_interior_relative_log=float(log_j[alive].max()),
                    maximum_ray_Gauss_discrepancy=float(kdiff[alive].max()),minimum_final_jacobi=float(s[alive,3].min()))
        if alive.all():
            def derivative(v):
                return np.fft.irfft(np.fft.rfft(v)*1j*np.arange(N//2+1),n=N)
            phase=s[:,0]-u0
            du=1+derivative(phase);dl=derivative(s[:,2])
            report.update(rim_phase_range=[float(phase.min()),float(phase.max())],
                          rim_angular_derivative=[float(du.min()),float(du.max())],
                          endpoint_first_variation_error=float(abs(dl-tangent*du).max()),
                          endpoint_jacobi_flux_error=float(abs(s[:,3]-crossspeed*du).max()),
                          boundary_obliquity=float(np.max(abs(tangent)/np.maximum(1e-12,np.linalg.norm(H,axis=1)))))
        return report,dict(r=np.array(rr),angle=u0,geodesic_state=np.array(rows),active=alive,stopped=failed)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    with np.load(member(root/str(cfg['parent_archive']),cfg['parent_member'])) as z:
        data={k:z[k] for k in z}
    runs=[]
    for amplitude in (0.,1.):
        W=World(data,amplitude)
        for n,steps in ((96,384),(192,768)):
            report,fields=W.trace(n,steps)
            report['axis_control_amplitude']=amplitude
            print('TRUE_WORLD_GEODESIC_RAYS_JACOBI_RIM_AND_CURVATURE',json.dumps(report),flush=True)
            runs.append(report)
            np.savez_compressed(out/f'actual-geodesic-rays-and-jacobi-fields-{int(amplitude)}-{n}.npz',**fields)
    (out/'geodesic-polar-closure-and-actual-rim-registration.json').write_text(json.dumps(runs))


if __name__=='__main__':
    main()
