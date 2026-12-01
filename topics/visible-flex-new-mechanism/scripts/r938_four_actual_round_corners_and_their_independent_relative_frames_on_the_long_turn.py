"""Independently movable positive-curvature patches of the previously measured closed physical sphere."""
import numpy as np
from r938_two_area_matched_generators_and_the_actual_93_change_cartesian_shell import LongShell
from r938_the_supersemicircular_primitive_and_full_tip_to_tip_meridians import L,W,R,START,constant,prod,position,Meridians,smooth
from r938_the_rounded_material_strip_and_its_whole_cartesian_reference import SIGMA,canonical

def free_cap_frames(M,reference):
    u,y,h=np.moveaxis(M,-1,0)
    one=constant(np.ones(len(M)))
    upper=smooth((y+constant(.018))/.036)
    cols=[]
    for sx in (-1,1):
        axial=smooth((sx*u-constant(L/2-.14))/.14)
        for sy in (-1,1):
            win=prod(axial,upper if sy>0 else one-upper)
            anchor=np.zeros((1,6,3));anchor[0,0]=(sx*L/2,sy*W,0.)
            center=position(anchor,START)[0,0]
            cols.append(win)
            for j in range(3):
                cols.append(prod(win,(reference[:,:,j]-constant(center[j]))/R))
    return np.stack(cols,axis=2)

def proper(Q):
    u,sv,vt=np.linalg.svd(Q)
    if np.linalg.det(u@vt)<=0 or sv[-1]<=0:raise ArithmeticError('nonpositive relative cap frame')
    return u@vt,sv,vt

class FramedCorners(LongShell):
    def __init__(self,size,hot,independent=False):
        tip_radius=np.sqrt(R*R-SIGMA*SIGMA/14-(2.5*SIGMA)**2)
        centers=[canonical((sx*(L/2+SIGMA/2+tip_radius),sy*(W+3*SIGMA),0.))
                 for sx in (-1,1) for sy in (-1,1)]
        super().__init__(size,set(hot)|set(centers),independent)
        self.long_cart=self.fixed.shape[2]
        self.fixed=np.concatenate((self.fixed,free_cap_frames(self.material,self.f)),axis=2)
        self.nvar=self.fixed.shape[2]+3
        self.paths.B=np.column_stack((self.paths.B,free_cap_frames(self.paths.M,self.paths.f)[:,1,:]))
        self.roots=[self.lookup[tuple(v)] for v in centers]
        self.patches=[]
        for sx in (-1,1):
            for sy in (-1,1):
                ids=np.flatnonzero((sx*self.material[:,0,0]>L/2+2*SIGMA)&(sy*self.material[:,0,1]>W+2*SIGMA))
                if len(ids)<3:raise ArithmeticError('spherical corner is absent from this material mesh')
                self.patches.append(ids)

    def sample(self,q,t,tau):
        row,pack=super().sample(q,t,tau)
        key=(self.phase,q[0].tobytes())
        if getattr(self,'pose_key',None)==key:return self.pose_result
        row=dict(row);Y=pack[0]
        self.corner_data=[];records=[]
        for root,ids in zip(self.roots,self.patches):
            TX=self.f[root,1:3];TY=Y[root,1:3]
            nx=np.cross(*TX);nx/=np.linalg.norm(nx)
            ny=np.cross(*TY);ny/=np.linalg.norm(ny)
            frame0=np.vstack((TX,nx));frame1=np.vstack((TY,ny))
            inv=np.linalg.inv(frame0)
            P,sv,vt=proper(inv@frame1)
            X=self.f[ids,0]-self.f[root,0]
            position=Y[ids,0]-Y[root,0]-X@P
            U0=self.W[ids]@self.f[ids,1:3]
            tangent=self.W[ids]@Y[ids,1:3]-U0@P
            er=np.linalg.norm(position,axis=1)
            et=np.linalg.norm(tangent,axis=2)
            i=np.argmax(er);j,k=np.unravel_index(np.argmax(et),et.shape)
            records.append(dict(root=self.label(root),size=len(ids),maximum_position=[float(er[i]),self.label(ids[i])],
                maximum_tangent=[float(et[j,k]),self.label(ids[j]),int(k)],root_rotation=P.tolist(),
                root_stretches=sv.tolist(),root_displacement=(Y[root,0]-self.f[root,0]).tolist()))
            self.corner_data.append((root,ids,P,sv,vt,inv,ny,X,position,U0,tangent))
        tips=[]
        for index,(root,ids,P,sv,vt,inv,ny,X,dp,U0,dt) in enumerate(self.corner_data):
            sx=(-1 if index<2 else 1)
            tip=self.ids[0] if sx==1 else self.ids[1]
            v=Y[tip,0]-Y[root,0]-(self.f[tip,0]-self.f[root,0])@P
            tips.append(dict(root=self.label(root),tip=self.label(tip),difference=v.tolist(),norm=float(np.linalg.norm(v))))
        row['two_tip_positions_relative_to_both_adjacent_corner_frames']=tips
        row['four_corner_frame_comparisons']=records
        row['merit']+=.55*max(max(0.,d['norm']-.0021)/R for d in tips)
        den=self.density(Y)[0];face=np.asarray([2*self.labels[i][0]+int(self.labels[i][1]>0) for i in self.quad])
        self.neg_faces=face
        actual=np.bincount(face,weights=self.weights*np.maximum(0.,-den),minlength=6)
        target=np.bincount(face,weights=self.weights*np.maximum(0.,-self.refdensity),minlength=6)
        row['six_measured_negative_curvature_masses_and_initial']=np.stack((actual,target)).tolist()
        row['merit']+=.65*np.log1p(abs(actual-target)).sum()
        row['merit']+=.78*max(max(0.,r['maximum_position'][0]-.009)/R for r in records)
        row['merit']+=.30*max(max(0.,r['maximum_tangent'][0]-.103) for r in records)
        self.pose_key=key;self.pose_result=(row,pack)
        return self.pose_result
