"""Resume the one R759 double-kernel material from the original R780 natural terminal."""
import argparse
import json
import os
import time
from fractions import Fraction as F
from pathlib import Path
from flint import arb,ctx
from r689_continuous_native_field_balls_20261128 import Jet,public_only
from r734_true_dyadic_tail import I,ONE,ZERO
from r745_true_valley_enclosure import iv
from r759_projective_two_valley_20261128 import bytes_of,digest,Pause
from r771_complete_signed_double_kernel_response_20261128 import Book
from r772_paid_true_ray import inter
from r780_two_boundary_original_kernel_response import durable_six
from r780_global_two_boundary_shape import scale_caps,primitive
from r780_all_six_second_order_coefficients import physical_six
from r793_projective_sixth_kernel_section import true_gap


FP='dadae545053f2f1e3ca3e30217911b69ffd969aec01c83bf5e90cf5cfdc2da4c'
FINAL_SHA='f2e6bd3ab5162ca953a2a9ddc7717f73513dad609f6e5a13c2d854ac3862985a'
TOP=Path('topics/visible-flex-new-mechanism/computations')
SIDES=(-1,1)
HIGH=(4,5,6)


def donors(source,original):
    cones={};stored={};count=0
    keep={f'{base}_{s}' for s in SIDES for base in (
        'r780_complete_common_section','r780_cap_all_integrals','r780_cap_pose')}
    keep.update(f'r780_central_section_{s}_6' for s in SIDES)
    with (source/'units.jsonl').open('rb') as stream:
        for raw in stream:
            row=json.loads(raw);count+=1
            if row['identity']!=FP:raise ValueError('Unexpected R780 scientific unit identity.')
            key=row['key']
            if key in keep:
                if key in stored:raise ValueError('Duplicate original scientific section '+key)
                stored[key]=row['value']
            elif key.startswith('r780_high_cone|r780_high_Taylor|') and row['value'] is not None:
                _,_,s,j,l,r,_,_=key.split('|')
                if j=='6':
                    ident=(int(s),l,r)
                    if ident in cones:raise ValueError('Ambiguous original accepted sixth-mode cone.')
                    cones[ident]=row['value']
    if count!=original['retained_units'] or set(stored)!=keep:raise ValueError('Incomplete stored R780 journal.')
    return stored,cones


def square(x):
    return I((I(x.distance_from_zero())**2).lo,(I(x.norm())**2).hi)


def axial_rows(rec):
    r,w=I(*rec['rad']),I(*rec['w'])
    m2=1+square(w);A=1+3*square(w);out={}
    for j in (2,3):
        f,fp=[I(*z) for z in rec['low'][str(j)]]
        u=f/r;k=j*j;B=k*m2
        raw=A*square(fp)-2*B*fp*u+B*square(u)
        grouped=A*square(fp-B*u/A)+(B-B*B/A)*square(u)
        out[j]=-inter(raw,grouped)/(4*w)
    combined=I(*rec['mean_z'])
    return [inter(out[j],combined-out[5-j]) for j in (2,3)]


def separated_height(s,records,cap,ratios):
    total=[I(*cap['mean_z'][str(j)])*(square(ratios[j]) if s==1 else ONE) for j in (2,3)]
    for rec in records:
        dr=-s*iv(F(rec['r'])-F(rec['l']))
        total=[x+dr*y for x,y in zip(total,axial_rows(rec))]
    return [x.bounds() for x in total]


def new_primitives(s,rows,initial,pose,scale):
    beta,_=primitive(rows,'beta',initial['beta'],s)
    z,_=primitive(rows,'mean_z',initial['mean_z'],s)
    height,_=primitive(rows,'w',I(*pose['height']),s)
    for rec in rows:
        k=(F(rec['l']),F(rec['r']))
        rec['r793_Uprime']=(I(*rec['horizontal_U_base'])-I(*rec['w'])*beta[k][2]).bounds()
    U,_=primitive(rows,'r793_Uprime',I(*pose['horizontal_U'])*scale,s)
    native={};mid={}
    for j in HIGH:
        native[j],m=primitive(rows,(s,j),initial['wr'][j],s);mid[str(j)]=m.bounds()
    data=[]
    for rec in rows:
        k=F(rec['l']),F(rec['r'])
        data.append(dict(l=rec['l'],r=rec['r'],B=beta[k][2].bounds(),Z=z[k][2].bounds(),
                         height=height[k][2].bounds(),U=U[k][2].bounds(),
                         native=[native[j][k][2].bounds() for j in HIGH]))
    return dict(wr_mid=mid,data=data)


def other_primitives(s,rows,mid):
    fields={}
    for j in HIGH:fields[j],_=primitive(rows,(-s,j),I(*mid[str(j)]),-s)
    return [[fields[j][F(rec['l']),F(rec['r'])][2].bounds() for j in HIGH] for rec in rows]


def continuation(s,rows,prepared,other,nonres,ans,book):
    off=I(*ans['theta2_original_convention']) if s==-1 else ZERO
    cx,_,cz=[I(*z) for z in ans['true_inner_center_order2_xyz']]
    out=[];valid=True
    if not len(rows)==len(prepared)==len(other):raise ValueError('Incomplete physical section primitives.')
    for row,p,f in zip(rows,prepared,other):
        l,r=F(row['l']),F(row['r'])
        if (row['l'],row['r'])!=(p['l'],p['r']):raise ValueError('Physical primitive tags do not agree.')
        name=f'six_{s}_{l.numerator}_{l.denominator}_{r.numerator}_{r.denominator}'
        def build():
            wr={(origin,j):I(*vals[i]) for origin,vals in ((s,p['native']),(-s,f)) for i,j in enumerate(HIGH)}
            beta=I(*p['B'])-off;u=I(*p['U'])-I(*row['horizontal_C'])/2;z=I(*p['Z'])
            if s==-1:u+=cx+off*I(*p['height']);z+=cz
            obj=physical_six(row,wr,nonres,beta,u,z);obj['true_radial_interval']=[str(l),str(r)]
            return durable_six(book.root,name,obj)
        item=book.once(name,build)
        valid &= all(t['all_coefficients_contain_zero'] and t['period_contains_zero']
                     for t in item['radial_angular_derivative_crosscheck'])
        out.append([name,item['bytes'],item['sha256']]);ans['full_central_six_paid']=ans.get('full_central_six_paid',0)+1
    return out,bool(valid)


def solve(source,book,opt,ans):
    start=time.monotonic()
    raw=(source/'final.json').read_bytes();old=json.loads(raw)
    if (digest(raw)!=FINAL_SHA or old['identity']!=FP or old['kind']!='unclosed_at_resolution' or
        old['retained_units']!=206600):raise ValueError('Incorrect naturally completed R780 terminal.')
    ans['original_fees']=dict(original_R780_identity=FP,scientific_units=old['retained_units'],
        exclusive_scientific_seconds=old['new_exclusive_unit_seconds'],wall=old['current_wall_seconds'],
        original_counts=old['original_counts'],ancestors=old['actual']['original_fees'])
    stored,cones=donors(source,old)
    cert=json.loads((TOP/'r759-original-strict-double-kernel-terminal-20261128.json').read_bytes())['certified_projective_double_kernel']
    original771=json.loads((TOP/'r771-original-fixed-natural-full-cost-20261128.json').read_bytes())['original_full_final']
    if (digest(bytes_of(original771))!='3cdcd65a0858f977d3325fb562c04f34c38abd2817f8cffabbee9d0da7acc295'
        or not cert['strict_interior'] or cert['physical_valley_box']!=old['actual']['strict_original_box']):
        raise ValueError('Incorrect original root or signed convention.')
    def rows(name):return {s:stored[name+'_'+str(s)] for s in SIDES}
    records=rows('r780_complete_common_section');caps=rows('r780_cap_all_integrals');poses=rows('r780_cap_pose')
    if [len(records[s]) for s in SIDES]!=[4516,3168]:raise ValueError('Incomplete original common grid.')
    for k in ('strict_original_box','real_outer_multipliers','theta2_original_convention','true_inner_center_order2_xyz','whole_central_subcells'):
        ans[k]=old['actual'][k]
    ratios={j:I(*ans['real_outer_multipliers'][str(j)]) for j in (2,3)}
    ans['original_byte_read_seconds']=time.monotonic()-start
    separated={s:book.once('r793_separate_axial_integrals_'+str(s),lambda s=s:separated_height(s,records[s],caps[s],ratios))
               for s in SIDES}
    def combine():
        z=[I(*separated[1][i])-I(*separated[-1][i]) for i in (0,1)]
        combined=I(*ans['true_inner_center_order2_xyz'][2])
        z=[inter(z[i],combined-z[1-i]) for i in (0,1)]
        return dict(inner_Cz22=z[0].bounds(),inner_Cz33=z[1].bounds(),
                    inner_Cz22_plus_Cz33=inter(z[0]+z[1],combined).bounds(),
                    both_strictly_positive=all(y.lo>0 for y in z),both_strictly_negative=all(y.hi<0 for y in z))
    ans['axial_two_kernel_amplitudes']=book.once('r793_physical_quadratic_axial_form',combine)
    sections={s:stored[f'r780_central_section_{s}_6'] for s in SIDES}
    delta=true_gap(book,sections,cones,cert,old,opt,ans)
    nonres={j:I(*old['actual']['true_Wronskian'][str(j)]) for j in (4,5)}
    nonres[6]=delta;ans['true_Wronskian']={str(j):v.bounds() for j,v in nonres.items()}
    ans['all_three_high_modes_separated']=all(v.distance_from_zero()>0 for v in nonres.values())
    if not ans['all_three_high_modes_separated']:
        ans['first_unresolved']='The restricted true sixth determinant still contains zero.'
        return
    def cap_start():
        d=scale_caps(caps,original771,ratios)
        return {str(s):dict(beta=d[s]['beta'].bounds(),mean_z=d[s]['mean_z'].bounds(),
                 wr={str(j):d[s]['wr'][j].bounds() for j in HIGH}) for s in SIDES}
    cut=book.once('r793_true_original_primitive_initial_values',cap_start)
    native={}
    for s in SIDES:
        v=cut[str(s)];initial=dict(beta=I(*v['beta']),mean_z=I(*v['mean_z']),wr={j:I(*v['wr'][str(j)]) for j in HIGH})
        native[s]=book.once(f'r793_native_subcell_primitives_{s}',lambda s=s,initial=initial:new_primitives(
                 s,records[s],initial,poses[s],ONE if s==-1 else ratios[2]*ratios[3]))
    manifest=[];check=True
    for s in SIDES:
        foreign=book.once(f'r793_foreign_subcell_primitives_{s}',lambda s=s:other_primitives(s,records[s],native[-s]['wr_mid']))
        ix,ok=continuation(s,records[s],native[s]['data'],foreign,nonres,ans,book);manifest+=ix;check &=ok
    data=bytes_of(manifest);(book.root/'six-members.json').write_bytes(data)
    ans['all_mixed_and_period_enclosures_contain_zero']=check
    ans['six_members_index']={'sha256':digest(data),'bytes':len(data),'count':len(manifest)}
    if not check:ans['first_unresolved']='A physical mixed derivative or period interval missed zero.'


def main():
    public_only();parser=argparse.ArgumentParser()
    parser.add_argument('--configuration',required=True,type=Path);parser.add_argument('--max-seconds',required=True,type=float)
    args=parser.parse_args();opt=json.loads(args.configuration.read_bytes())
    req=json.loads(Path(os.environ['R793_REQUEST']).read_bytes())
    out=Path(os.environ['RUNNER_TEMP'])/'r793-paid';source=Path('r793-sources')
    receipt=json.loads((out/'original-byte-transport.json').read_bytes())
    if not receipt['complete']:raise ValueError('R780 original transport incomplete.')
    ctx.prec=224;Jet.scalar=arb;Jet.order=0
    ident=digest(bytes_of(dict(schema='r793-correlated-ray-resume-v1',source=req['source_sha256'],opt=opt,
                              originals=receipt['members'])))
    book=Book(out,ident,args.max_seconds,opt['reserve_seconds']);ans={}
    try:
        solve(source,book,opt,ans);kind='unclosed_at_resolution' if 'first_unresolved' in ans else 'terminal'
    except Pause:kind='paid_partial'
    except (ArithmeticError,ValueError,KeyError,IndexError,OverflowError) as err:
        kind='unclosed_at_resolution';ans['first_unresolved']=type(err).__name__+': '+str(err)
    finally:
        book.stream.close()
        report=dict(kind=locals().get('kind','interrupted'),identity=ident,actual=ans,newly_paid=book.new,
                    retained_units=len(book.paid),exclusive_scientific_seconds=book.elapsed,
                    current_wall_seconds=time.monotonic()-book.start,next_unpaid=book.pending,
                    original_R780_flows_or_R771_schedules_replayed=0,finite_angle_isometric_shell_established=False)
        data=bytes_of(report);(out/'final.json').write_bytes(data);print('R793_FINAL '+data.decode(),flush=True)


if __name__=='__main__':main()
