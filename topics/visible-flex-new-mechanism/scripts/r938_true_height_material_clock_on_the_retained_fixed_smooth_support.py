"""An actual-height clock anchored at the true inverse maps of one retained smooth support."""
import numpy as np
import r938_scalar_support_jets_and_periodic_curve_tools as J
import r938_true_transverse_rim_coordinates_for_the_saved_small_support as F
from r938_build_the_retained_small_radius_shape_in_true_two_collar_coordinates import cut,primitive
from r938_read_both_true_physical_collar_charts_on_the_retained_fixed_supports import inverse_chart

class HeightCoordinates:
    def __init__(self,raw,hard,rims,cfg,seeds):
        self.raw,self.hard,self.rims=raw,hard,rims
        self.width=cfg['positive_clock_width'];self.batch=cfg['evaluation_batch']
        self.cache=[{},{}];self.report=dict(new_anchor_points=0,maximum_height_residual=0.,
            minimum_height_derivative=1e30,minimum_height_angle_jacobian=1e30,
            minimum_coordinate_jacobian=1e30,maximum_height_iterations=0)
        columns=[];angles=None
        for side,z in enumerate(seeds):
            u=z['original_u'];W=z['six_physical_jets'];a=z['raw_radial_inverse_six'];b=z['raw_angle_inverse_six']
            if angles is None:angles=u.copy()
            elif not np.array_equal(angles,u):raise ValueError('The retained zero-distance anchor grids differ')
            for k,q in enumerate(u):self.cache[side][float(q)]=(W[:,k],a[:,k],b[:,k])
            H=hard[side](np.full(len(u),side,dtype=float),u)
            Y,Q=rims[side].project(H,u)
            Zx=W[1,:,2]*Y[1]+W[2,:,2]*Q[1]
            Bx=b[1]*Y[1]+b[2]*Q[1]
            columns.extend((Zx,Bx))
        self.calibration_angles=angles;self.calibration_values=np.column_stack(columns)
        self.calibration=J.interp(angles,self.calibration_values)
        self.report['retained_endpoint_height_rates']=[float(self.calibration_values[:,[0,2]].min()),float(self.calibration_values[:,[0,2]].max())]
        if self.calibration_values[:,[0,2]].min()<=0:raise ValueError('The actual end height rate is not positive')
    def prepare(self,u):
        v=np.mod(np.asarray(u),2*np.pi)
        for side in range(2):
            missing=np.array(sorted(set(map(float,v))-self.cache[side].keys()))
            for first in range(0,len(missing),self.batch):
                q=missing[first:first+self.batch];W,(a,b)=inverse_chart(self.rims[side],np.zeros(len(q)),q)
                for k,t in enumerate(q):self.cache[side][float(t)]=(W[:,k],a[:,k],b[:,k])
                self.report['new_anchor_points']+=len(q)
    def anchor(self,side,u):
        v=np.mod(np.asarray(u),2*np.pi);turn=np.floor(np.asarray(u)/(2*np.pi))
        rows=[self.cache[side][float(q)] for q in v]
        W=np.stack([q[0] for q in rows],axis=1);a=np.stack([q[1] for q in rows],axis=1)
        b=np.stack([q[2] for q in rows],axis=1);b[0]+=2*np.pi*turn
        return W,a,b
    def save_anchors(self,path,u):
        data={'original_u':np.asarray(u)}
        for side in range(2):
            W,a,b=self.anchor(side,u)
            data['position_six_'+str(side)]=W;data['radial_six_'+str(side)]=a;data['angle_six_'+str(side)]=b
        np.savez_compressed(path,**data)
    def coordinates(self,x,u):
        x,u=np.broadcast_arrays(np.atleast_1d(x),np.atleast_1d(u));self.prepare(u)
        W0,a0,b0=self.anchor(0,u);W1,a1,b1=self.anchor(1,u)
        h0=W0[[0,2,5],:,2];h1=W1[[0,2,5],:,2]
        derivatives=[self.calibration(u,nu=j) for j in range(3)]
        A0=[v[:,0] for v in derivatives];B0=[v[:,1] for v in derivatives]
        A1=[v[:,2] for v in derivatives];B1=[v[:,3] for v in derivatives]
        w=self.width;c=[(h1[j]-h0[j]-.5*w*(A0[j]+A1[j]))/(1-w) for j in range(3)]
        q0,d0,dd0=cut(x,w);q1,md1,dd1=cut(1-x,w);d1=-md1
        i0=primitive(x,w);i1=w/2-primitive(1-x,w)
        H=np.stack((h0[0]+c[0]*x+(A0[0]-c[0])*i0+(A1[0]-c[0])*i1,
            c[0]+(A0[0]-c[0])*q0+(A1[0]-c[0])*q1,
            h0[1]+c[1]*x+(A0[1]-c[1])*i0+(A1[1]-c[1])*i1,
            (A0[0]-c[0])*d0+(A1[0]-c[0])*d1,
            c[1]+(A0[1]-c[1])*q0+(A1[1]-c[1])*q1,
            h0[2]+c[2]*x+(A0[2]-c[2])*i0+(A1[2]-c[2])*i1))
        left=b0[[0,2,5]];right=b1[[0,2,5]]
        z=x*x*(3-2*x);dz=6*x*(1-x);ddz=6-12*x
        k0=x*q0;dk0=q0+x*d0;ddk0=2*d0+x*dd0
        k1=(x-1)*q1;dk1=q1+(x-1)*d1;ddk1=2*d1+(x-1)*dd1
        B=np.stack(((1-z)*left[0]+z*right[0]+B0[0]*k0+B1[0]*k1,
            dz*(right[0]-left[0])+B0[0]*dk0+B1[0]*dk1,
            (1-z)*left[1]+z*right[1]+B0[1]*k0+B1[1]*k1,
            ddz*(right[0]-left[0])+B0[0]*ddk0+B1[0]*ddk1,
            dz*(right[1]-left[1])+B0[1]*dk0+B1[1]*dk1,
            (1-z)*left[2]+z*right[2]+B0[2]*k0+B1[2]*k1))
        det=H[1]*B[2]-H[2]*B[1]
        self.report['minimum_height_angle_jacobian']=min(self.report['minimum_height_angle_jacobian'],float(det.min()))
        if min(det)<=0:raise ValueError('The actual height-angle material chart folds')
        return H,B,(1-x)*a0[0]+x*a1[0]
    def geometry(self,x,u):
        H,B,a=self.coordinates(x,u);lower=np.full(len(a),-.2);upper=np.full(len(a),1.2)
        fl=self.raw.geometry(lower,B[0])[2][0,:,2]-H[0];fu=self.raw.geometry(upper,B[0])[2][0,:,2]-H[0]
        if np.any(fl>0)|np.any(fu<0):raise ValueError('The true height root is outside its monotone support bracket')
        a=np.clip(a,lower,upper);W=self.raw.geometry(a,B[0])[2]
        for it in range(55):
            residual=W[0,:,2]-H[0];pending=abs(residual)>3e-12
            if not pending.any():break
            if min(W[1,:,2])<=0:raise ValueError('The support height lost its latitude orientation')
            lower=np.where(residual<0,a,lower);upper=np.where(residual>=0,a,upper)
            trial=a-residual/W[1,:,2];inside=(trial>lower)&(trial<upper)
            trial=np.where(inside,trial,(lower+upper)/2)
            ids=np.flatnonzero(pending);a[ids]=trial[ids];W[:,ids]=self.raw.geometry(a[ids],B[0,ids])[2]
        residual=W[0,:,2]-H[0]
        self.report['maximum_height_residual']=max(self.report['maximum_height_residual'],float(abs(residual).max()))
        self.report['maximum_height_iterations']=max(self.report['maximum_height_iterations'],it+1)
        self.report['minimum_height_derivative']=min(self.report['minimum_height_derivative'],float(W[1,:,2].min()))
        if max(abs(residual))>2e-11:raise ValueError('The actual support height residual remains')
        A=[a,(H[1]-W[2,:,2]*B[1])/W[1,:,2],(H[2]-W[2,:,2]*B[2])/W[1,:,2]]
        for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
            rhs=H[k]-W[3,:,2]*A[i]*A[j]-W[4,:,2]*(A[i]*B[j]+B[i]*A[j])-W[5,:,2]*B[i]*B[j]-W[2,:,2]*B[k]
            A.append(rhs/W[1,:,2])
        A=np.stack(A);det=A[1]*B[2]-A[2]*B[1]
        self.report['minimum_coordinate_jacobian']=min(self.report['minimum_coordinate_jacobian'],float(det.min()))
        return None,None,F.compose(W,A,B)
