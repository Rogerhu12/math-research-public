"""Enclose the true Codazzi end fluxes from the small spindle circle without inverting its angle."""
import argparse
import hashlib
import json
import time
import traceback
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from flint import arb,fmpq,ctx


def ar(x):
    q=F(x);return arb(fmpq(q.numerator,q.denominator))


def bound_pair(r):
    return dict(interval=str(r),lower=str(r.lower()),upper=str(r.upper()))


def hard_fourier(P,panels,modes):
    pi=arb.pi();a=ar('.6');h=ar('.94');S=ar('.35');v=ar('.8')
    delta=ar(F(1,2**38))
    # p''=-Kp with 0<=K<=S^-2 and p' positive decreasing across the tiny taper.
    P0=(S*a).lower().union((S*a+v*delta).upper());ratio=P0/P
    vp=(v-delta*P0/S**2).lower().union(v.upper())
    de=ar('0.00005');dm=ar('0.00002')
    ell_error=(-de).union(de);m_error=(-dm).union(dm)
    Z=[arb(0) for _ in modes];V=[arb(0) for _ in modes]
    for j in range(panels):
        alpha=pi*ar(F(j,2*panels)).lower().union(ar(F(j+1,2*panels)).upper())
        sn,co=alpha.sin(),alpha.cos();y=sn**2;d2=1-a*a*y;b2=1-h*h*a*a*y
        d,b=d2.sqrt(),b2.sqrt()
        el=(b/(S*h*d)*v**2*y+h*d/(S*b)*(1-y))/d2
        D=h**2*d2**2+v**2*(1-h**2)*y
        beta_disk=-(1-h**2)*v*sn*co/D
        ell=el+ell_error;m=beta_disk*el+m_error
        if not ell>0:raise ValueError('Lost positive angular trace')
        beta=m/ell
        sig=(1-ratio**2)/(ratio+(1+beta**2*(1-ratio**2)).sqrt())
        gamma=(-beta*sig/(ratio+sig)).atan();u=alpha+gamma/vp
        z=-P0*(ell**2+(1-ratio**2)*m**2).sqrt()
        mix=P0**2*m
        for kidx,k in enumerate(modes):
            Z[kidx]+=z*(k*u).cos()/panels
            V[kidx]-=mix*(k*u).sin()/panels
    return dict(panels=panels,P0=bound_pair(P0),v0=bound_pair(vp),Z_real=[bound_pair(w) for w in Z],
                V_imag=[bound_pair(w) for w in V])


def finite_trace(path,P,modes):
    with np.load(path,allow_pickle=False) as f:
        uu=np.mod(f['material_u'][-1],2*np.pi);ix=np.argsort(uu,kind='stable');u=uu[ix]
        W=f['material_six'][:,-1][:,ix];p=float(P)
        n=np.cross(W[2],W[1]);n/=np.linalg.norm(n,axis=1)[:,None]
        z=np.sum(n*W[5],axis=1)/p;m=p*np.sum(n*W[4],axis=1)
        gap=np.diff(np.r_[u,u[0]+2*np.pi]);w=(gap+np.roll(gap,1))/(4*np.pi)
        coeff=np.exp(-1j*np.outer(modes,u))@(w[:,None]*np.stack((z,m),axis=1))
        return dict(angles=len(u),maximum_gap=float(max(gap)),minimum_gap=float(min(gap)),
            Z_real=coeff[:,0].real.tolist(),Z_imag=coeff[:,0].imag.tolist(),
            V_real=coeff[:,1].real.tolist(),V_imag=coeff[:,1].imag.tolist())


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','parent','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());op=cfg['operator'];ctx.prec=op['bits']
    out=args.out;out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    result=dict(status='load',certificates=[],finite=[],old_optimizations=0,old_radial_cells=0,old_ODE=0)
    def save():
        result['elapsed_ns']=time.perf_counter_ns()-start;f=out/'flux.tmp'
        f.write_text(json.dumps(result,allow_nan=False)+'\n');f.replace(out/'summary.json')
    try:
        files=[]
        for pin in cfg['files']:
            path=args.parent/pin.get('as_name',pin['name'])
            with path.open('rb') as fd:
                if path.stat().st_size!=pin['bytes'] or hashlib.file_digest(fd,'sha256').hexdigest()!=pin['sha256']:raise ValueError('Source object mismatch')
            files.append(path)
        exact=json.loads(files[0].read_bytes());previous=json.loads(files[1].read_bytes())
        if cfg['files'][0]['sha256']!='62777038c4accc6a25a8f57e6adb60521aff23dea62c9709b198e964ed26ed77' or previous['fixed_metric']!=cfg['files'][0]['sha256']:
            raise ValueError('The registered true cap or mean-window source differs')
        P=F(exact['P']);modes=op['modes']
        if modes[0]!=0 or any(k%2 or k<0 for k in modes) or not ar('.43')<ar(P)<ar('.70'):raise ValueError('Wrong marked circle')
        result.update(P=str(P),modes=modes,baseline_status=previous['status']);save()
        for count in op['partitions']:
            result['certificates'].append(hard_fourier(ar(P),count,modes));save()
        q=result['certificates'][-1]['Z_real'][0]
        precise=arb(q['lower']).union(arb(q['upper']))
        results=[]
        for old in previous['radial_gauss_hull']:
            if old['excluded'] or not old['passes']:continue
            permitted=arb(old['passes'][-1]['right'])
            gap=max((precise.lower()-permitted.upper()).lower(),(permitted.lower()-precise.upper()).lower())
            results.append(dict(cells=old['radial_cells'],old_right=str(permitted),separation_lower=str(gap),excluded=bool(gap>0)))
        result['previous_mean_windows']=results;save()
        for path in files[2:]:
            result['finite'].append(finite_trace(path,P,modes));save()
        result.update(status='true_ruled_spindle_fluxes_enclosed',scope='Real angular flux and imaginary mixed flux in the original bridge labels are enclosed for every named mode. The other components vanish by reflection. Numerical edge quadratures use only the saved finite maps. No old Cauchy problem, shape direction or radial inclusion was recomputed.');save()
    except Exception as err:
        result.update(status='failed',error=str(err),traceback=traceback.format_exc());save();raise

if __name__=='__main__':main()
