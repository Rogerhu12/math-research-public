"""Evaluate the certified shared-jet sphere in a material cylinder with its native/analytic hard openings."""
import numpy as np
from scipy.interpolate import BPoly,BSpline
from scipy.special import ellipeinc
from numpy.polynomial.legendre import leggauss

import r939_enclose_actual_path_vertices_on_the_certified_common_jet_initial_spindle_and_its_two_marked_hard_rims as path
import r939_continue_the_true_wide_center_sections_and_their_moving_spindle_donors_between_all_supplied_times_by_positive_widths_and_exact_two_jet_closure as cont
from r938_construct_one_complete_positive_radius_height_graph_between_the_true_nonround_polar_disk_and_larger_shoulder import cap_six

yaw=path.yaw
receiver=yaw.receiver
TAU=2*np.pi


class Source:
    def __init__(self,args,cfg):
        raw=yaw.receiver.op.prior.before.read(args.input/'native',cfg['native']['samples'])
        self.wide=receiver.old.ports.world.Wide(raw,2);self.ring=cfg['shifted']['ring']
        self.cut_s=raw['t'][self.ring];self.L=1.24;self.S=1.10;self.h=.69;self.H=1.44;self.cut=.83
        arc=yaw.outer.before.Archive(args.input/'enlarged_return')
        fam=arc.summary['families'][2];entry=next(e for e in fam['frames'] if e['time']==0.)
        cv=arc.member(entry['mirror_curve']);z=cv['z']
        if fam['parameters']['H0']!=self.H:raise ValueError('Wrong initial receiver family')
        s=receiver.Body.__new__(receiver.Body)
        s.zl,s.zr=z[0],z[-1];s.r=.30;s.L=s.zr-s.zl
        s.left=receiver.old.ports.Donor(self.wide,False,s.r)
        s.right=receiver.Uniform(self.S,self.h,self.H,self.cut,rolling=s.r)
        n,wt=leggauss(48);s.right.qx=(n+1)/2;s.right.qw=wt/2
        s.d=min(fam['parameters']['stop'],.5*(s.zr-s.right.O),.15*s.L)
        s.shapes=[receiver.base.Disk(),receiver.Rounded(0.,.27),receiver.Rounded(np.pi/4,.29)]
        knots=np.r_[np.zeros(6),[.065,.16,.29,.44,.60,.75,.89],np.ones(6)]
        s.spline=BSpline(knots,np.eye(len(knots)-6),5)
        s.weights=np.einsum('i,ijk->jk',yaw.outer.paid.audit.weights(0.),np.stack([arc.member(v['file'])['weights'] for v in fam['anchors']]))
        # The exact source chooses the same rational two-jet at each shared
        # radial knot; only the numerical evaluation converts its coefficients
        # to binary64. The edge correction uses the designated genuine donors.
        nets=[path.stitch.choose_widths(z,cv['c'][:,:,j])[0] for j in (0,1)]
        C=np.stack([np.array(a,dtype=float).T for a in nets],axis=-1)
        s.curve=BPoly(C,z)
        s.curve=cont.JoinedWidths(s,[type('Frozen',(),dict(zl=s.zl,zr=s.zr,curve=s.curve))()],[1.])
        self.center=s
        conv=np.array([1.,self.L,1.,self.L**2,self.L,1.])[:,None,None]
        def left(x,u):return conv*self.wide.raw(self.cut_s+self.L*x,u)
        def right(x,u):return conv*cap_six(self.S,self.h,self.H,self.cut+(1.-x)*self.L/self.S,u)
        self.left,self.right=left,right
        self.minimum_jac=float("inf")
        self.ctl=yaw.reg.mat.Material(left,right,.18,lock=.001,stop=.0017,ramp=.0017)
        alpha=np.arange(257)*TAU/257
        def height(W):
            n=np.cross(W[2],W[1]);n/=np.linalg.norm(n,axis=1)[:,None]
            return W[0,:,2]-.30*n[:,2]
        self.lo=height(left(0*alpha,alpha)).min()-.008
        self.hi=height(right(0*alpha+1,alpha)).max()+.012
        self.orbit=yaw.Orbit(s.center,.30,.18,self.lo,self.hi,27,49)

    def read(self,x,u):
        x,u=np.broadcast_arrays(x,u);x=x.ravel();u=u.ravel()
        W=np.empty((6,len(x),3));lo=x<=0;hi=x>=1;inside=~(lo|hi)
        if lo.any():W[:,lo]=self.left(x[lo],u[lo])
        if hi.any():W[:,hi]=self.right(x[hi],u[hi])
        if inside.any():
            ids=np.flatnonzero(inside)
            for k in range(0,len(ids),480):
                ix=ids[k:k+480];w,b,report=self.ctl.labels(x[ix],u[ix])
                self.minimum_jac=min(self.minimum_jac,report["minimum_material_jacobian"])
                if self.minimum_jac<=0:raise ArithmeticError("Initial-wide material chart reverses")
                V,info=self.orbit.evaluate(w[0],b[0]);W[:,ix]=yaw.compose(V,w,b)
        return W

    def grid(self,nr,nu,shift):
        # Material cuts are at x=0,1. Every retained hard cap and the
        # central waist have their own original geometry on both sides.
        x=np.unique(np.r_[(self.wide.grid[:self.ring+1]-self.cut_s)/self.L,
                          0.,.0006,.001,.0017,.004,.012,.026,.053,.94,.967,.987,.996,.9983,.999,.9995,
                          (np.arange(nr)+.363)/nr,1.,
                          1.+self.S*(self.cut-np.linspace(.004,self.cut,14))/self.L])
        u=(np.arange(nu)+shift)*TAU/nu
        xi,ui=np.meshgrid(x,u,indexing='ij')
        W=self.read(xi,ui).reshape(6,len(x),nu,3)
        # Center-plane waist circle has the same xy as the short straight strip.
        Z=W[:,0].copy();Z[0,:,2]=0;Z[1]=[0.,0.,self.L];Z[3:5]=0.
        return np.r_[x[0]-.01/self.L,x],u,np.concatenate((Z[:,None],W),axis=1)
