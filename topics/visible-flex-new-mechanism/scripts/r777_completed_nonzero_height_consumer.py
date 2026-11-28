"""Compensated latitude mean from a naturally completed and hash-bound R773 state.

The finite path/angle quadrature and all its implicit derivatives use the same
literal function. This is a conditional consumer, without a separate workflow.
No old modes, transfer, Jacobian, or trial are recomputed.
"""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

from r689_continuous_native_field_balls_20261128 import public_only
from r745_completed_source_and_paid_units import Donor
from r773_true_double_valley_height_space import Space, matter, mesh


def sha(path):
    with path.open('rb') as raw:
        return hashlib.file_digest(raw, 'sha256').hexdigest()


def coefficients(space, prepared, x):
    """The literal nonzero body and native marker fields, before the large tilt lift."""
    body = x[8:].reshape(len(space.ids), 2*space.k+1)
    result = np.einsum('drb,bk->drk',prepared['b'],body)
    for m,j in enumerate((2,3)):
        peak,cut = prepared['peak'][m],prepared['cut'][m]
        coefficient = x[6+m]/peak - (prepared['bc'] @ body[:,2*j-1])/cut/peak
        result[:,:,2*j-1] += coefficient*prepared['mode'][m]
    mean = result[:,:,0].copy() + x[3]*prepared['chi']
    return result[:,:,1:], mean


def trig_jets(coeff, phi):
    k = coeff.shape[-1]//2
    freq = np.arange(1,k+1)
    phase = freq[:,None]*phi
    c,s = np.cos(phase),np.sin(phase)
    def at(d,p):
        co,si = coeff[d,::2],coeff[d,1::2]
        if p==0:
            return co@c + si@s
        if p==1:
            return (-co*freq)@s + (si*freq)@c
        return (-co*freq**2)@c + (-si*freq**2)@s
    return at


class Latitude:
    def __init__(self, r, w, wp, tilt, coeff, nphi, npath):
        self.r,self.w = r,w
        m = np.hypot(1.,w)
        mp = w*wp/m
        tau,taur,taurr = tilt
        c = np.sqrt(1-tau*tau)
        cr = -tau*taur/c
        hstar = w*c/m
        hsprime = wp*c/m**3 + w*cr/m
        phi = np.arange(nphi)*(2*np.pi/nphi)
        fc,fs = np.cos(phi),np.sin(phi)
        self.hstar,self.hstar_prime,self.m,self.mp = hstar,hsprime,m,mp
        self.qstar = (w*c-tau*fc)/m
        self.qstar_r = (wp*c+w*cr-taur*fc)/m - self.qstar*mp/m
        self.vstar = tau*fs
        self.vstar_r = taur*fs
        self.ss = (c+w*tau*fc)/m
        self.ss_r = (cr+(wp*tau+w*taur)*fc)/m-self.ss*mp/m
        self.source_ok = np.min(self.ss)>0.
        self.starforce = w*self.ss/m
        self.starforce_r = wp*self.ss/m + w*self.ss_r/m - self.starforce*mp/m
        G = trig_jets(coeff,phi)
        self.a0 = (G(1,0)-r*taur*fc)/m
        self.av = (G(1,1)+r*taur*fs)/m
        self.a0r = (G(2,0)-(taur+r*taurr)*fc)/m-self.a0*mp/m
        self.avr = (G(2,1)+(taur+r*taurr)*fs)/m-self.av*mp/m
        self.b = G(0,1)/r
        self.bv = G(0,2)/r
        self.br = (G(1,1)-self.b)/r
        self.bvr = (G(1,2)-self.bv)/r
        x,ww = np.polynomial.legendre.leggauss(npath)
        self.t = ((1+x)/2)[:,None]
        self.weights = ww/2

    def residual(self,delta):
        a=self.a0+delta
        b,av,bv=self.b,self.av,self.bv
        p=self.starforce*a
        e=(a*a+b*b)/self.m + a*bv-av*b
        sq=self.ss*self.ss-2*(self.qstar*a+self.vstar*b)-(a*a+b*b)
        if not self.source_ok or np.min(sq)<=0:
            return None
        t=self.t
        qs=self.qstar+t*a
        vs=self.vstar+t*b
        ss=self.ss*self.ss-2*t*(self.qstar*a+self.vstar*b)-t*t*(a*a+b*b)
        if np.min(ss)<=0:
            return None
        num=p+t*e
        den=np.sqrt(ss)*ss
        z=num/den
        # Exact h derivative of this finite quadrature, with h=hstar+delta.
        dh=(self.starforce+t*(2*a/self.m+bv)+3*num*t*qs/ss)/den
        # Exact r derivative at fixed delta. The varying reference, m and every
        # supplied angular field are differentiated before the implicit division.
        ar,br=self.a0r,self.br
        pr=self.starforce_r*a+self.starforce*ar
        er=(2*(a*ar+b*br)/self.m-(a*a+b*b)*self.mp/self.m**2
            + ar*bv+a*self.bvr-self.avr*b-av*br)
        ssr=(2*self.ss*self.ss_r
             -2*t*(self.qstar_r*a+self.qstar*ar+self.vstar_r*b+self.vstar*br)
             -2*t*t*(a*ar+b*br))
        dr=(pr+t*er-1.5*num*ssr/ss)/den
        return tuple(float(self.weights @ arr.mean(axis=1)) for arr in (z,dh,dr))

    def values(self,delta):
        # Independent evaluated continuous formulas at nodes, kept distinct from
        # the derivative of the finite path quadrature above.
        a=self.a0+delta
        sq=self.ss*self.ss-2*(self.qstar*a+self.vstar*self.b)-(a*a+self.b*self.b)
        guard=self.starforce+a/self.m+self.bv
        return float(np.min(sq)),float(np.min(guard)),float(np.max(np.abs(a))),float(np.max(np.abs(self.b)))

    def solve(self,previous):
        if not self.source_ok:
            return None,'reference_projection'
        # Sufficient pointwise increasing-branch criterion at the sampled nodes.
        # Bracket sizes stay on the real w scale, including far below epsilon.
        corner=float(np.max(-self.m*(self.starforce+self.bv)-self.a0))
        initial=max(self.w,abs(previous),np.max(abs(self.a0)),np.max(abs(self.b)),np.finfo(float).tiny)
        lower=corner+.01*self.w
        corners=[lower,max(0.,lower),max(previous,lower)]
        for exponent in range(-8,24):
            corners.append(max(lower,.0625*initial*2.**exponent))
            corners.append(max(lower,-.0625*initial*2.**exponent))
        good=[]
        for d in sorted(set(corners)):
            z=self.residual(d)
            if z is None or z[1]<=0 or self.values(d)[1]<=0:
                continue
            good.append((d,z))
        pair=next(((d1,d2) for (d1,y1),(d2,y2) in zip(good,good[1:])
                   if y1[0]<=0<=y2[0]),None)
        if pair is None:
            exact=next((d for d,z in good if z[0]==0),None)
            if exact is None:
                return None,'no_increasing_bracket'
            pair=(exact,exact)
        lo,hi=pair
        for _ in range(80):
            mid=lo+(hi-lo)*.5
            if mid==lo or mid==hi:
                break
            val=self.residual(mid)
            if val is None or val[1]<=0:
                return None,'finite_equation_turn'
            if val[0]==0:
                lo=hi=mid
                break
            if val[0]>0:
                hi=mid
            else:
                lo=mid
        root=lo+(hi-lo)*.5
        value,slope,radial=self.residual(root)
        h=self.hstar+root
        hp=self.hstar_prime-radial/slope
        gaps=self.values(root)
        return dict(h=h,h_prime=hp,mean_height_r=self.m*h,
                    mean_height_rr=self.mp*h+self.m*hp,reference_delta=root,
                    finite_residual=value,finite_h_derivative=slope,
                    sampled_sigma2_min=gaps[0],sampled_increasing_numerator_min=gaps[1],
                    computed_height_remainder_upper_at_nodes=gaps[2:],
                    bracket=[lo,hi]),'selected'


def load_paid(root,ledger_path,ledger_sha,state_key,state_sha,stage,detail):
    public_only()
    if sha(ledger_path)!=ledger_sha:
        raise ValueError('Wrong completed original ledger.')
    ledger=json.loads(ledger_path.read_bytes())
    if ledger['semantic']['schema']!='r773-height-double-valley-v1':
        raise ValueError('The actual original field is not R773.')
    donor=Donor(root,ledger)
    opt=ledger['semantic']['parameters']
    info=opt['stages'][stage];sp=Space(info['spans'],info['degree'])
    if state_key=='final':
        final=root/'final.json'
        if sha(final)!=state_sha:
            raise ValueError('Wrong literal R773 terminal.')
        item=json.loads(final.read_bytes())
        if item.get('fingerprint')!=ledger['fingerprint']:
            raise ValueError('Terminal does not belong to this paid ledger.')
    else:
        if ledger['kept'][state_key][1]!=state_sha or not state_key.startswith(f's{stage:02d}_'):
            raise ValueError('Checkpoint or stage identity differs.')
        item=donor.load(state_key)
    x=np.asarray(item['x'],dtype=float)
    if x.shape!=(sp.size,) or not np.all(np.isfinite(x)):
        raise ValueError('Need a complete finite native accepted state in the declared space.')
    depth,split=info['depths'][detail],info['splits'][detail]
    prepkey=f'prepared_{sp.k}_{sp.spans}_{depth}_{split}_{opt["vertical_primitive_orders"][detail]}'
    prepared=donor.load(prepkey)
    rq=mesh(sp.spans,depth,split)
    if not np.array_equal(prepared['r'],np.asarray(list(map(float,rq)))):
        raise ValueError('The physical radii differ from the original prepared member.')
    return sp,x,prepared,rq,dict(state=state_key,state_sha256=state_sha,ledger_sha256=ledger_sha,
                                  prepared_key=prepkey,prepared_receipt=ledger['kept'][prepkey],
                                  prior_counts=ledger['counts'],prior_ledger_seconds=ledger['cumulative_seconds'])


def consume(sp,x,prepared,rq,nphi,npath):
    public_only()
    if nphi<4*sp.k+1 or npath<2:
        raise ValueError('Insufficient declared angle or path order.')
    co,mean=coefficients(sp,prepared,x)
    w,wp=matter(prepared['pack'],x[4:6]);tjet=np.sin(x[0])*prepared['chi']
    r=prepared['r'];m=np.hypot(1.,w)
    result=[];accepted=[]
    for i,rr in enumerate(r):
        fallback=dict(mean_height_r=w[i]+mean[1,i],mean_height_rr=wp[i]+mean[2,i])
        if i in (0,len(r)-1):
            result.append(dict(radius=str(rq[i]),kind='true_cap_prescribed_traces',
                               actual_input=fallback,required_mean_height_r=0.,required_mean_height_rr=0.))
            accepted.append(0.)
            continue
        if not w[i]>0:
            raise ValueError('The declared genuine R745 positive material was lost.')
        native=(fallback['mean_height_r']-w[i]*np.sqrt(1-tjet[0,i]**2))/m[i]
        row=dict(radius=str(rq[i]),actual_input=fallback,grid=[])
        for np0,nt in ((nphi,npath),(2*nphi+1,2*npath)):
            field=Latitude(rr,w[i],wp[i],tjet[:,i],co[:,i],np0,nt)
            answer,why=field.solve(native)
            row['grid'].append(dict(angles=np0,path_order=nt,solved=answer,reason=why))
        yes=[item['solved'] for item in row['grid']]
        if all(val is not None for val in yes):
            row.update(kind='two_sampled_increasing_roots',two_grid_difference=[
                abs(yes[1][k]-yes[0][k]) for k in ('reference_delta','mean_height_r','mean_height_rr')])
            accepted.append(yes[1]['mean_height_r'])
        else:
            row['kind']='retain_full_original_mean_and_both_traces'
            accepted.append(None)
        result.append(row)
    cz=None
    if all(val is not None for val in accepted):
        cz=-float(np.trapezoid(accepted,r))
    return dict(rows=result,estimated_integrated_inner_Cz=cz,
                integration_method='physical-node trapezoid only if every interior row has both candidate roots',
                same_metric_continuous_angle_root=False,all_deep_radial_condition=None,
                all_three_Gram_root=None,paid_original_DOP_repeats=0,paid_original_J_repeats=0)


def main():
    public_only()
    a=argparse.ArgumentParser()
    a.add_argument('--paid-dir',type=Path,required=True);a.add_argument('--ledger-sha',required=True)
    a.add_argument('--state-key',required=True);a.add_argument('--state-sha',required=True)
    a.add_argument('--stage',type=int,required=True);a.add_argument('--detail',type=int,choices=(0,1,2),required=True)
    a.add_argument('--angles',type=int,required=True);a.add_argument('--path-order',type=int,required=True)
    a.add_argument('--output',type=Path,required=True);opt=a.parse_args()
    import time
    started=time.monotonic()
    sp,x,p,rq,receipt=load_paid(opt.paid_dir,opt.paid_dir/'ledger.json',opt.ledger_sha,
                                opt.state_key,opt.state_sha,opt.stage,opt.detail)
    read_seconds=time.monotonic()-started
    start_solve=time.monotonic()
    actual=consume(sp,x,p,rq,opt.angles,opt.path_order)
    actual.update(original=receipt,original_restore_and_space_seconds=read_seconds,
                  new_latitude_seconds=time.monotonic()-start_solve,total_allocation_seconds=time.monotonic()-started,
                  native_parameter_sha256=hashlib.sha256(np.ascontiguousarray(x,dtype='<f8').tobytes()).hexdigest())
    with opt.output.open('x') as f:
        json.dump(actual,f,sort_keys=True,allow_nan=False)
        f.write('\n')


if __name__=='__main__':
    main()
