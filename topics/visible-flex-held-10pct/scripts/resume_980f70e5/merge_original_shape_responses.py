"""Join disjoint raw columns after exact checks of the original base points."""
import argparse
import copy
import hashlib
import json
from pathlib import Path


def read(p):
    return json.loads(p.read_bytes())


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('cap',type=Path)
    p.add_argument('shoulder',type=Path)
    p.add_argument('extra_cap',type=Path)
    p.add_argument('extra_shoulder',type=Path)
    p.add_argument('out',type=Path)
    p.add_argument('--replace-cap',type=Path,
                   help='Replace the old cap shape columns by complete analytic columns at the identical primal point')
    a=p.parse_args()
    cap,sh,ec,es=map(read,[a.cap,a.shoulder,a.extra_cap,a.extra_shoulder])
    assert cap['identity']['canonical_curve']==sh['binding']['raw']==ec['identity']['canonical_curve']==es['binding']['raw']
    assert sha(a.cap)==ec['identity']['baseline']
    c=cap['response']
    for k in ['inner','outer','original_residual','minimum_concavity','minimum_vertical']:
        assert c['unprojected']['actual'][k]==ec['actual'][k],k
    assert c['axis_baseline_frozen']==ec['axis_baseline']
    assert c['outer_turn_unprojected'][0]==ec['outer_turn_baseline']
    assert sh['endpoint']['base']==es['endpoint']['base']
    assert sh['field_sha256']==es['field_sha256']
    assert sh['cone']['base']==es['cone']['base']
    assert sh['axis3']['at_zero']==es['axis3']['at_zero']
    assert sh['axis6']['at_zero']==es['axis6']['at_zero']
    extra_columns=[''.join(map(str,x)) for x in ec['columns']]
    assert extra_columns==es['endpoint']['columns']
    old_columns=sh['endpoint']['columns']
    assert not set(old_columns).intersection(extra_columns)
    columns=sorted(old_columns+extra_columns,key=lambda s:(s[0]=='p',int(s[1:])))
    modes=sorted({int(x[1:]) for x in columns})
    old_unit=dict(zip(old_columns,[v['z'] for v in c['units']]+[v['p'] for v in c['units']]))
    unit={**old_unit,**dict(zip(extra_columns,ec['units']))}
    locator={name:(False,j) for j,name in enumerate(old_columns)}
    locator.update({name:(True,j) for j,name in enumerate(extra_columns)})

    def select(old,new):
        return [(new if extra else old)[j] for extra,j in map(locator.get,columns)]

    def rows(old,new):
        assert len(old)==len(new)
        return [select(x,y) for x,y in zip(old,new)]

    merged_sh=copy.deepcopy(sh)
    e=merged_sh['endpoint'];e['columns']=columns;e['steps']=[None]*len(columns)
    e['J']=rows(sh['endpoint']['J'],es['endpoint']['J'])
    e['gapJac']=select(sh['endpoint']['gapJac'],es['endpoint']['gapJac'])
    for axis in ['axis3','axis6']:
        v=merged_sh[axis]
        v['columns']=[[x[0],int(x[1:])] for x in columns]
        v['columnScale']=[unit[x] for x in columns]
        v['jacobian']=rows(sh[axis]['jacobian'],es[axis]['jacobian'])
        v['scaled_jacobian']=[[z*unit[name] for z,name in zip(row,columns)] for row in v['jacobian']]
    merged_sh['cone']['columns']=columns
    for k in ['M','N']:
        merged_sh['cone'][k]=select(sh['cone'][k],es['cone'][k])
    merged_sh['assembled_from']=[sha(a.shoulder),sha(a.extra_shoulder)]

    merged_cap=copy.deepcopy(cap);v=merged_cap['response']
    old_variations=c['unprojected']['actual']['variations']
    labels=c['unprojected']['labels'][:6]+[('vertical-' if x[0]=='z' else 'horizontal-')+x[1:] for x in columns]
    v['unprojected']['actual']['variations']=old_variations[:6]+select(old_variations[6:],ec['actual']['variations'])
    v['unprojected']['labels']=labels
    v['unprojected']['modes']=modes
    v['unprojected']['boundary_inputs']=c['unprojected']['boundary_inputs'][:6]+select(c['unprojected']['boundary_inputs'][6:],ec['variations'])
    v['labels']=labels
    v['shape_modes']=modes
    v['units']=[dict(mode=m,z=unit['z'+str(m)],p=unit['p'+str(m)]) for m in modes]
    v['unprojected']['units']=v['units']
    v['axis_shape']=select(c['axis_shape'],ec['axis_shape'])
    v['outer_turn_unprojected']=c['outer_turn_unprojected'][:7]+select(c['outer_turn_unprojected'][7:],ec['outer_turn_shape'])
    # These old 58-column projected quantities have not been recomputed for the
    # enlarged model. Remove them so consumers cannot silently reuse them.
    for key in ['qr_microunits','polar_compensation','axis_after_polar_projection','outer_slope_after_polar','outer_turn_after_polar','outer_angular_derivative_rms_after_polar']:
        v.pop(key,None)
    v['linear_max']=max(v['linear_max'],max(x['max_linear_residual'] for x in ec['actual']['variations']))
    merged_cap['shape_columns']=len(columns);merged_cap['shape_modes']=modes
    merged_cap['assembled_from']=[sha(a.cap),sha(a.extra_cap)]
    if a.replace_cap:
        ac=read(a.replace_cap)
        assert ac['identity']['baseline']==sha(a.cap)
        assert ac['identity']['canonical_curve']==cap['identity']['canonical_curve']
        assert ac['identity']['field']==ec['identity']['field']
        assert ac['identity']['initial_source']==ec['identity']['initial_source']
        assert ac['identity']['tangent_source']==ec['identity']['tangent_source']
        for key in ['inner','outer','original_residual','minimum_concavity','minimum_vertical']:
            assert ac['actual'][key]==c['unprojected']['actual'][key],key
        assert ac['axis_baseline']==c['axis_baseline_frozen']
        assert ac['outer_turn_baseline']==c['outer_turn_unprojected'][0]
        replacement_columns=[''.join(map(str,x)) for x in ac['columns']]
        assert replacement_columns==old_columns
        assert ac['units']==[unit[name] for name in replacement_columns]
        for j,name in enumerate(replacement_columns):
            k=columns.index(name)
            v['unprojected']['actual']['variations'][6+k]=ac['actual']['variations'][j]
            v['unprojected']['boundary_inputs'][6+k]=ac['variations'][j]
            v['axis_shape'][k]=ac['axis_shape'][j]
            v['outer_turn_unprojected'][7+k]=ac['outer_turn_shape'][j]
        v['linear_max']=max(q['max_linear_residual'] for q in v['unprojected']['actual']['variations'])
        v['shape_derivative_method']='complete original analytic Cauchy directions and original linearized cap solve'
        v['shape_derivative_sources']=[sha(a.replace_cap),sha(a.extra_cap)]
        v['polar_derivative_source']=sha(a.cap)
        merged_cap['assembled_from'].append(sha(a.replace_cap))
    a.out.mkdir(parents=True,exist_ok=True)
    for name,data in [('cap72.json',merged_cap),('shoulder72.json',merged_sh)]:
        q=a.out/name;q.write_text(json.dumps(data,separators=(',',':'))+'\n')
        print(name,sha(q))


if __name__=='__main__':
    main()
