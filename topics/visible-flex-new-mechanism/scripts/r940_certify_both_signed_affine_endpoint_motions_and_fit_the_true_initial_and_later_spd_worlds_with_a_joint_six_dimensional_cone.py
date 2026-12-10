"""Endpoint motion under two independently chosen positive world matrices."""
from pathlib import Path
from fractions import Fraction as F
from types import SimpleNamespace
import json
import numpy as np
from flint import arb,arb_mat
from actual_affine_initial_diameter import InitialGauge,root_enclosure
from true_odd_endpoint_witnesses import av,norm,forms,verified,world_marks,hull
from true_compact_disks_and_initial_diameter import displacement
from protect_tensor_peaks_and_move_actual_marked_periods import DEN
from coupled_affine_and_local_physical_cones import MATS,actual_matrix


def qmat(ticks):
    x,y,z,w=map(int,ticks)
    S=np.array([[0,-z,y],[z,0,-x],[-y,x,0]],object)
    I=np.array([[arb(int(i==j)) for j in range(3)] for i in range(3)],object)
    return I+(S*w+S@S)*(arb(2)/(x*x+y*y+z*z+w*w))


def bump(q,centers,radius,ticks):
    r=F(float(radius));out=np.array([arb(0) for _ in range(3)],object)
    for x,row in zip(centers,ticks):
        d=sum(((a-F(float(b))+F(1,2))%1-F(1,2))**2 for a,b in zip(q,x))
        if d<r*r:out+=np.array([arb(int(a)) for a in row],object)*(av((1-d/(r*r))**4)/DEN)
    return out


def transform_bounds(row,gain):
    Q,upper=root_enclosure(row,gain)
    A=np.array([[hull(arb(float(l)),arb(float(h))) for l,h in zip(u,v)] for u,v in zip(Q.l,Q.h)],object)
    inv=arb_mat(A.tolist()).inv()
    return A,np.array([[inv[i,j] for j in range(3)] for i in range(3)],object),upper


def marked_boxes(B,saved,root,labels,k):
    q=[(F(i//29,25),F(i%29,29)) for i in labels]
    raw=world_marks(SimpleNamespace(B=B),labels,k,[],raw_only=True)
    broad=np.load(root/'true_global_common_field_coefficients_and_whole_stress_rotation_paths.npz')
    local=np.load(root/'finite_world_cone_controls_relative_to_the_fixed_first_metric.npz')
    lrec=json.loads((root/'finite_world_cone_exchange_on_the_registered_return_and_its_immutable_first_metric.json').read_text())
    mixed=np.load(root/'integrable_affine_and_dual_displacement_controls_for_the_actual_first_metric.npz')
    mrec=json.loads((root/'physical_affine_and_local_displacement_fields_fitted_together_on_the_fixed_first_metric.json').read_text())
    if lrec['incoming_registration'] or int(mixed['incoming'])!=lrec['selected']:
        raise ArithmeticError('the certified labels require the original true registration')
    h=av(lrec['gains'][lrec['selected']]);m=av(mrec['gains'][mrec['chosen']])
    w=arb(int(local['global_gain'][k]))/DEN
    v=broad['ticks'][11].astype(object)
    v=np.array([[arb(int(x))/DEN for x in row] for row in v],object)
    dv=np.array([[arb(int(x))/DEN for x in row] for row in broad['ticks'][13]-broad['ticks'][11]],object)
    v+=h*w*dv
    R=qmat(broad['quaternion_ticks'][int(broad['choices'][11,0]),k])
    A,Ainv,Acap=transform_bounds(mixed['matrix'][k],m)
    ray=B.true_scales.ratio(0. if k==0 else 1.)
    nominal=max(abs(1/arb(f)-1).upper() for f in ray)
    result=[];tol=[]
    for i,u in enumerate(q):
        z=raw[i].copy();err=arb(0)
        for patch,coeff in zip(B.patches,saved['selected']):
            d=sum(((a-F(float(b))+F(1,2))%1-F(1,2))**2 for a,b in zip(u,patch.center))
            if d<F(float(patch.ell))**2:err+=displacement(coeff)
        z+=np.array([arb(0,err.upper()) for _ in range(3)],object)
        f=[]
        for a,b in broad['waves']:
            a,b=int(a),int(b);ks=a*a+b*b
            angle=2*arb.pi()*av(a*u[0]+b*u[1])
            sc=1/(2*arb.pi()*arb(ks).sqrt()*(1+arb(3)*ks/40))
            f.extend([angle.cos()*sc,angle.sin()*sc])
        z+=(np.array(f,object)@v)@R.T+h*bump(u,local['centers'],local['radius'],local['ticks'][k])
        result.append(z@A+(m*bump(u,mixed['centers'],mixed['radius'],mixed['world'][k]))@Ainv)
        tol.append((Acap*sum(abs(v).upper()**2 for v in raw[i]).sqrt()*nominal+arb('0.0000003')).upper())
    num=B.jets(0. if k==0 else 1.,np.array(q,float))[:,0]
    for z,row,margin in zip(result,num,tol):
        if any(abs(x-av(y)).lower()>margin for x,y in zip(z,row)):
            raise ArithmeticError('source and witnessed world positions disagree beyond the true scale enclosure')
    return np.asarray(result,object)


def contractions(M):
    return np.einsum('ij,kij->k',M,MATS)


class SignedAffine:
    def __init__(self,B,saved,root):
        self.records=[];self.exact_data=[];self.fail=[];self.audit=[];self.width=[];self.charge=float(B.cap)*1.00025*.3
        for sign,cert in zip((1,-1),B.proof['signed']):
            labels=list(map(int,cert['labels']))
            wt=np.asarray(cert['weights'],float);wt/=wt.sum()
            xy=np.array([(i//29/25,i%29/29) for i in labels])
            X=B.jets(0.,xy)[:,0];Y=B.jets(1.,xy)[:,0]
            X=X-wt@X;Y=Y-wt@Y
            S0=X.T@(wt[:,None]*X);S1=Y.T@(wt[:,None]*Y);C=Y.T@(wt[:,None]*X)
            val,eig=np.linalg.eigh(C@C.T)
            H=(eig*np.sqrt(np.maximum(val,1e-24)))@eig.T
            L0=S0-C.T@np.linalg.solve(H,C);L1=S1-H
            reverse=bool(sign*np.linalg.det(C)<0 and val[0]>1e-18)
            self.records.append((C,L0,L1,reverse))
            tests=[]
            for P0,P1 in [(np.eye(3),np.eye(3)),(actual_matrix(np.array([.011,-.008,.014,.003,-.006,.004])),
                                                  actual_matrix(np.array([-.014,.019,.006,-.007,.005,.003])))]:
                def root(P):
                    e,V=np.linalg.eigh(P)
                    return (V*np.sqrt(e))@V.T
                sv=np.linalg.svd(root(P1)@C@root(P0),compute_uv=False)
                true=np.trace(P0@S0+P1@S1)-2*sv.sum()+(4*sv[-1] if sign*np.linalg.det(C)<0 else 0.)
                low=np.trace(P0@L0+P1@L1)+(4*sv[-1] if reverse else 0.)
                v=np.linalg.eigvalsh(np.block([[P1,sv[-1]*np.eye(3)],[sv[-1]*np.eye(3),C@P0@C.T]]))[0]
                if low>true+2e-8 or abs(v)>2e-8:raise ArithmeticError('signed covariance cone failed its direct physical audit')
                tests.append([float(true),float(low),float(v)])
            self.audit.append(tests)
            try:
                a=marked_boxes(B,saved,root,labels,0);b=marked_boxes(B,saved,root,labels,-1)
                w=np.asarray([av(t) for t in cert['weights']],object);w=w/sum(w)
                self.exact_data.append((a,b,w,sign));self.fail.append(None)
                self.width.append([max(float(v.rad()) for v in a.flat),max(float(v.rad()) for v in b.flat)])
            except ArithmeticError as e:
                self.exact_data.append(None);self.fail.append(str(e));self.width.append(None)

    def cuts(self,c0,c1):
        rows=[];P0=actual_matrix(c0);P1=actual_matrix(c1)
        d2=self.charge**2
        for C,L0,L1,reverse in self.records:
            l0,l1=contractions(L0),contractions(L1)
            base=np.trace(L0+L1);cur=base+l0@c0+l1@c1
            if not reverse:
                rows.append((d2-cur,-l0,-l1,base-d2));continue
            t=(d2-cur)/4
            if t<=0:continue
            block=np.block([[P1,t*np.eye(3)],[t*np.eye(3),C@P0@C.T]])
            w,Q=np.linalg.eigh(block)
            if w[0]>=0:continue
            x,y=Q[:3,0],Q[3:,0];q=x@y
            if q>=0:raise ArithmeticError('negative eigenray is incompatible with positive diagonal blocks')
            Cy=C.T@y
            d0=contractions(np.outer(Cy,Cy))-.5*q*l0
            d1=contractions(np.outer(x,x))-.5*q*l1
            const=x@x+Cy@Cy+.5*q*(d2-base)
            rows.append((-w[0],-d0,-d1,const))
        return rows

    def certified(self,t0,t1,gain,cap):
        A=transform_bounds(t0,gain)[0];B=transform_bounds(t1,gain)[0]
        ans=[]
        for pair in self.exact_data:
            if pair is None:ans.append(arb(0));continue
            X,Y,w,sg=pair;zero=np.empty((len(X),3,0),object)
            K=forms(X@A,Y@B,zero,zero,w,sg)[:,:,0]
            lo,hi=0,10000000
            while lo+1<hi:
                m=(lo+hi)//2
                if verified(K,arb(m)*cap/10000000):lo=m
                else:hi=m
            ans.append(arb(lo)/10000000)
        return ans


class SignedGauge(InitialGauge):
    def __init__(self,B,data,p):
        super().__init__(B,data,p)
        self.motion=SignedAffine(B,data,p)
        self.receipts.append(dict(absolute_endpoint_enclosures=self.motion.fail,
                                  reversal=[a[3] for a in self.motion.records],endpoint_box_radii=self.motion.width,
                                  actual_covariance_check=self.motion.audit))
