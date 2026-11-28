"""R773 physical Jacobi profile seeds. All finite R745/R738 propagation comes from old blocks.

Positive cap values use the original R734 projective line, its existing
outward prefix, and the already supported R769 partial last-step recipient.
No numerical shoot, old center solve, or old valley Jacobian is performed.
"""
import hashlib
import json
from fractions import Fraction
from pathlib import Path
import numpy as np
from r689_continuous_native_field_balls_20261128 import public_only
from r734_true_dyadic_tail import I,ONE,ZERO,matrix_product
from r738_negative_tail_and_macro_source import propagated_curve,mode_at,w_actual,RATIO,FIRST,bounds_t
from r745_completed_source_and_paid_units import Donor
from r745_three_broad_valleys import CUT,CENTER,pieces,slopes,physical_slope_prime
from r745_shooting_and_actual_response import tag,at_bulk
from r769_paid_native_relative_curvature_rows import NativeRows,q,bounds,matvec,actual_slope,B,L0,RHO,RIM


def checked(root, name, count, digest):
    raw=(root/name).read_bytes()
    if len(raw)!=count or hashlib.sha256(raw).hexdigest()!=digest:
        raise ValueError('Wrong already completed source '+name)
    return json.loads(raw)


def actual_response(obj):
    if isinstance(obj,dict):
        if 'right_cut_true_multipliers' in obj and 'physical_derivative_costs' in obj:
            yield obj
        for value in obj.values():
            yield from actual_response(value)
    elif isinstance(obj,list):
        for value in obj:
            yield from actual_response(value)


def f_to_cart(r,j,w,wp,f,fr,frr):
    k=j*j
    u=w*(r*fr-k*f)/(k-1)
    ur=-w*fr
    urr=-wp*fr-w*frr
    return np.asarray([[f,fr,frr],[u,ur,urr],[-u/j,-ur/j,-urr/j]])


class OriginalProfiles:
    def __init__(self,root,config745,once):
        public_only()
        root=Path(root)
        final=checked(root,'r745-final.json',30183,
                      'e9ec284cc041db1649576ad6ef8e0fe97247ac2717bc8b1a857658b54bb5b21b')
        original=checked(root/'r738','r734-original-final.json',144011,
                         'a220b21fab92536d5a50bedc6d69b43c301b2eeda9827bdacadf663b2313134c')
        ledger745=checked(root/'r745','ledger.json',306616,
                          '572dad7b08b08849f37a16cb00f9e5ff78ec0e9543a4e6802ca235635fab733b')
        ledger738=checked(root/'r738','ledger.json',369094,
                          '052906fd4402899775e849b8b2eedc50784da722def835b9d212d06cbc3a58ac')
        self.native=NativeRows.from_original_journal(root/'r738'/'r734-original-tail.jsonl',once)
        self.eta=np.asarray(final['actual']['best_actual']['eta'],dtype=np.float64)
        self.once=once
        objects=list(actual_response(final['actual']))
        if not objects:
            raise ValueError('R745 never retained its actual normalized physical field.')
        best=max(objects,key=lambda row:row['quadrature_nodes_per_interval'])
        self.ratios=dict(zip((2,3),best['right_cut_true_multipliers']))
        self.peak={}
        for i,j in enumerate((2,3)):
            self.peak[j]=max(np.max(np.asarray(s['sampled_f_fp_jf_over_r_delta_brr_brphi_bphiphi_absolute_maximum'])[i,3:])
                             for s in best['physical_derivative_costs'].values())
        b745=Donor(root/'r745',ledger745);b738=Donor(root/'r738',ledger738)
        self.sections={};self.negative={};self.admitted={}
        true=b738.once('complete_tail_source',None)['actual_new_ports']
        for s in (-1,1):
            for j in (2,3):
                ks=pieces(s);packs=[]
                for i in range(len(ks)-1):
                    key=f'r745_side_{s}_{j}_{tag(self.eta)}_1_{float(config745["independent_tolerance"]).hex()}_{i}'
                    packs.append(b745.once(key.replace('.','p').replace('+','u'),None))
                self.sections[s,j]=packs
                tol=config745['donor_native_tolerance']
                def get_alphas():
                    restored=propagated_curve(original,j,s,-1,tol,{},b738)
                    return {str(n):seg[2] for n,seg in restored.items()}
                alphas=once(f'r773_original_normalization_{s}_{j}',get_alphas)
                cache={}
                for n in range(FIRST[s],0):
                    partition=bounds_t(np.ldexp(1/512,-n));pieces_here=[]
                    for k in range(7):
                        key=f'native_{s}_{j}_-1_{tol.hex()}_{n}_{k}'.replace('.','p').replace('+','u')
                        pieces_here.append(b738.once(key,None))
                    cache[n]=(partition,pieces_here,np.asarray(alphas[str(n)]))
                self.negative[s,j]=cache
                self.admitted[s,j]=true[str((s,j))]
        self.join={}
        for j in (2,3):
            self.join[j]=[at_bulk(self.sections,s,j,self.eta,CENTER) for s in (-1,1)]
        self.positive_cut={}
        for s in (-1,1):
            for j in (2,3):
                r=float(RIM[s]-s*RHO[s]*L0)
                _,e=mode_at(self.negative[s,j],j,s,r)
                self.positive_cut[s,j]=-r*e[0,1]/j

    def positive(self,s,j,r):
        """Directed f,f',f'' and U,U',U'' for the ideal positive cap normalized f(old cut)=1."""
        r=Fraction(r);x=s*(RIM[s]-r)/RHO[s]
        if not 0<=x<=L0:raise ValueError('Not an authenticated positive-cap physical radius.')
        if x==0:return [[['0','0']]*3 for z in range(3)]
        n=0;L=L0
        while x<L/2:
            n+=1;L/=2
        def unit():
            line,lev=self.native.line(s,j,n);t=x/L;pcs=bounds(L);count=2**lev
            p=next(i for i,(l,h,_) in enumerate(pcs) if l<=t<=h)
            left,right,kind=pcs[p];width=(right-left)/count
            k=min(count-1,int((t-left)/width));lo=left+k*width;hi=lo+width
            def prefix(part,slot):
                if part==len(pcs):
                    return (ONE,ZERO,ZERO,ONE)
                return self.native.matrix(f'side{s}_m{j}_n{n}_depth{lev}_p{part}_i{slot}_outward_prefix')
            if t==lo:
                M=prefix(p,k)
            else:
                M=prefix(p,k+1) if k+1<count else prefix(p+1,0)
                if t<hi:
                    M=matrix_product(self.native.sub(s,j,n,p,t,hi,kind),M)
            amp=self.native.amplitude(s,j,n)
            F,Z=matvec(M,tuple(amp*v for v in line))
            rr=q(r);rb=q(r/RHO[s]);w=actual_slope(s,x,L);k=j*j
            f=(rb/q(B))**k*F
            v=s*rb*(q(B)/rb)**k*q(L)**4*Z/32
            of=v/(rr*w.v);fr=k*f/rr+of;frr=-w.d/w.v*of
            u=v/(k-1);ur=-w.v*fr;urr=-w.d*fr-w.v*frr
            return [[a.bounds() for a in z] for z in ((f,fr,frr),(u,ur,urr),(-u/j,-ur/j,-urr/j))]
        return self.once(f'r773_actual_positive_xyz_{s}_{j}_{r}',unit)

    def read(self,j,radius):
        """Actual seed nodes. Report source differences at joins separately from material root qualifications."""
        if isinstance(radius,float):
            raise ValueError('Use the actual rational radius of the material grid.')
        r=Fraction(radius);rb=float(r);s=-1 if r<=Fraction(29,200) else 1
        scale=1. if s==-1 else self.ratios[j]
        x=s*(RIM[s]-r)/RHO[s]
        if x<0:
            raise ValueError('Material sample outside the real two caps.')
        if x<=L0:
            val=np.asarray(self.positive(s,j,r),dtype=float).mean(axis=-1)
            return scale*self.positive_cut[s,j]*val
        if x<L0/2**FIRST[s]:
            _,e=mode_at(self.negative[s,j],j,s,rb)
            f=-rb*e[0,1]/j;fr=-(e[0,1]+rb*e[1,1])/j
            frr=-(2*e[1,1]+rb*e[2,1])/j
            w,wp=w_actual(s,float(x))
            return scale*f_to_cart(rb,j,w,wp/RATIO[s],f,fr,frr)
        f,fr=at_bulk(self.sections,s,j,self.eta,rb)
        w=slopes(rb,self.eta)[0];wp=physical_slope_prime(rb,self.eta)
        frr=-wp/w*(fr-j*j*f/rb)
        return scale*f_to_cart(rb,j,w,wp,f,fr,frr)
