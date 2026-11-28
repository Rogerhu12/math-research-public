"""R771 fixed R759 two-valley material: add signed cap functionals and true amplitudes, never re-solve its roots."""
import argparse
import hashlib
import json
import os
import time
from collections import ChainMap
from fractions import Fraction as F
from pathlib import Path
from flint import arb,ctx
from r689_continuous_native_field_balls_20261128 import Jet,public_only,pack_ball,unball
from r734_true_dyadic_tail import I
from r735_paid_tail_beta_envelope import cap_mode
from r745_true_valley_enclosure import iv
from r745_signed_true_cell_beta import signed_cap
from r759_projective_two_valley_20261128 import inputs,digest,bytes_of,Pause
from r771_paid_projective_amplitudes_and_bulk import cone_side,beta_bulk,bounds

FP759='a4536b05d48634bca1a1ae01458b3c5d000c8bc5a6718b8d6e5eb0e1c3868b5e'
FP738='970a9c01047f9317c9716c86637ab53342d8a0730fdc3f698d35652bcaa87158'
FP734='49974e9a223b472eae325e552d99c16880a2fb2d4dd98147e04af31141d24eb6'
FILES={
    'r759-final.json':(32569,'104d3ed8a19d85516db61960971b62d940e7e84db609e9b667079671d9ac89e3'),
    'r759-units.jsonl':(23339421,'92d5c6026c0cb887303611a14bb8ed2f3fb4935b905fe98a98088229775d4424'),
    'r738-negative-and-deep.jsonl':(37193443,'fd817bd16ec54d06d70094186c5432b0696c48d48c0375faa3a1725873f392f4'),
    'r734-original-tail.jsonl':(7643515,'4db22d7323c1ba41df6ad28bfb5c8fd5bc1f81f738050b97b6d472c5afccd2cc')}


def verified(root,name):
    raw=(root/name).read_bytes()
    if (len(raw),digest(raw))!=FILES[name]:raise ValueError('Wrong naturally completed input '+name)
    return raw


def journal(raw,field,fid):
    out={}
    for l in raw.splitlines():
        q=json.loads(l)
        if q[field]!=fid or q['key'] in out:raise ValueError('Source mixed or repeated a scientific unit.')
        out[q['key']]=q['value']
    return out


class Book:
    def __init__(self,data,idn,limit,reserve):
        self.root=data;data.mkdir(exist_ok=True,parents=True);self.fid=idn
        self.start=time.monotonic();self.limit=limit;self.reserve=reserve;self.paid={};self.elapsed=0.;self.new=0
        jf=data/'units.jsonl'
        if jf.exists():
            for l in jf.open():
                r=json.loads(l)
                if r['identity']!=idn or r['key'] in self.paid:raise ValueError('Different or duplicate R771 continuation.')
                self.paid[r['key']]=r['value'];self.elapsed+=r['seconds']
        self.stream=jf.open('a',buffering=1);self.pending=None
    def once(self,key,*args):
        if key in self.paid:return self.paid[key]
        if time.monotonic()-self.start+self.reserve>=self.limit:self.pending=key;raise Pause()
        st=time.monotonic();old=self.elapsed;value=args[-1]()
        seconds=max(0.,time.monotonic()-st-(self.elapsed-old))
        self.stream.write(bytes_of(dict(identity=self.fid,key=key,value=value,seconds=seconds)).decode()+'\n')
        self.paid[key]=value;self.new+=1;self.elapsed+=seconds
        return value


class DonatedCaps:
    """True R735/R738 accumulated cap bounds and old Peano objects are already paid."""
    def __init__(self,book,old,new):
        self.book=book;self.inherited=ChainMap(new,old)
    def once(self,key,*args):
        if key in self.inherited:return self.inherited[key]['data']
        return self.book.once(key,*args)


def main():
    public_only()
    ap=argparse.ArgumentParser()
    ap.add_argument('--source-dir',type=Path,required=True)
    ap.add_argument('--configuration',type=Path,required=True)
    ap.add_argument('--max-seconds',type=float,required=True)
    ap.add_argument('--paid-dir',type=Path,default=Path(os.environ['RUNNER_TEMP'])/'r771-paid')
    args=ap.parse_args()
    admin=time.monotonic();opt=json.loads(args.configuration.read_bytes())
    req=json.loads(Path(os.environ['R771_REQUEST']).read_bytes())
    root=args.source_dir;q=json.loads(verified(root,'r759-final.json'))
    if (q['kind']!='terminal' or q['fingerprint']!=FP759 or q['retained_units']!=17775
        or q['certified_projective_double_kernel']['strict_interior'] is not True):
        raise ValueError('The full natural strict R759 box is required.')
    strict=q['certified_projective_double_kernel']
    if strict['source']!='first_ramp_foot' or strict['common_projective_axes']!=[1,1]:
        raise ValueError('Wrong genuine matching section or common-axis original box.')
    prior=journal(verified(root,'r759-units.jsonl'),'identity',FP759)
    old=journal(verified(root,'r734-original-tail.jsonl'),'scientific_fingerprint',FP734)
    new=journal(verified(root,'r738-negative-and-deep.jsonl'),'identity',FP738)
    if len(prior)!=17775 or len(old)!=8558:raise ValueError('Incomplete original scientific records.')
    original,ledger,ports=inputs(root)
    pp={(s,j):ports[str((s,j))] for s in (-1,1) for j in (2,3)}
    administrative=time.monotonic()-admin
    spec={'sources':req['source_sha256'],'configuration':opt,'originals':FILES,'r759_fingerprint':FP759}
    ctx.prec=opt['original_arb_precision_bits']
    if ctx.prec!=224:raise ValueError('Reconstruct original cone keys at their actual 224-bit precision.')
    Jet.scalar=arb;Jet.order=0
    b=Book(args.paid_dir,digest(bytes_of(spec)),args.max_seconds,opt['reserve_seconds'])
    p=DonatedCaps(b,old,new);status='terminal';ans=dict(certified_common_kernel=True)
    history=dict(r759_units=q['retained_units'],r759_ledger=q['retained_exclusive_unit_seconds'],
                 r759_wall=q['current_allocation_wall_seconds'],r745_counts=original['counts'],
                 upstream=original['source_history'],completed_double_kernel_box=strict['physical_valley_box'])
    try:
        box=[tuple(F(x) for x in t) for t in strict['physical_valley_box']]
        vals=tuple(I(iv(l).lo,iv(r).hi) for l,r in box)
        def central():
            env={};end={}
            for s in (-1,1):
                for j in (2,3):
                    env[s,j],end[s,j]=cone_side(s,j,vals,box[int(s==1)],ports,ledger,prior,b)
            ratios=[]
            for j in (2,3):
                if end[1,j].contains(0):raise ArithmeticError('The actual outer common-axis amplitude meets zero.')
                ratios.append(end[-1,j]/end[1,j])
            bulk={}
            for s in (-1,1):
                v,n=beta_bulk(s,env,vals)
                bulk[str(s)]={'absolute':pack_ball(v),'real_joint_intervals':n}
            return dict(actual_outer_to_inner_mode_multipliers=[pack_ball(z) for z in ratios],
                        common_midpoint_physical_y={str(i):pack_ball(v) for i,v in end.items()},bulk=bulk)
        ans['central']=b.once('transport_amplitudes_and_bound_bulk',central)
        c=ans['central'];MP=[unball(v) for v in c['actual_outer_to_inner_mode_multipliers']]
        rr=MP[0]*MP[1]
        cost=unball(c['bulk']['-1']['absolute']).upper()+abs(rr).upper()*unball(c['bulk']['1']['absolute']).upper()
        caps={s:{j:cap_mode(j,s,old,p) for j in (2,3)} for s in (-1,1)}
        ans['signed_refinements']=[];ans['whole_beta']=None
        for extra,N in opt['signed_cap_schedule']:
            both={}
            for s in (-1,1):
                saved=b.once(f'signed_cap_complete_{s}_{extra}_{N}',lambda s=s:signed_cap(s,pp,old,new,caps[s],p,extra,N))
                both[str(s)]=saved
            gi=bounds(I(*both['-1']['whole_signed_physical_cut_beta']))
            go=bounds(I(*both['1']['whole_signed_physical_cut_beta']))
            total=gi+rr*go+arb(0,cost.upper())
            item={'extra_leaf_levels':extra,'first_absolute_cell':N,'both_complete_caps':both,
                  'central_absolute_cost_with_true_multipliers':pack_ball(cost),
                  'signed_total':pack_ball(total)}
            ans['signed_refinements'].append(item)
            if not total.contains(0):
                ans['whole_beta']=dict(interval=pack_ball(total),height_prime='positive',
                                     normalization='both physical modes f(inner true cut)=1; outer actual multipliers',
                                     inner_pose_coefficient='theta2=beta in z(a,phi)=-a theta2 cos(phi)')
                break
    except Pause:status='paid_partial'
    except (ArithmeticError,ValueError,KeyError) as exc:
        status='unclosed_at_resolution';ans['first_unresolved']=str(exc)
    finally:
        b.stream.close()
        final=dict(kind=status,identity=b.fid,actual=ans,original=history,newly_paid=b.new,retained_units=len(b.paid),
                   previous_source_io_seconds=administrative,exclusive_scientific_unit_seconds=b.elapsed,
                   allocation_wall=time.monotonic()-b.start,pending=b.pending,
                   finite_nonlinear_angle=None,complete_second_order_nonresonance=None)
        raw=bytes_of(final);tmp=b.root/'final.tmp';tmp.write_bytes(raw);tmp.replace(b.root/'final.json')
        print('R771_FINAL '+raw.decode(),flush=True)


if __name__=='__main__':main()
