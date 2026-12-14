"""Couple the moving cap poses to the meridian arclength on the complete spindle disk.

The free parameters include one time-independent angular metric coefficient on the
unclamped upper and lower regions. Every fixed trial is checked on a second mesh.
"""
import argparse
import hashlib
import json
import numpy as np
import torch
import r940_solve_the_complete_spindle_return_against_a_congruent_flat_cap_and_one_transverse_metric as cap
from r940_solve_the_two_remaining_spindle_metric_entries_with_nonplanar_unit_tangents import array,spline

PI=np.pi


class MovingCap(cap.PolarDisk):
    def __init__(self,ns,nv,t,m,n,offset=0):
        super().__init__(ns,nv,t,m,n,offset)
        self.base_cv=self.cv
        free=cap.smooth((self.v-1.027)/(.34))
        # Hermite flattening before the first common polar latitude leaves the
        # same rigid motion and the same material clock on the entire cap.
        self.free=array(free)
        stop=1.375
        vp=1.027+(stop-1.027)*cap.smooth((self.v-1.027)/(stop-1.027))
        self.port_basis=array(spline(vp,m,PI/2))
        self.fixed_center_v=array(np.cos(self.v))

    def curves(self,angular,params):
        radial=params[0,5]@self.port_basis.T
        factor=1+.55*self.free*torch.tanh(radial)
        self.cv=self.base_cv*factor[None,:,None]
        P,T,closing=super().curves(angular,params[:,:2])
        rigid=torch.einsum("tk,kcm,vm->tcv",self.ct,params[:,2:5],self.port_basis)
        rigid=rigid*self.free
        tilt=.85*torch.tanh(rigid[:,0,:,None])
        co=torch.cos(tilt)
        si=torch.sin(tilt)
        shx=rigid[:,1,:,None]
        shz=rigid[:,2,:,None]
        # Rotate each entire section about its y direction, relative to
        # the reference section height. The lower cap is its z reflection.
        X=P[...,0];Y=P[...,1];Z=P[...,2]-self.z[...,None]
        P=torch.stack((co*X+si*Z+shx,Y,-si*X+co*Z+self.z[...,None]+shz),dim=-1)
        X=T[...,0];Y=T[...,1];Z=T[...,2]
        T=torch.stack((co*X+si*Z,Y,-si*X+co*Z),dim=-1)
        # Price one complete longitudinal direction on the actual new position.
        # Densities of the first free meridian are common on the hard collar
        # and on the congruent polar cap, so its integrated correction is a
        # constant rigid translation on the cap and identically zero on the hard patch.
        front=P[:,:,0,:]
        derivative=self.gradients(front,1,self.dv)
        speed=torch.linalg.vector_norm(derivative,dim=-1)
        # The middle time is present on both the training and the checking grids.
        mid=int(np.argmin(np.abs(self.t-.5)))
        desired=speed[mid:mid+1]
        v=self.v
        active=cap.smooth((v-1.025)/.033)*(1-cap.smooth((v-1.424)/.026))
        correction=(desired/torch.clamp(speed,min=.06)-1)*array(active)[None,:]
        integrand=correction[...,None]*derivative
        steps=(integrand[:,1:]+integrand[:,:-1])*(self.dv/2)
        drift=torch.cat((torch.zeros_like(steps[:,:1]),torch.cumsum(steps,dim=1)),dim=1)
        P=P+drift[:,:,None,:]
        return P,T,closing

    def diagnostics(self,angular,params):
        rows=super().audit(angular,params)
        P,T,close,H,N,F,G,B=self.data(angular,params)
        H=H.detach().numpy();F=F.detach().numpy()
        pts=P.detach().numpy()
        ids=np.arange(len(self.t))[::max(1,(len(self.t)-1)//4)]
        avgH=np.exp(np.mean(np.log(np.maximum(.001,H[ids])),axis=0))
        avgF=np.mean(F[ids],axis=0)
        # Remove the allowed rotations and translations when comparing a complete
        # polar disk. The matrix below is fitted to all its marked points at once.
        a=pts[0,self.cap_mask].reshape(-1,3)
        a=a-a.mean(axis=0)
        for j,r in enumerate(rows):
            dH=np.abs(np.log(np.maximum(.001,H[j])/avgH))
            dF=np.abs(F[j]-avgF)/avgH
            both=np.maximum(dH,dF)[:-2]
            i,k=np.unravel_index(np.argmax(both),both.shape)
            b=pts[j,self.cap_mask].reshape(-1,3)
            b=b-b.mean(axis=0)
            u,s,vt=np.linalg.svd(a.T@b)
            q=u@vt
            if np.linalg.det(q)<0:
                u[:,-1]*=-1;q=u@vt
            # The previous diagnostic only removed translations. Free polar poses
            # include rotations in this model.
            r.pop("shared_cap_position_error_mod_translation",None)
            r["shared_cap_rigid_fit"]=float(np.max(np.linalg.norm(a@q-b,axis=1)))
            r["transverse_worst"]=[float(self.v[i]),float(self.s[k]),float(both[i,k])]
            r["cross_shear_peak"]=float(np.max(dF[:-2]))
            r["transverse_log_peak"]=float(np.max(dH[:-2]))
            r["common_polar_scale"]=float((self.cv/self.base_cv)[0,-1,0].detach())
        frontH=H[:,:,0]
        rearH=H[:,:,-1]
        active=(self.v>1.09)&(self.v<1.40)
        for j,r in enumerate(rows):
            r["front_clock_peak_inside"]=float(np.max(abs(frontH[j,active]/frontH[len(self.t)//2,active]-1)))
            r["rear_clock_peak_inside"]=float(np.max(abs(rearH[j,active]/rearH[len(self.t)//2,active]-1)))
        return rows


def main(a):
    cap.COMMON_RADIUS=a.shared_radius
    cap.SHARED_SHAPE=a.shared_shape
    cap.FLAT=a.flat_start
    cap.LOGSPAN=5.
    train=MovingCap(a.angular,a.latitude,np.linspace(0,1,5),a.v_controls,a.s_controls)
    fine=MovingCap(2*a.angular-1,2*a.latitude-1,np.linspace(0,1,9),a.v_controls,a.s_controls)
    torch.manual_seed(477)
    angular=torch.nn.Parameter(.0005*torch.randn(3,2,train.m,train.n))
    params=torch.nn.Parameter(torch.zeros(3,6,train.m))
    optim=torch.optim.Adam([angular,params],lr=a.rate)
    def save(it):
        with torch.no_grad():
            trial=fine.diagnostics(angular,params)
            report=dict(it=it,rows=trial)
            print("SHARED_PORT_AUDIT",json.dumps(report),flush=True)
            return report
    audits=[save(0)]
    for it in range(a.iterations):
        if it in (a.iterations//2,3*a.iterations//4):
            optim.param_groups[0]["lr"]*=.55
        optim.zero_grad()
        phase=.20+min(1.,it/(.55*a.iterations))
        loss=train.loss(angular,params,phase,renew=it%12==0)
        # An unused t-dependent coefficient in the common profile is fixed to zero.
        loss.backward()
        torch.nn.utils.clip_grad_norm_([angular,params],3.)
        optim.step()
        if it%25==24:print("STAGE",it+1,float(loss.detach()),flush=True)
        if it+1 in (a.iterations//2,a.iterations):
            audits.append(save(it+1))
    np.savez_compressed("tangent-return.npz",angular=angular.detach().numpy(),parameters=params.detach().numpy())
    sha=hashlib.sha256(open("tangent-return.npz","rb").read()).hexdigest()
    open("tangent-return-summary.json","w").write(json.dumps(dict(args=vars(a),audits=audits,sha256=sha),indent=2))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--angular",type=int,required=True)
    parser.add_argument("--latitude",type=int,required=True)
    parser.add_argument("--s-controls",type=int,required=True)
    parser.add_argument("--v-controls",type=int,required=True)
    parser.add_argument("--iterations",type=int,required=True)
    parser.add_argument("--flat-start",type=float,required=True)
    parser.add_argument("--shared-radius",type=float,required=True)
    parser.add_argument("--shared-shape",type=float,required=True)
    parser.add_argument("--rate",type=float,default=.009)
    main(parser.parse_args())
