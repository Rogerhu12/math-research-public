"""Correct one measured conical-port prediction in the physical nonnegative chart.

The input tensor is authenticated and reused. This module has no parameter
scan, CLI or workflow. All reported signs and roots are floating diagnostics.
"""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

import r938_algebraic_canonical_cones_on_an_actual_cubic_material as original


RECEIPT='dbaf5d72b797311bf7a390b83e8fe8c99d4bc99ff9dc45ae1bf5a9ee9ee61ad9'
TENSOR='4ed3f629c28e3cd4fb67f36a09452b8af7dadc9cc075d1a01a3843cb80ea08e1'
K=np.array([1.,2.,4.,6.,8.,10.])


def straight(z,L,d):
    y,v,a,b,h,g,P,G,ip,ih,height=z
    S=d+v*v
    w0=4*S*a-2*b*y*v; w1=(8*S-2*v*v)*b
    e0=b*G-S*a*b*b/4; e1=1.5*S*b**3
    return np.array([y+v*L,v,a+2*b*L,b,h+4*g*L,g,
        P+(4*G+y*v*b*b/2)*L+(4*S+v*v/4)*b*b*L**2,G+2*S*b*b*L,
        ip+w0*e0*L+(w0*e1+w1*e0)*L**2/2+w1*e1*L**3/3,
        ih+b*g*(w0*L+w1*L**2/2),height+L/(y*(y+v*L))])


def net(z):
    y,v,a,b,h,g,P,G,ip,ih,_=z
    H=4*(h+g);F=4*(P+G)
    disk=original.disk_cleared(y,v,a,H,H*P-F*h)
    return ip*H-F*ih+disk


class Chart:
    def __init__(self,mat,tol):
        self.mat=mat;self.tol=tol;self.pieces=[]
        for kind,curve in mat.blocks:
            if kind is not None:
                self.pieces.append((kind,None,None))
                continue
            def rhs(t,raw,curve=curve):
                speed,q=curve(t);v=raw.reshape(len(K),2,2)
                return (speed*K[:,None,None]*np.stack((v[:,1],q*v[:,0]),axis=1)).ravel()
            initial=np.tile(np.eye(2),(len(K),1,1))
            sol=solve_ivp(rhs,(0.,1.),initial.ravel(),method='DOP853',
                          rtol=tol,atol=tol*.003,max_step=.08)
            if not sol.success:raise ValueError(sol.message)
            self.pieces.append((None,curve,sol.y[:,-1].reshape(len(K),2,2)))

    def hom(self,L):
        dtype=np.result_type(*L,float)
        y=np.tile(np.eye(2,dtype=dtype),(len(K),1,1))
        for kind,_,matrix in self.pieces:
            if kind is None:y=matrix@y
            else:y[:,0]+=K[:,None]*L[kind]*y[:,1]
        return y

    def first_coefficients(self,xy):
        # Evaluation of the affine matrix coefficient uses no trial geometry.
        def H(z):return 2*np.sum(self.hom([xy[0],xy[1],z])[1,:,0])
        A=H(0.);B=H(1.)-A
        return A,B

    def lengths(self,xy):
        A,B=self.first_coefficients(xy)
        if abs(B)<1e-11*max(1.,abs(A)):raise ValueError('third-port chart has a small denominator')
        return np.array([xy[0],xy[1],-A/B])

    def admissible(self,L):
        return np.all(np.isfinite(L)) and np.all(L>=0.) and np.all(L<=self.mat.dimensions)

    def measure(self,xy,slope=False):
        xy=np.asarray(xy,float);L=self.lengths(xy)
        if not self.admissible(L):raise ValueError('eliminated point leaves the physical port box')
        H=self.hom(L);y,v=H[0,:,0];d=y*y-v*v
        H4=4*np.sum(H[2,:,0])
        if d<=0 or y<=0 or abs(H4)<1e-8:raise ValueError('physical sphere or fourth mode is singular')
        # Complex-step evaluates local analytic derivatives without subtracting
        # physical trajectories. The ODE evolves ordinary unscaled real tangent
        # columns, so the adaptive solver controls their size and error directly.
        step=1e-25
        Ls=np.zeros((3,2));ds=np.zeros(2)
        cols=3 if slope else 1
        if slope:
            for k,unit in enumerate(np.eye(2)):
                tagged=self.lengths(xy+1j*step*unit)
                yh,vh=self.hom(tagged)[0,:,0]
                Ls[:,k]=tagged.imag/step;ds[k]=(yh*yh-vh*vh).imag/step
        z=np.zeros((11,cols));z[[0,2,4],0]=1.
        for kind,curve,_ in self.pieces:
            if kind is not None:
                after=np.empty_like(z)
                after[:,0]=straight(z[:,0],L[kind],d)
                for k in range(cols-1):
                    after[:,1+k]=straight(z[:,0]+1j*step*z[:,1+k],
                        L[kind]+1j*step*Ls[kind,k],d+1j*step*ds[k]).imag/step
                z=after
                continue
            def rhs(t,raw,curve=curve):
                speed,q=curve(t);zz=raw.reshape(11,cols);out=np.empty_like(zz)
                out[:,0]=original.clear_rhs(zz[:,0],q,d)
                for k in range(cols-1):
                    out[:,k+1]=original.clear_rhs(zz[:,0]+1j*step*zz[:,k+1],q,d+1j*step*ds[k]).imag/step
                return (speed*out).ravel()
            iv=solve_ivp(rhs,(0.,1.),z.ravel(),method='DOP853',rtol=self.tol,atol=.003*self.tol,max_step=.08)
            if not iv.success:raise ValueError(iv.message)
            z=iv.y[:,-1].reshape(11,cols)
        N=float(net(z[:,0]));I=N/(d*d*H4)
        grads=[float(net(z[:,0]+1j*step*z[:,k+1]).imag/step) for k in range(cols-1)]
        return dict(I3=float(I),N3=N,physical_lengths=L.tolist(),H2=float(2*np.sum(H[1,:,0])),H4=float(H4),
                    d=float(d),cleared_gradient=grads,far_length_gradient=Ls[2].tolist() if slope else None,
                    restored_homogeneous_error=float(max(abs(z[0,0]-y),abs(z[1,0]-v),abs(4*(z[4,0]+z[5,0])-H4))))

    def segment_is_regular(self,left,right,direction):
        # For this single axis A,B are affine. Multiplication by B clears the
        # denominator in H4 and Y_e±V_e; each resulting numerator has degree
        # at most two. Same-sign Bernstein coefficients suffice throughout.
        vals=[]
        for t in (left,(left+right)/2,right):
            xy=t*direction;_,B=self.first_coefficients(xy)
            L=self.lengths(xy)
            if not self.admissible(L):return False
            h=self.hom(L);Y,V=h[0,:,0];H4=4*np.sum(h[2,:,0])
            vals.append([B,B*H4,B*(Y+V),B*(Y-V)])
        first,mid,last=np.array(vals)
        bern=np.stack([first,2*mid-(first+last)/2,last])
        oriented=bern*np.sign(first)
        return bool(np.all(oriented>2e-12*np.maximum(1.,np.max(abs(bern),axis=0))))


def one_returned_branch(summary,tensor,max_factor=32):
    raw=Path(summary).read_bytes()
    if hashlib.sha256(raw).hexdigest()!=RECEIPT:raise ValueError('different canonical port receipt')
    doc=json.loads(raw);spec=doc['coefficients'];path=Path(tensor)
    if (spec['sha256']!=TENSOR or path.name!=spec['name'] or hashlib.sha256(path.read_bytes()).hexdigest()!=TENSOR
            or doc['trial_count']!=1 or len(doc['all_lower'])!=1):
        raise ValueError('different tensor or returned candidate')
    if not 1<=max_factor<=64:raise ValueError('requested neighborhood is outside this one-corner correction')
    sel=doc['selected'];mat=original.Material(sel);proposal=np.asarray(doc['all_lower'][0]['deltas'],float)
    with np.load(path,allow_pickle=False) as arc:
        if (not np.array_equal(arc['angles'],sel['parameters']) or float(arc['beta'])!=sel['beta']
                or float(arc['recovery'])!=sel['recovery'] or abs(float(arc['old_canonical_cone'])-mat.cone)>3e-11
                or not np.allclose(arc['dimensions'],mat.dimensions,rtol=0,atol=3e-11)):
            raise ValueError('physical curved blocks differ from the saved polynomial')
        L=mat.lens(proposal);u=2*L/mat.dimensions-1
        predicted={key:float(original.eval3(arc[key],*u)) for key in ('H2','H4','N3')}
    budget=float(max_factor*np.max(abs(proposal)))
    result=dict(summary_sha256=RECEIPT,tensor_sha256=TENSOR,source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                increments=proposal.tolist(),saved_tensor_prediction=predicted,local_radial_budget=budget,
                new_tensor_grids=0,new_slices=0,old_material_paths_repeated=0,
                new_fifth_evaluations=0,candidates=[])
    xy=np.zeros(2);coarse=Chart(mat,5e-12);fine=Chart(mat,2e-13)
    centers=[c.measure(xy,True) for c in (coarse,fine)]
    result['corner']=centers
    f=centers[-1]['N3'];der=np.array(centers[-1]['cleared_gradient'])
    # Use the lower/upper coordinate corresponding to the strongest physical
    # first-order descent. This corrects one branch, not both axes or a grid.
    gain=-np.sign(f)*der
    if f==0 or np.sign(centers[0]['N3'])!=np.sign(f):
        result['status']='corner is zero or its two physical sign readings differ';return result
    k=int(np.argmax(gain))
    if gain[k]<=0:
        result['status']='no first-order descent in the two nonnegative lengths';return result
    if -np.sign(f)*centers[0]['cleared_gradient'][k]<=0:
        result['status']='corner directional signs differ upon refinement';return result
    direction=np.eye(2)[k];estimate=abs(f/der[k])
    result.update(chosen_axis=k,linear_step=float(estimate))
    # At most five distinct nonnegative radii within the archived neighborhood.
    # Explicitly include its outer end if a very small derivative step would
    # otherwise leave it unexamined.
    radii=np.unique(np.r_[np.minimum(estimate*np.array([.5,1.,2.,4.]),budget),budget])
    left=0.;right=None
    for rr in radii:
        if rr<=0:continue
        L=fine.lengths(rr*direction)
        if not fine.admissible(L):
            result['candidates'].append(dict(radius=float(rr),lengths=L.tolist(),physical=False));continue
        q=fine.measure(rr*direction);result['candidates'].append(dict(radius=float(rr),physical=True,trace=q))
        if np.sign(q['N3'])!=np.sign(f):
            confirm=coarse.measure(rr*direction)
            result['candidates'][-1]['coarser_N3']=confirm['N3']
            if (np.sign(confirm['N3'])==np.sign(q['N3']) and
                    all(chart.segment_is_regular(left,float(rr),direction) for chart in (coarse,fine))):
                right=float(rr);break
        elif np.sign(coarse.measure(rr*direction)['N3'])==np.sign(f):left=float(rr)
    if right is None:
        result['status']='no refinement-consistent physical bracket on the selected ray';return result
    def locate(chart):
        def residual(t):return chart.measure(t*direction)['N3']
        return brentq(residual,left,right,xtol=3e-14,rtol=2e-13)
    roots=[locate(c) for c in (coarse,fine)]
    chosen=fine.measure(roots[-1]*direction,True)
    L=np.asarray(chosen['physical_lengths']);delta=L-np.array([0.,0.,mat.cone])
    independent=original.direct(mat,delta,2e-13)
    result.update(status='local scalar crossing measured; independent reading reported',bracket=[left,right],
                  physical_axis_roots=roots,final=chosen,independent=independent,
                  cached_zero_port_I5=doc['independent_zero_port_fifth_check']['I5'])
    return result
