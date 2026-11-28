"""Read the actual R738 negative-cell DOP853 records in the R734 physical normalization.

No original RHS or full cell transfer is evaluated. Both the original native
trajectories and the interval port of the single infinite material ray survive
the rectangular window on the genuine H_mother=1 plateau.
"""
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json

import numpy as np
from r738_negative_tail_and_macro_source import (
    FIRST, B0, RATIO, WEIGHT, native_dense_at, propagated_curve
)
from r745_completed_source_and_paid_units import Donor
from r772_paid_true_ray import (
    StableRay, FINGERPRINT, BASE_LENGTH, REFERENCE, RATIOS,
    original_positive_rows, values, matvec, reverse
)


R738_FINGERPRINT = '970a9c01047f9317c9716c86637ab53342d8a0730fdc3f698d35652bcaa87158'
EXPECTED_ARCHIVE = (15274637249,25054290,'8ca26ba4cd6ba76eab78c4c1e1ddc556591374dd98590c8aca088daf56840778')
NATIVE_TOLERANCE = float.fromhex('0x1.19799812dea11p-39')


def prepare_donors(directory, old_request):
    root = Path(directory)
    spec = old_request['completed_sources']
    receiver = spec['receiver']
    if (receiver['artifact'],receiver['zip_bytes'],receiver['zip_sha256']) != EXPECTED_ARCHIVE:
        raise ValueError('Different naturally completed receiver.')
    orig, positive_get = original_positive_rows(root/'r738')
    def verified(name):
        target = root/name
        expected = spec['files'][name]
        data = target.read_bytes()
        if len(data)!=expected['bytes'] or hashlib.sha256(data).hexdigest()!=expected['sha256']:
            raise ValueError('A completed source member changed: '+name)
        return data
    ledger = json.loads(verified('r738/ledger.json'))
    if ledger['fingerprint']!=R738_FINGERPRINT or orig['source_fingerprint']!=FINGERPRINT:
        raise ValueError('Different inherited original scientific object.')
    negative = {}
    for line in verified('r738/r738-negative-and-deep.jsonl').splitlines():
        entry=json.loads(line)
        if entry['identity']!=R738_FINGERPRINT or entry['key'] in negative:
            raise ValueError('Incorrect original negative-cell journal.')
        negative[entry['key']]=entry['value']['data']
    older = None
    def paid(key):
        nonlocal older
        if key in negative:
            return negative[key]
        try:
            return positive_get(key)
        except KeyError:
            if older is None:
                donor = json.loads(verified('r735-final.json'))
                fp = 'da2a68f42a7fbe5d35b294c1badd34dbd76a489e3842dda56596eeb9669c8618'
                if donor['new_fingerprint'] != fp:
                    raise ValueError('Different optional R735 predecessor.')
                older = {}
                for line in verified('r735-central.jsonl').splitlines():
                    row = json.loads(line)
                    if row['fingerprint'] != fp or row['key'] in older:
                        raise ValueError('Different or repeated optional R735 predecessor row.')
                    older[row['key']] = row['value']['data']
                if len(older) != donor['total_new_units']:
                    raise ValueError('Incomplete R735 scientific ledger.')
            return older[key]

    class OriginalNative(Donor):
        def once(self,key,fn):
            name='r738/'+key+'.npz'
            info=spec['files'][name]
            if self.ledger['kept'][key]!=[info['bytes'],info['sha256']]:
                raise ValueError('Native member differs between ledger and published original transport.')
            return super().once(key,fn)
    return orig,paid,negative,OriginalNative(root/'r738',ledger)


class JointRay(StableRay):
    def __init__(self,donors,once,side,mode):
        original,paid,negative,native=donors
        super().__init__(original,paid,once,side,mode)
        self.first=FIRST[side]
        for n in range(self.first,0):
            row=negative[f'r738_certified_line_{side}_{mode}_{n}']
            if row['cell']!=n:
                raise ValueError('Incorrect R738 material cell of certified negative line.')
            self.lines[n]=row
            self.data[n]=values(row['line'])
        count={'new_actual_high_accuracy_RHS':0,'new_segment_dense_solutions':0}
        self.native=propagated_curve(original,mode,side,-1,NATIVE_TOLERANCE,count,native)
        if any(count.values()):
            raise ArithmeticError('An already paid DOP trajectory was recomputed.')
        _, sections, alpha=self.native[-1]
        F=native_dense_at(sections[0],.5).reshape(2,3)[0]*alpha
        self.native_anchor=(1-side*float(BASE_LENGTH)/B0)**(mode**2)*F
        if np.any(self.native_anchor==0) or not np.all(np.isfinite(self.native_anchor)):
            raise ArithmeticError('The original numerical cut normalization is unseparated.')

    def normalized_state(self,n):
        if n>=0:
            return super().normalized_state(n)
        for i in range(-1,n-1,-1):
            if i in self.gauge:
                continue
            deeper=self.normalized_state(i+1)
            row=self.lines[i]
            reduced=values(self.paid(self.key(i)+'_depth'+str(row['depth'])+'_complete'))
            self.count['original_reduced_cells']+=1
            p=self.line(i)
            axis=next(j for j in (0,1) if p[j].lo==p[j].hi==1)
            self.gauge[i]=matvec(reverse(reduced),deeper)[axis]/16
        return tuple(self.gauge[n]*v for v in self.line(n))

    def native_jets(self,rational_radius,n):
        rho=RATIOS[self.side]
        x=self.side*(REFERENCE-rational_radius/rho)
        length=BASE_LENGTH*(2**(-n))
        t=float(x/length)
        cuts,sections,alpha=self.native[n]
        i=max(0,min(len(sections)-1,np.searchsorted(cuts,t,side='right')-1))
        F,Z=native_dense_at(sections[i],t).reshape(2,3)*alpha/self.native_anchor
        rb=float(rational_radius/rho)
        k=self.mode**2
        f=(rb/B0)**k*F
        y=self.side*(B0/rb)**k*WEIGHT*float(length)**4*Z
        return f,y

    def observation(self,rational_radius):
        r=Q(rational_radius)
        result=self.at(r)
        n=result['n']
        hull=np.array(result['f_0_1_2'],dtype=float)
        if n>=0:
            result['observed_f_0_1_2']=np.mean(hull,axis=1).tolist()
            result['observation_kind']='midpoints of double-ended positive interval intersection'
        else:
            f,y=self.native_jets(r,n)
            slopes=np.mean(np.array(result['slope'],dtype=float),axis=1)
            rho=float(RATIOS[self.side]);rb=float(r)/rho
            fp=(self.mode**2*f/rb+y/slopes[0])/rho
            fpp=-(slopes[1]/slopes[0])*(y/slopes[0])/rho
            all_lanes=np.stack((f,fp,fpp))
            result['all_original_native_f_0_1_2']=all_lanes.tolist()
            result['observed_f_0_1_2']=all_lanes[:,1].tolist()
            result['native_midpoint_within_interval_after_binary_rounding']=bool(
                np.all(all_lanes[:,1]>=np.nextafter(hull[:,0],-np.inf)) and
                np.all(all_lanes[:,1]<=np.nextafter(hull[:,1],np.inf)))
            result['observation_kind']='original R738 DOP dense middle lane in the common physical normalization'
        return result


def cutoff_jet(side,radius,w,wp):
    """Return chi, chi_r, mu chi_mu and its physical derivative.

    On the support of the derivative the ORIGINAL material has H_mother=1,
    W=8x^3 and x is mother distance. The transition lies strictly inside its
    archived outermost dyadic cell on both sides. No division by a critical
    slope or any implicit material branch is performed.
    """
    from r758_material_jet_and_angles import J
    from r738_negative_tail_and_macro_source import stepp
    r=np.asarray(radius);rho=RATIO[side];ell=float(BASE_LENGTH)*2**(-FIRST[side])
    x=((r-.075) if side==-1 else (.22-r))/rho
    t=x/ell
    a,b=.84,.90
    h,dh,ddh=stepp((t-a)/(b-a))
    tr=-side/(rho*ell)
    ch=1-h;chr_=-dh*tr/(b-a);chrr=-ddh*(tr/(b-a))**2
    w=np.asarray(w);wp=np.asarray(wp);m=np.sqrt(1+w*w)
    # mu/mu_r = -side rho x m^2/3(1+m) on that plateau.
    scale=-side*rho*x*m*m/(3*(1+m))
    scale_r=m*m/(3*(1+m))-side*rho*x*(2+m)*w*wp/(3*(1+m)**2)
    active=(t>a)&(t<b)
    return J(ch,chr_),J(np.where(active,scale*chr_,0.),
                        np.where(active,scale_r*chr_+scale*chrr,0.))
