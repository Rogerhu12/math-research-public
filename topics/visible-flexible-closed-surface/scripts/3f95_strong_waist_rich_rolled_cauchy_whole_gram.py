"""Residual Gram certificate using exact seam-frame identities and a translation of Hermite controls."""
import argparse
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path
import importlib.util
import numpy as np
from mpmath import iv


def load(name):
    path = Path(__file__).with_name(name + '.py')
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


base = load('3f95_r262_waist_rolled_refined_bound')
ang = base.angular
I = ang.as_iv
BUDGET = Q(15, 10**15)


def dot(a, b):
    return np.sum(a * b, axis=-1)


full=load('3f95_strong_waist_rich_revolution_gram')


class FittedMetric:
    def __init__(self,ref,upper):
        ep,gp,_,_=full.D.flat(ref,upper)
        def coefficient(a):
            lo,hi=Q(float(a.l)),Q(float(a.h))
            return iv.mpf([I(lo).a,I(hi).b])
        self.e=[100*coefficient(a) for a in ep]
        self.g=[coefficient(a) for a in gp]
    def __call__(self,r):
        v=(r-I(Q(51,50)))*10
        return base.poly(self.e,v),base.poly(self.g,v)


def check(path,frame,stations,metric,rb):
    n = 8192
    T, e, A, eu, Au = frame[0]
    angular_error = np.array(frame[2])
    if np.any(angular_error >= [2e-15, 2e-15, 4e-15, 2e-15, 2e-14]) or frame[3] > 1e-15:
        raise ValueError('Seam frame or root uncertainty')
    if any(np.max(abs(x)) > bound for x, bound in zip((T,e,A,eu,Au),(1.01,1.01,1.,1.2,5.))):
        raise ValueError('Unexpected real seam frame')
    with np.load(path, allow_pickle=False) as z:
        coeff, rr = z['coeff'], [Q(float(r)) for r in z['radii']]
    if coeff.dtype != np.complex128 or not np.all(np.isfinite(coeff)) or not np.all(coeff[0] == 0):
        raise ValueError('Incomplete clamped physical correction')
    kmax = coeff.shape[2] - 1
    if kmax > 144 or len(rr)<2 or coeff.shape != (len(rr),3,kmax+1,3) or np.max(abs(coeff)) >= .9:
        raise ValueError('Fourier cap')
    r0=Q(51,50)
    if not r0<rb<=Q(107,100):raise ValueError('outside fitted radial cap')
    if (float(rr[0]),float(rr[-1])) != (float(r0),float(rb)):
        raise ValueError('Radial endpoints')
    rr[0],rr[-1] = r0,rb
    if min(b-a for a,b in zip(rr,rr[1:])) <= Q(1,2500):
        raise ValueError('Radial width')
    k = np.arange(kmax+1)
    roots = frame[1][np.arange(n)[:,None] * k[None,:] % n].copy()
    roots[:,1:] *= 2
    # T.e_u=1, A.T=0, e.e_u=0 and |e_u|^2-1+r0 T.A_u=0.
    e2 = dot(A,A)[:,None]
    f2 = (.5*dot(e,Au) + dot(A,eu))[:,None]
    f3 = (.5*dot(A,Au))[:,None]
    g3 = dot(eu,Au)[:,None]
    g4 = (.25*dot(Au,Au))[:,None]
    peak = np.zeros(3)
    amplitude = np.zeros(2)
    roundoff = np.zeros(2)
    max_correction = np.zeros(2)
    max_frame_velocity = 0.
    gmin=Q(10);gmax=Q(0);reference_error=Q(0)
    for i in range(len(rr)-1):
        width = I(rr[i+1]-rr[i])
        span=iv.mpf([I(rr[i]).a,I(rr[i+1]).b])
        ef,gf=metric(span)
        gmin=min(gmin,Q(float(np.nextafter(float(ef.a),-np.inf))),Q(float(np.nextafter(float(gf.a),-np.inf))))
        gmax=max(gmax,Q(float(np.nextafter(float(ef.b),np.inf))),Q(float(np.nextafter(float(gf.b),np.inf))))
        if gmin<Q(9,10) or gmax>2:raise ValueError('whole relative metric eigenvalue cap')
        ctrl = coeff[i:i+2].reshape(6,kmax+1,3).copy()
        # H0+H3=1. Set the fourth control to the true difference instead of
        # dividing two nearly equal endpoint corrections independently by width.
        ctrl[3] -= ctrl[0]
        ab = abs(ctrl.real) + abs(ctrl.imag)
        sums = np.max(2*ab.sum(axis=1),axis=1)*(1+1e-12)+1e-280
        sums_k = np.max(2*(ab*k[None,:,None]).sum(axis=1),axis=1)*(1+1e-12)+1e-280
        W,L,target = [],[],[]
        for t, shapes in stations:
            r = I(rr[i]) + width*t
            l,lr = ang.pair(r-I(r0))
            E,G = metric(r)
            ae,ae_rad = ang.pair(E-1)
            ag,ag_rad = ang.pair(G-r*r)
            reference_error=max(reference_error,Q(float(ae_rad)),Q(float(ag_rad)))
            if lr > 5e-17 or reference_error>Q(1,10**5) or ang.pair(G)[0]>1.999:
                raise ValueError('True metric cap')
            L.append(l);target.append([ae,ag])
            pair_weights=[]
            for j, raw in enumerate(shapes):
                shape=list(raw)
                shape[0]=iv.mpf(1-j)
                w=np.array([ang.pair(z * width**(a%3-j)) for a,z in enumerate(shape)])
                bounds=sums if j==1 else sums_k
                amplitude[j]=max(amplitude[j],(abs(w[:,0])+w[:,1])@bounds)
                # Six complex linear weights, rounded fourth control difference
                # and one multiplication by ik for the angular derivative.
                roundoff[j]=max(roundoff[j],(w[:,1]+3e-15*abs(w[:,0]))@bounds)
                pair_weights.append(w[:,0])
            W.append(pair_weights)
        if max(amplitude)>=.05 or max(roundoff)>=2e-16:
            raise ValueError(('Recentered Fourier cap',amplitude,roundoff))
        C=np.einsum('naj,jkc->nakc',np.array(W),ctrl,optimize=False)
        vc=C[:,1].transpose(1,0,2).reshape(kmax+1,-1)
        uc=(C[:,0]*(1j*k)[None,:,None]).transpose(1,0,2).reshape(kmax+1,-1)
        shape=(n,len(W),3)
        v=base.distributed_product(roots,vc).reshape(shape)
        u=base.distributed_product(roots,uc).reshape(shape)
        max_correction=np.maximum(max_correction,[np.max(abs(v)),np.max(abs(u))])
        l=np.array(L)[None,:]
        l3d=l[:,:,None]
        V=e[:,None,:]+l3d*A[:,None,:]
        U=float(r0)*T[:,None,:]+l3d*eu[:,None,:]+(.5*l3d*l3d)*Au[:,None,:]
        max_frame_velocity=max(max_frame_velocity,np.max(abs(V)),np.max(abs(U)))
        if max(max_correction)>.025 or max_frame_velocity>1.1:
            raise ValueError('Real tangent cap')
        ae,ag=np.array(target).T
        p=l*l*e2-ae+2*dot(V,v)+dot(v,v)
        q=l*l*(f2+l*f3)+dot(V,u)+dot(U,v)+dot(u,v)
        h=l*l*l*(g3+l*g4)-ag+2*dot(U,u)+dot(u,u)
        peak=np.maximum(peak,[np.max(abs(p)),np.max(abs(q)),np.max(abs(h))])
    if not np.all(np.isfinite(peak)):
        raise ValueError('Nonfinite result')
    K=1536
    tail=Q(1,10**19)
    if 2*iv.mpf(10)**58*iv.exp(-I(Q(3,25))*(K+1))/(1-iv.exp(-I(Q(3,25))))>=I(tail):
        raise ValueError('Analytic material-angle tail')
    pi=Q(22,7)
    br=1/(1-(10*pi/40)**2/2)
    bu=1/(1-(K*pi/n)**2/2)
    entries=[br*(bu*(Q(float(m))+BUDGET+reference_error+tail)+tail) for m in peak]
    upper=max(entries[0]+entries[1],entries[1]+entries[2])/gmin
    lower=max(Q(0),max(Q(float(m)) for m in peak)-BUDGET-reference_error)/gmax
    return dict(field=hashlib.sha256(path.read_bytes()).hexdigest(),mode=kmax,
                integration_sites=[len(rr)-1,len(stations),n],target_radius_error=str(reference_error),g_lower=str(gmin),g_upper=str(gmax),angular_cutoff=K,upper=float(upper),lower=float(lower),
                exact_upper=str(upper),exact_lower=str(lower),entry_peaks=peak.tolist(),
                coefficient_envelopes=amplitude.tolist(),hermite_errors=roundoff.tolist(),
                correction_component_bounds=max_correction.tolist(),frame_velocity=max_frame_velocity,
                sample_budget=str(BUDGET))



if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('reference',type=Path);p.add_argument('archive',type=Path)
    p.add_argument('--end',type=Q,default=Q(1069,1000));p.add_argument('--arc',type=int,default=32768)
    p.add_argument('--sides',nargs='+',choices=['upper','lower'],default=['upper','lower'])
    o=p.parse_args()
    ref=full.T.Coeff(o.reference,o.arc);full.C.exact_at(ref.arc)
    with np.load(o.reference,allow_pickle=False) as z:
        k=len(ref.ks);co=z['c'].reshape(ref.n+ref.mult-2,2*k+1,3)
        if np.any(co[:,:k+1,1]!=0) or np.any(co[:,k+1:][:,:,[0,2]]!=0):raise ValueError('target lacks signed mirror symmetry')
    original=json.loads((o.archive/'geometry.json').read_text())
    frame=ang.angular(8192);stations=base.samples(20)
    for side in o.sides:
        top=side=='upper'
        row=next(i for i in original if i['upper']==top)
        field=o.archive/side/f"rolled-m{row['actual_modes']}.npz"
        if row['target']!=ref.sha or row['actual_reference']!=hashlib.sha256(o.reference.read_bytes()).hexdigest() or row['archive']!=hashlib.sha256(field.read_bytes()).hexdigest():
            raise ValueError('wrong actual position/metric pair')
        report=check(field,frame,stations,FittedMetric(ref,top),o.end)
        report.update(target=ref.sha,upper_sheet=top,source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
        (o.archive/(side+'-continuous.json')).write_text(json.dumps(report))
        print(json.dumps(report),flush=True)
