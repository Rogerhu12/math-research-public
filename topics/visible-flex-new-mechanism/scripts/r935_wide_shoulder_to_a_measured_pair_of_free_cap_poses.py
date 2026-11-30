"""Use the terminal cap placements of the rejected large material-motion trial on a new wide physical shoulder."""
from copy import copy
import numpy as np
from scipy.spatial.transform import Rotation
from r885_complete_named_scientific_operands import aid
from r935_independent_cap_axes_and_full_cartesian_wings import ramp
from r935_right_invariant_frame_with_free_cap_displacements import pose_jet,polar


class Wide:
    def __init__(self,parent,scale,span):
        self.raw=parent;self.S=parent.S;self.base=parent.base;self.book=parent.book;self.cohort=parent.cohort
        self.scale=float(scale);self.span=span;self.records=[]
        if self.cohort!='free body rates':raise ValueError('the measured large-frame trial is required')
        rec=parent.summary['trials'][0]
        if rec['accepted'] or rec['method']!='six free terminal body speeds 1':
            raise ValueError('unexpected natural first large-rate trial')
        start=np.asarray(rec['starting']);qbad=start+np.asarray(rec['step']).reshape(start.shape)
        self.old_scope=rec['scope']
        for side in (0,1):
            R0,t0=parent.end(side);R1,t1=self.S.basis.end(qbad[side]);r=R1@R0.T
            x,y,z,w=Rotation.from_matrix(r).as_quat();q=np.array([w,x,y,z])
            if q[0]<0:q=-q
            q0=np.array([1.,0.,0.,0.]);r=polar(q,q)/(q@q);v=t1-r@t0
            self.records.append(dict(q=q,v=v,q0=q0,rejected_R=R1,rejected_t=t1))
    def tag(self):return ['one broad shoulder to the measured high-displacement cap endpoints',
                           self.raw.tag(),self.scale,self.span,[aid(r['q']) for r in self.records]]
    def added(self,s):
        a=self.records[s];q=a['q0']+self.scale*(a['q']-a['q0']);return q,self.scale*a['v']
    def end(self,s):
        R0,t0=self.raw.end(s);q,v=self.added(s);r=polar(q,q)/(q@q)
        return r@R0,r@t0+v
    def check(self):
        out=[]
        for s,h in enumerate(self.records):
            R,t=self.end(s);out.append(dict(measured_axis_error_vs_large_trial=float(np.max(abs(R-h['rejected_R']))),
                                           origin_distance_vs_large_trial=float(np.linalg.norm(t-h['rejected_t']))))
        return dict(scale=self.scale,terminal_pose_comparisons=out,old_full_rate_rejected_scope=self.old_scope)
    def mesh(self,g,beta):
        C=copy(self.raw.mesh(g,beta))
        y=np.ones(len(C.Y));y[C.waist]=0.;y[C.core]=g.y[C.iy[C.core]];C.Y=C.Y.copy()
        for s,a in enumerate(self.records):
            i=np.flatnonzero(C.bottom==bool(s));h=self.scale*ramp(y[i],*self.span)
            q=a['q0']+h[:,:1]*(a['q']-a['q0']);dq=h[:,1:2]*(a['q']-a['q0']);d2=h[:,2:]*(a['q']-a['q0'])
            R,Ry,Ryy=pose_jet(q,dq,d2);X=C.Y[i].copy()
            mat=lambda l,x:np.einsum('nij,nj->ni',l,x)
            Y=np.einsum('nij,nkj->nki',R,X);Y[:,1]+=mat(Ry,X[:,0])
            Y[:,3]+=mat(Ryy,X[:,0])+2*mat(Ry,X[:,1]);Y[:,4]+=mat(Ry,X[:,2])
            Y[:,[0,1,3]]+=h[:,:,None]*a['v']
            C.Y[i]=Y
        C.seam*=np.sqrt(3.)
        # The outer physical Cloud will replace normals, Gram, triangles' positions and all caps.
        return C
