"""Continue the exact R759 double-kernel branch to its signed physical second-order body."""
import argparse
from collections import ChainMap
from collections.abc import Mapping
from fractions import Fraction as F
import gzip
import hashlib
import json
import os
from pathlib import Path
import time

from flint import arb,ctx
from r689_continuous_native_field_balls_20261128 import Jet,public_only,unball
from r734_true_dyadic_tail import I,ONE,ZERO
from r745_true_valley_enclosure import iv
from r759_projective_two_valley_20261128 import inputs,digest,bytes_of,Pause
from r771_complete_signed_double_kernel_response_20261128 import (Book,FP734,FP738,FP759)
from r772_paid_true_ray import inter,values
from r776_signed_second_order_cells import TARGETS
from r780_physical_cap_functionals import five_rays,endpoint,cap_functionals,Low,High
from r780_cap_horizontal_position import cap_pose
from r780_true_valley_modes import high_side,low_side,dec
from r780_global_two_boundary_shape import (determinants,foreign,saved_pair,observe_cells,scale_caps,
                                           global_primitives,primitive)
from r780_all_six_second_order_coefficients import physical_six

FP745='1b40bcf507d16497579ef47032968914ce787f6113899a185e60c050b42167cf'
FP771='a963dbcfb72afeef7019afcca7cad16769c8927ddfccfcc4fa55abbb8ba0e362'
FP735='da2a68f42a7fbe5d35b294c1badd34dbd76a489e3842dda56596eeb9669c8618'


def read_journal(file,field,fp,select):
    result={};n=0
    with file.open('rb') as stream:
        for line in stream:
            q=json.loads(line);n+=1
            if q[field]!=fp:raise ValueError('Original journal mixed identities.')
            key=q['key']
            if select(key):
                if key in result:raise ValueError('Repeated original scientific object '+key)
                result[key]=q['value']
    return result,n


class Wrapped(Mapping):
    def __init__(self,table):self.table=table
    def __getitem__(self,key):return {'data':self.table[key]}
    def __iter__(self):return iter(self.table)
    def __len__(self):return len(self.table)


class Donor:
    def __init__(self,b,*old):self.book=b;self.records=ChainMap(Wrapped(b.paid),*old)
    def once(self,key,*args):
        if key in self.records:return self.records[key]['data']
        return self.book.once(key,*args)


def prepared_rays(source,donor,s,depth,b):
    def build():
        rays=five_rays(source,donor,s,depth);packed={}
        for j,r in rays.items():
            r.normalized_state(r.nstar)
            packed[str(j)]=dict(first=r.first,cone=r.cone,nstar=r.nstar,lines={str(i):v for i,v in r.lines.items()},
                gauge={str(i):v.bounds() for i,v in r.gauge.items()},
                data={str(i):[x.bounds() for x in v] for i,v in r.data.items()})
        return packed
    raw=b.once(f'r780_true_cap_all_five_lines_{s}',build);result={}
    for mode,z in raw.items():
        j=int(mode);r=object.__new__(Low if j<4 else High)
        r.side,r.mode,r.first,r.cone,r.nstar=s,j,z['first'],z['cone'],z['nstar']
        r.prefix=f'side{s}_m{j}_n';r.lines={int(n):v for n,v in z['lines'].items()}
        r.gauge={int(n):I(*v) for n,v in z['gauge'].items()}
        r.data={int(n):values(v) for n,v in z['data'].items()}
        r.count=dict(accepted_source_units=0,original_reduced_cells=0);r.paid=lambda k:donor.records[k]['data']
        r.once=donor.once;result[j]=r
    return result


def enclosing_original(total,old):
    for item in old['actual']['signed_refinements']:
        total=inter(total,dec(unball(item['signed_total'])))
    return total


def durable_six(root,key,obj):
    raw=bytes_of(obj);path=root/(key+'.json.gz')
    comp=gzip.compress(raw,compresslevel=3,mtime=0)
    tmp=path.with_suffix('.tmp');tmp.write_bytes(comp);tmp.replace(path)
    return dict(name=path.name,bytes=len(comp),sha256=digest(comp),uncompressed_bytes=len(raw),
                radial_angular_derivative_crosscheck=obj['radial_angular_derivative_crosscheck'])


def solve(root,book,opt,ans,counts):
    admin=time.monotonic()
    final=json.loads((root/'r771-final.json').read_bytes())
    old,blocks,ports=inputs(root);cert=json.loads((root/'r759-final.json').read_bytes())
    strict=cert['certified_projective_double_kernel']
    if not (cert['fingerprint']==FP759 and strict['strict_interior'] and
            strict['source']=='first_ramp_foot' and final['identity']==FP771 and
            final['retained_units']==342896 and len(final['actual']['signed_refinements'])==5):
        raise ValueError('The naturally certified common-root and five signed allocations are required.')
    box=[tuple(F(x) for x in q) for q in strict['physical_valley_box']]
    vals=tuple(I(iv(l).lo,iv(r).hi) for l,r in box)
    old34,n34=read_journal(root/'r734-original-tail.jsonl','scientific_fingerprint',FP734,lambda k:True)
    old35,n35=read_journal(root/'r735-central.jsonl','fingerprint',FP735,lambda k:True)
    old38,n38=read_journal(root/'r738-negative-and-deep.jsonl','identity',FP738,lambda k:True)
    names=[z['label'] for z in blocks['original_blocks']]
    def select745(k):
        return (any(k.startswith('enc_'+nm+'_p'+str(p)+'_z') for nm in names for p in (0,1)) or
                k.startswith(('side','r738_certified_line_','m4_tail','m5_tail','m6_tail')))
    old45,n45=read_journal(root/'r745-directed.jsonl','fingerprint',FP745,select745)
    prior,n59=read_journal(root/'r759-units.jsonl','identity',FP759,lambda k:True)
    old71,n71=read_journal(root/'r771-units.jsonl','identity',FP771,lambda k:k.startswith('physical_amplitude|'))
    if (n34,n45,n59,n71)!=(8558,242732,17775,342896):raise ValueError('Incomplete donor journal.')
    counts.update(original_R734=n34,original_R735=n35,original_R738=n38,original_R745=n45,
                  original_R759=n59,original_R771=n71,original_full_cap_schedules_replayed=0,
                  original_roots_or_low_ODE_replayed=0)
    ans['original_fees']=dict(R771=final['exclusive_scientific_unit_seconds'],R771_wall=final['allocation_wall'],
        R759=cert['retained_exclusive_unit_seconds'],R759_wall=cert['current_allocation_wall_seconds'],
        R745=old['cumulative_seconds'],older=old['source_history'])
    source=json.loads((root/'r734-original-final.json').read_bytes())
    donor=Donor(book,old45,old38,old35,old34);rays={};fields={};caps={};poses={}
    ratios={j:dec(unball(z)) for j,z in zip((2,3),final['actual']['central']['actual_outer_to_inner_mode_multipliers'])}
    ans['strict_original_box']=strict['physical_valley_box'];ans['real_outer_multipliers']={str(j):z.bounds() for j,z in ratios.items()}
    ctx.prec=opt['precision_bits'];Jet.scalar=arb;Jet.order=0
    ans['source_read_and_reconstruction_metadata_seconds']=time.monotonic()-admin
    for s in (-1,1):
        rays[s]=prepared_rays(source,donor,s,opt['extra_negative_depth'],book)
    for j in TARGETS:
        for s in (-1,1):
            f,fp=endpoint(rays[s],rays[s][j].first)[j]
            port=(fp/f).bounds()
            fields[s,j]=book.once(f'r780_central_section_{s}_{j}',
                lambda:high_side(s,j,vals,box[int(s==1)],port,opt,book.once))
        # Each high mode has its own natural terminal as soon as its two sides are paid.
        left,right=[saved_pair(fields[s,j][-1]['end']) for s in (-1,1)]
        from r780_global_two_boundary_shape import det
        from r759_projective_valley_taylor import a,MID
        val=dec(det(left,right)/a(MID[1]))
        ans.setdefault('true_Wronskian',{})[str(j)]=val.bounds()
        print('R780_PHYSICAL_WRONSKIAN',j,json.dumps(val.bounds()),flush=True)
    nonres={j:dec(unball(v)) for j,v in [(int(k),v) for k,v in determinants(fields).items()]}
    ans['all_three_high_modes_separated']=all(z.distance_from_zero()>0 for z in nonres.values())
    for s in (-1,1):
        for j in (2,3):
            fields[s,j]=book.once(f'r780_original_low_signed_section_{s}_{j}',
                lambda:low_side(s,j,vals,box[int(s==1)],ports,blocks,prior,old71,old45))
        caps[s]=book.once(f'r780_cap_all_integrals_{s}',lambda:cap_functionals(rays[s],opt['signed_panels'],
                                                           opt['signed_cap_count'],book.once))
        poses[s]=book.once(f'r780_cap_pose_{s}',lambda:cap_pose(rays[s],opt['signed_panels'],
                                                             opt['signed_cap_count'],final,book.once))
        ans.setdefault('true_cap_readout',{})[str(s)]={k:v for k,v in caps[s].items() if k!='capacity_cuts'}
    cells={};cap_inputs=scale_caps(caps,final,ratios)
    for s in (-1,1):
        far={j:book.once(f'r780_opposite_kernel_{s}_{j}',lambda j=j:foreign(fields[s,j],
             saved_pair(fields[-s,j][-1]['end']),vals,j)) for j in TARGETS}
        cells[s]=book.once(f'r780_complete_common_section_{s}',lambda:observe_cells(s,fields,far,vals,
            box[int(s==1)],ratios,opt['central_subdivisions'],book.once))
    wr,beta,zmean,middle=global_primitives(cells,cap_inputs)
    angle=enclosing_original(middle['beta',-1]-middle['beta',1],final)
    ans['theta2_original_convention']=angle.bounds()
    # Outer cap fixed in space. Each half is first integrated in its cap frame.
    Us={};height={};midU={};midH={}
    for s in (-1,1):
        for rec in cells[s]:
            k=(F(rec['l']),F(rec['r']));bw=beta[s][k][2];w=I(*rec['w'])
            rec['Uprime']=(I(*rec['horizontal_U_base'])-w*bw).bounds()
        scale=ONE if s==-1 else ratios[2]*ratios[3]
        Us[s],midU[s]=primitive(cells[s],'Uprime',I(*poses[s]['horizontal_U'])*scale,s)
        height[s],midH[s]=primitive(cells[s],'w',I(*poses[s]['height']),s)
    cx=midU[1]-midU[-1]-angle*midH[-1]
    cz=middle['z',1]-middle['z',-1]
    ans['true_inner_center_order2_xyz']=[cx.bounds(),ZERO.bounds(),cz.bounds()]
    ans['global_geometric_center_and_tilt_zero_separated']=[q.distance_from_zero()>0 for q in (cx,cz,angle)]
    ans['whole_central_subcells']={str(s):len(cells[s]) for s in (-1,1)}
    if not ans['all_three_high_modes_separated']:
        ans['first_unresolved']='One or more true high-mode determinant enclosures meet zero.'
        return
    count=0;largest=0;check=True
    for s in (-1,1):
        for rec in cells[s]:
            l,h=F(rec['l']),F(rec['r']);off=angle if s==-1 else ZERO
            wrs={(t,j):wr[t,s,j][l,h][2] for j in TARGETS for t in (-1,1)}
            beta_world=beta[s][l,h][2]-off
            hor=Us[s][l,h][2]-I(*rec['horizontal_C'])/2
            if s==-1:hor+=cx+off*height[s][l,h][2]
            z=zmean[s][l,h][2]+(cz if s==-1 else ZERO)
            name=f'six_{s}_{l.numerator}_{l.denominator}_{h.numerator}_{h.denominator}'
            def actual():
                obj=physical_six(rec,wrs,nonres,beta_world,hor,z)
                obj['true_radial_interval']=[str(l),str(h)]
                return durable_six(book.root,name,obj)
            item=book.once(name,actual);count+=1
            check &= all(v['all_coefficients_contain_zero'] and v['period_contains_zero'] for v in item['radial_angular_derivative_crosscheck'])
            largest=max(largest,item['bytes']);ans['full_central_six_paid']=count
    ans['all_mixed_and_period_enclosures_contain_zero']=bool(check)
    ans['largest_six_member_bytes']=largest


def main():
    public_only();parser=argparse.ArgumentParser();parser.add_argument('--configuration',required=True,type=Path)
    parser.add_argument('--max-seconds',required=True,type=float);args=parser.parse_args()
    opt=json.loads(args.configuration.read_bytes());req=json.loads(Path(os.environ['R780_REQUEST']).read_bytes())
    root=Path('r780-sources');out=Path(os.environ['RUNNER_TEMP'])/'r780-paid'
    receipt=json.loads((out/'original-byte-transport.json').read_bytes())
    if not receipt['complete']:raise ValueError('Original byte preparation incomplete.')
    ctx.prec=opt['precision_bits'];Jet.scalar=arb;Jet.order=0
    if ctx.prec!=224:raise ValueError('The original 224-bit scientific cone keys are required.')
    ident=digest(bytes_of(dict(schema='r780-two-boundary-shape-v1',sources=req['source_sha256'],config=opt,originals=receipt['members'])))
    book=Book(out,ident,args.max_seconds,opt['reserve_seconds']);answer={};counts={}
    try:
        solve(root,book,opt,answer,counts)
        kind='unclosed_at_resolution' if answer.get('first_unresolved') else 'terminal'
    except Pause:kind='paid_partial'
    except (ArithmeticError,ValueError,KeyError,IndexError,OverflowError) as err:
        kind='unclosed_at_resolution';answer['first_unresolved']=type(err).__name__+': '+str(err)
    finally:
        book.stream.close()
        report=dict(kind=locals().get('kind','interrupted'),identity=ident,actual=answer,original_counts=counts,
            new_exclusive_unit_seconds=book.elapsed,newly_paid=book.new,retained_units=len(book.paid),
            current_wall_seconds=time.monotonic()-book.start,next_unpaid=book.pending,
            finite_angle_isometric_shell_established=False)
        raw=bytes_of(report);(out/'final.json').write_bytes(raw)
        print('R780_FINAL '+raw.decode(),flush=True)


if __name__=='__main__':main()
