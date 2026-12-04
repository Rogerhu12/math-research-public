"""Two nonnegative radial fields enforce the positive-latitude sign on both changed mirrors."""
from math import comb
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import BSpline
from scipy.optimize import linprog
import r938_replace_both_excluded_wide_mirror_meridians_by_cartesian_curves_with_one_true_common_arclength as plane


def bisect_controls(c,levels):
    p=np.asarray(c)[None]
    for _ in range(levels):
        row=p;left=[];right=[]
        while row.shape[1]>0:
            left.append(row[:,0]);right.append(row[:,-1]);row=(row[:,:-1]+row[:,1:])/2
        p=np.stack((np.stack(left,axis=1),np.stack(right[::-1],axis=1)),axis=1).reshape(-1,*p.shape[1:])
    return p


class ChangingPair:
    def __init__(self,controls,old_parameters,roots,sign,E,options):
        self.E=np.asarray(E);self.opt=options;self.degree=options['position_degree'];self.m=self.degree-5
        self.sign=sign;self.center=[];self.ray=[]
        old_m=4*(len(controls[0])-6)
        self.original_height=old_parameters[old_m];self.original_extra=old_parameters[old_m+1]
        for q,r,sig in zip(controls,roots,sign,strict=True):
            chord=q[-1]-q[0];normal=sig*chord[[1,0]]*np.array([-1.,1.])/np.linalg.norm(chord)
            b=np.zeros((7,2));b[3]=(64/comb(6,3))*normal
            b=plane.elevate(b,self.degree)
            self.ray.append(b);self.center.append(plane.elevate(q,self.degree)-r*b)
        self.shift=plane.elevate(np.r_[np.zeros(3),np.ones(3)][:,None],self.degree).ravel()
        knots=np.ascontiguousarray(options['radial_knots'])
        self.knots=np.r_[[0.]*3,knots,[1.]*3];self.ncoef=len(self.knots)-4;self.nr=2*(self.ncoef-2)
        self.Bs=BSpline(self.knots,np.eye(self.ncoef),3,extrapolate=False)
        self.ng=4*self.m+2
        if not knots[0]==0 or not knots[-1]==1 or np.any(np.diff(knots)<=0):raise ValueError('Invalid positive field knots')

    def prepare(self,y,layout):
        n,order,npan,gorder=layout;quad=plane.Arclength(npan,gorder)
        cc=[a.copy() for a in self.center];cy=y[:-2].reshape(2,self.m,2)
        for i in range(2):
            cc[i][3:-3]+=cy[i];cc[i][:,1]+=y[-2]*self.shift
        L,curves,roots=quad.common(cc,self.ray,self.original_extra+y[-1],self.opt['smooth_max'])
        g,w=leggauss(order);g=(1+g)/2;w=w/2
        edge=np.arange(n+1)/n;nodes=((np.arange(n)[:,None]+g)/n).ravel();x=np.r_[edge,nodes]
        axes=[quad.evaluate(c,L,x) for c in curves]
        f=np.stack([v['curvature'] for v in axes]);F=f[0]*f[1]
        # Normalization is positive. Therefore f0*f1 <= 0 gives p_ss >= 0
        # for every pair of nonnegative spline fields, over the continuous band.
        signed=F/np.hypot(F,self.opt['sign_scale'])
        end=np.array([0,n]);fe=F[end]
        if min(fe)<=0:raise ValueError('The two stored positive end products changed')
        ze=self.E[[2,5]]/fe
        we=np.maximum(ze/signed[end],0)+self.opt['endpoint_bias'];qe=we*signed[end]-ze
        coeff=self.Bs(x);inside=coeff[:,1:-1]
        fixed=(coeff[:,[0,-1]]@we)*signed-coeff[:,[0,-1]]@qe
        Z=np.column_stack((fixed,inside*signed[:,None],-inside));acc=F[:,None]*Z
        h=L/n;AQ=acc[n+1:].reshape(n,order,-1)
        dv=h*np.einsum('j,ijk->ik',w,AQ)
        vv=np.vstack((np.zeros(acc.shape[1]),np.cumsum(dv,axis=0)));vv[:,0]+=self.E[1]
        dp=h*vv[:-1]+h*h*np.einsum('j,ijk->ik',w*(1-g),AQ)
        pp=np.vstack((np.zeros(acc.shape[1]),np.cumsum(dp,axis=0)));pp[:,0]+=self.E[0]
        for d in axes:
            for k in ('position','normal','tangent','curvature','original_parameter'):d[k]=d[k][:n+1]
        full=np.stack((pp,vv,acc[:n+1]),axis=1)
        pieces=[bisect_controls(c,self.opt['position_subdivision']) for c in curves]
        hull=np.concatenate([np.linalg.norm(s,axis=2).max(axis=1) for s in pieces])
        return dict(length=L,controls=np.stack(curves),roots=roots,n=n,meridians=axes,height=self.original_height+y[-2],
                    coefficients=full,Z=Z[:n+1],radius_control_maxima=hull,positive_endpoint_W=we,positive_endpoint_Q=qe,
                    normalized_product=signed[:n+1],factors=f[:,:n+1],final_moment_matrix=full[-1,:2,:])

    def state(self,geometry,z):
        C=np.r_[1.,z]
        p=geometry['coefficients']@C
        return dict(length=geometry['length'],controls=geometry['controls'],roots=geometry['roots'],
                    n=geometry['n'],meridians=geometry['meridians'],physical=p,
                    z_on_nodes=geometry['Z']@C,moment_gap=p[-1,:2]-self.E[3:5],
                    W=np.r_[geometry['positive_endpoint_W'][0],z[:self.nr//2],geometry['positive_endpoint_W'][1]],
                    Q=np.r_[geometry['positive_endpoint_Q'][0],z[self.nr//2:],geometry['positive_endpoint_Q'][1]])

    def moment_projection(self,g,prior,relax=False,target_z=None):
        # Minimize an infinity correction to the free controls. For the first
        # seed also approximate the *old* multiplier in value, never its wrong-sign constraint.
        n=self.nr;M=g['final_moment_matrix'];goal=self.E[3:5]-M[:,0]
        cap=self.opt['multiplier_max'];eye=np.eye(n);extra=2 if relax else 1
        rows=[];right=[]
        def upper(A,eta,v):
            A=np.atleast_2d(A);D=np.zeros((len(A),extra));D[:,0]=eta
            rows.extend(np.column_stack((A,D)));right.extend(np.atleast_1d(v))
        if target_z is not None:
            Z=g['Z'];upper(Z[:,1:],-1.,target_z-Z[:,0]);upper(-Z[:,1:],-1.,Z[:,0]-target_z)
        else:
            upper(eye,-1.,prior);upper(-eye,-1.,-prior)
        Aeq=np.column_stack((M[:,1:],np.zeros((2,extra))));eq=goal.copy()
        if relax:
            d=np.eye(2)
            for sign in (1.,-1.):
                aug=sign*Aeq.copy();aug[:,-1]=-1.;rows.extend(aug);right.extend(sign*eq)
            Aeq=None;eq=None
        cost=np.r_[np.full(n,1.e-6),1.,[500.] if relax else []]
        result=linprog(cost,A_ub=np.asarray(rows),b_ub=right,A_eq=Aeq,b_eq=eq,
              bounds=[(0.,cap)]*n+[(0,None)]*extra,method='highs')
        return (result.x[:n] if result.success else None,dict(success=bool(result.success),message=result.message,
              correction=float(result.x[n]) if result.success else None,
              relaxed=relax,moment_residual=(M[:,0]+M[:,1:]@result.x[:n]-self.E[3:5]).tolist() if result.success else None))
