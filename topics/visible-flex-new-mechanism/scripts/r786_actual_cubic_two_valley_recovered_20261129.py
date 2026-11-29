"""True physical third-order recovery after the natural R793 complete second-order result."""
import argparse
from collections import ChainMap
from fractions import Fraction
import json
import os
from pathlib import Path
import time

from flint import arb,ctx
from r689_continuous_native_field_balls_20261128 import public_only,Jet
from r734_true_dyadic_tail import I,ZERO,ONE,L0,B,sym
from r759_projective_two_valley_20261128 import Pause,bytes_of,digest
from r771_complete_signed_double_kernel_response_20261128 import Book,FP734,FP738
from r772_paid_true_ray import into_interval,RATIOS
from r776_signed_second_order_cells import amplitude_identity,TARGETS
from r780_physical_cap_functionals import AMPLITUDES
from r780_two_boundary_original_kernel_response import prepared_rays,FP735,FP745,Wrapped
from r786_cubic_physical_projection_recovered import center_cell,design
from r786_true_cap_cubic_bounds_recovered import (layer,pack,unpack,deep_start,capture_deep,inward_data,
    whole_layer,infinite_load,mag,line)
from r786_signed_cap_cubic_leaves_recovered import complete_side


FP780='dadae545053f2f1e3ca3e30217911b69ffd969aec01c83bf5e90cf5cfdc2da4c'
FP793='02b776e92a1211a502576f6a1164a7bac1a18e79b5faa1e33ddde63e102c1134'
INDEX='bd413b3c5620bcf0924b26df4ae44d55d46b89d8e41161eff72842552ba57c2f'
TOP=Path('topics/visible-flex-new-mechanism/computations')
SIDES=(-1,1)


def select_rows(path,field,fp,select):
    out={};count=0
    with path.open('rb') as stream:
        for raw in stream:
            z=json.loads(raw);count+=1
            if z[field]!=fp:raise ValueError('Mixed immutable journal identities.')
            key=z['key']
            if select(key):
                if key in out:raise ValueError('Duplicate original object '+key)
                out[key]=z['value']
    return out,count


class Received:
    def __init__(self,old,archives):
        self.old=old;self.records=ChainMap(Wrapped(old),*archives)
    def once(self,key,*ignored):return self.records[key]['data']


def cutoff(side,rays,rec,active,foreign,wr):
    n=rays[2].first;L=L0/(I(2)**n);rho=into_interval(RATIOS[side])
    R=rho*B;r=rho*(B-side*L);w=L**4/2;out={}
    for ix,j in enumerate(TARGETS):
        a,b=(active[ix],foreign[ix]) if side==-1 else (foreign[ix],active[ix])
        native=[[I(*v) for v in rec['high'][str(t)][str(j)]] for t in SIDES]
        # f,H are the actual physical position/slope coordinates, with f'=H+S.
        f,H=[(I(*a)*native[1][i]-I(*b)*native[0][i])/wr[j] for i in (0,1)]
        k=j*j
        out[j]=((R/r)**k*f,side*32*rho*(r/R)**k*w*(H-k*f/r)/L**4)
    return out


def capped(side,old,later,rec,wr,theta,ratios,donor,book,opt,ans):
    rays=prepared_rays(None,donor,side,0,donor);first=rays[2].first
    signed_end=opt['signed_through_exclusive'];fac=opt['angular_source_radial_subdivisions']
    if first>=signed_end or signed_end>min(q.nstar for q in rays.values()) or type(fac)!=int or fac<1:
        raise ValueError('Signed cap cells require complete original Peano leaves.')
    N=int(book.once(f'r786_first_weighted_cap_{side}',lambda:deep_start(rays)))
    caps=old[f'r780_cap_all_integrals_{side}']
    amps={j:(ONE if side==-1 else ratios[j])/I(*caps['original_cut_f'][str(j)]) for j in (2,3)}
    til=theta if side==-1 else ZERO
    ident=amplitude_identity(AMPLITUDES)
    layers={}
    for n in range(first,N+1):
        original=old.get(f'r776_abs_v1_{ident}_s{side}_n{n}')
        layers[n]=unpack(book.once(f'r786_actual_amp_forcing_envelope_{side}_{n}',
            lambda n=n,original=original:pack(layer(rays,side,n,amps,None if original is None else original['coordinates']))))
    caps_at={N:unpack(book.once(f'r786_infinite_transverse_and_first_{side}',lambda:pack(capture_deep(layers[N]))))}
    for n in range(N-1,first-1,-1):
        caps_at[n]=unpack(book.once(f'r786_bounded_end_pullback_{side}_{n}',
             lambda n=n:pack(inward_data(layers[n],layers[n+1],caps_at[n+1]))))
    starts=later['r793_true_original_primitive_initial_values'][str(side)]
    i=0 if side==-1 else -1
    foreign=later[f'r793_foreign_subcell_primitives_{side}'][i]
    wr0=[starts['wr'][str(j)] for j in TARGETS]
    state=unpack(book.once(f'r786_original_green_cut_{side}',lambda:pack(cutoff(
          side,rays,rec[i],wr0,foreign,wr))))
    beta=I(*starts['beta']);total={2:ZERO,3:ZERO}
    signed_covered=0
    for n in range(first,signed_end):
        def do(n=n):
            return complete_side(rays,side,n,amps,state,beta,til,
                        {'this':caps_at[n]['b'],'next':caps_at[n+1]['b']},book,fac)
        out=unpack(book.once(f'r786_signed_complete_cap_{side}_{n}_{fac}',do))
        state=out['state'];beta=out['beta'];signed_covered+=int(out['panels'].lo)
        for j in total:total[j]+=out['total'][j]
    signed={j:v.bounds() for j,v in total.items()}
    dom={j:mag(v[line(rays[j],signed_end)[0]]) for j,v in state.items()}
    remainder={2:ZERO,3:ZERO}
    for n in range(signed_end,N):
        def advance(n=n):
            k,nextdom=whole_layer(side,layers[n],caps_at[n],dom,til)
            return pack(dict(load=k,dominant=nextdom))
        v=unpack(book.once(f'r786_finite_tail_cubic_load_{side}_{n}',advance));dom=v['dominant']
        for j in total:remainder[j]+=v['load'][j]
    tail=unpack(book.once(f'r786_infinite_cubic_load_{side}',lambda:pack(
        infinite_load(side,layers[N],caps_at[N],dom,til))))
    for j in total:total[j]+=sym((tail[j]+remainder[j]).hi)
    ans[f'cap_{side}']=dict(first_physical_cell=first,signed_end_exclusive=signed_end,
        complete_signed_panels=signed_covered,first_infinite_majorant=N,signed=signed,
        finite_remaining_absolute=pack(remainder),infinite_remaining_absolute=pack(tail),total=pack(total),
        true_relative_rigid_tilt=til.bounds(),raw_to_matched_low=pack(amps))
    return total


def solve(folder,book,opt,ans):
    start=time.monotonic()
    full=json.loads((folder/'r793-final.json').read_bytes());oldfinal=json.loads((folder/'r780-final.json').read_bytes())
    obs=full['actual'];ixdata=(folder/'six-members.json').read_bytes();ix=json.loads(ixdata)
    if (full['kind']!='terminal' or full['identity']!=FP793 or full['retained_units']!=7695 or
        oldfinal['identity']!=FP780 or oldfinal['retained_units']!=206600 or
        not obs['all_three_high_modes_separated'] or not obs['all_mixed_and_period_enclosures_contain_zero'] or
        digest(ixdata)!=INDEX or len(ixdata)!=830385 or len(ix)!=7684 or len({z[0] for z in ix})!=7684):
        raise ValueError('The actual naturally finished R793 full second-order physical field is required.')
    ans['original_fees']=dict(R793=dict(identity=FP793,units=full['retained_units'],exclusive=full['exclusive_scientific_seconds'],
                 wall=full['current_wall_seconds']),R780_and_ancestors=obs['original_fees'])
    for key in ('theta2_original_convention','true_inner_center_order2_xyz','true_Wronskian','axial_two_kernel_amplitudes',
                'strict_original_box','real_outer_multipliers','six_members_index'):ans[key]=obs[key]
    take=lambda k:k.startswith(('side','r776_abs_v1_','r780_complete_common_section_','r780_cap_all_integrals_',
                                  'r780_true_cap_all_five_lines_','r780_original_low_signed_section_-1_'))
    old,n=select_rows(folder/'r780-units.jsonl','identity',FP780,take)
    later,m=select_rows(folder/'r793-units.jsonl','identity',FP793,
                         lambda k:k.startswith(('r793_foreign_subcell_primitives','r793_true_original_primitive_initial_values')))
    if (n,m)!=(206600,7695):raise ValueError('Incomplete source scientific journals.')
    archives=[]
    for name,field,fp in [('r745-directed','fingerprint',FP745),('r738-negative-and-deep','identity',FP738),
         ('r735-central','fingerprint',FP735),('r734-original-tail','scientific_fingerprint',FP734)]:
        table,_=select_rows(folder/(name+'.jsonl'),field,fp,lambda k:k.startswith('side'))
        archives.append(table)
    donor=Received(old,archives);cert=json.loads((TOP/'r759-original-strict-double-kernel-terminal-20261128.json').read_bytes())
    cert=cert['certified_projective_double_kernel']
    if cert['physical_valley_box']!=obs['strict_original_box']:raise ValueError('Valley root input mismatch.')
    ans['incoming_metadata_read_seconds']=time.monotonic()-start
    wr={j:I(*obs['true_Wronskian'][str(j)]) for j in TARGETS}
    ratio={j:I(*obs['real_outer_multipliers'][str(j)]) for j in (2,3)}
    sums={2:ZERO,3:ZERO};idx=0
    for s in SIDES:
        records=old[f'r780_complete_common_section_{s}'];z={2:ZERO,3:ZERO}
        for rec in records:
            l,r=Fraction(rec['l']),Fraction(rec['r'])
            name=f'six_{s}_{l.numerator}_{l.denominator}_{r.numerator}_{r.denominator}'
            row=ix[idx];idx+=1
            if row[0]!=name:raise ValueError('Paid physical radial order differs.')
            unit=book.once('r786_cubic_'+name,lambda: center_cell(rec,row,folder/'six'))
            for j in z:z[j]+=I(*unit[str(j)])
        ans[f'central_{s}']=dict(cells=len(records),total=pack(z))
        for j in sums:sums[j]+=z[j]
    if idx!=len(ix):raise ValueError('Incomplete passed original physical field.')
    for s in SIDES:
        terms=capped(s,old,later,old[f'r780_complete_common_section_{s}'],wr,
                     I(*obs['theta2_original_convention']),ratio,donor,book,opt,ans)
        for j in sums:sums[j]+=terms[j]
    ends={j:old[f'r780_original_low_signed_section_-1_{j}'] for j in (2,3)}
    ans['all_physical_cells_and_both_infinite_caps']=True
    ans['cubic_and_valley_response']=book.once('r786_completed_world_projection_and_two_valley_inverse',
                         lambda:design(sums,cert,ends))


def main():
    public_only();p=argparse.ArgumentParser()
    p.add_argument('--configuration',type=Path,required=True);p.add_argument('--max-seconds',type=float,required=True)
    args=p.parse_args();opt=json.loads(args.configuration.read_bytes())
    req=json.loads(Path(os.environ['R786_REQUEST']).read_bytes());folder=Path('r786-sources')
    path=Path(os.environ['RUNNER_TEMP'])/'r786-paid'
    receipt=json.loads((path/'original-byte-transport.json').read_bytes())
    if not receipt['complete']:raise ValueError('Cubic original readout transport incomplete.')
    ctx.prec=224;Jet.scalar=arb;Jet.order=0
    ident=digest(bytes_of(dict(schema='r786-world-cubic-recovered-v1',source=req['source_sha256'],options=opt,
                              members=receipt['members'],six_index=INDEX)))
    book=Book(path,ident,args.max_seconds,opt['reserve_seconds']);answer={}
    try:
        solve(folder,book,opt,answer);kind='terminal'
    except Pause:kind='paid_partial'
    except (ArithmeticError,ValueError,KeyError,IndexError,OverflowError) as exc:
        kind='unclosed_at_resolution';answer['first_unresolved']=type(exc).__name__+': '+str(exc)
    finally:
        book.stream.close()
        report=dict(kind=locals().get('kind','interrupted'),identity=ident,actual=answer,new_scientific_units=book.new,
           retained_units=len(book.paid),exclusive_scientific_seconds=book.elapsed,wall=time.monotonic()-book.start,
           next_unpaid=book.pending,original_six_replayed=0,old_ODE_or_signed_schedules_replayed=0,
           finite_amplitude_isometric_motion_proved=False)
        raw=bytes_of(report);(path/'final.json').write_bytes(raw);print('R786_FINAL '+raw.decode(),flush=True)


if __name__=='__main__':main()
