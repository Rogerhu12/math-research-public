"""Independent readback for proposed rotated directions and actual paired work."""
from pathlib import Path
from hashlib import sha256

PRIOR_READER=["scripts/read_contact_H080_sync657_resume_61_steps_and_initialize_the_first_unstored_ray_4f20805d.py","1bdc2afe1d3f7cc8603e342393c5ccc8562518fcbcab056f5c44556cba0b9d4a"]
_file=Path(__file__).resolve().parents[1]/PRIOR_READER[0]
_source=_file.read_bytes()
if sha256(_source).hexdigest()!=PRIOR_READER[1]:
    raise ValueError('Different previous measured-work reader')
_defs,_sep,_cli=_source.decode().partition("if __name__ == '__main__':")
if not _sep:raise ValueError('Missing reader arguments')
exec(compile(_defs,str(_file),'exec'),globals())
import contact_H080_sync657_select_rotated18_for_new_directions_4f20805d as execution

OUTER=["scripts/contact_H080_sync657_select_rotated18_for_new_directions_4f20805d.py","0f80791db157fb1aad086d6d5d7f81e5d2cfb536b28dce8f44f01a45f65b9d94"]
BRIDGE_SCHEMA='q151-read-H080-sync657-rotated18-v1'

def check_new_proposal(bank,core,ray,ref,i,issuer,audit,first):
    meta,a=original.named_arrays(bank.get(ref[0],ref))
    tag=meta['rotated_selection']
    model=meta['positive32_coupled_model']
    mm,arr=original.named_arrays(bank.relative(core.FOLDER,model['matrix']))
    g,v,H=a['g'],a['delta'],arr['matrix']
    incoming=bank.document(core.FOLDER+'/accepted_updates/'+str(i-1)+'.json')['next_radius']
    selected=meta['radius']
    rotated=tag['method']==execution.RAY
    check(meta['i']==i and tag['i']==i and i>=issuer['boundary'] and
          tag['issuer']==issuer and tag['opening']==(i==first) and
          tag['incoming']==incoming and tag['selected']==model['radius']==selected and
          tag['method']==mm['owner']['shift_method'] and
          tag['shift']==meta['shift']==model['shift'] and
          tag['matrix']==model['matrix_sha256']==original.raw(H) and
          tag['gradient']==model['g']==original.raw(g) and
          tag['delta']==model['delta']==original.raw(v) and
          set(a)=={'x','d','g','delta'} and H.shape==(652,652) and
          v.shape==g.shape==(652,) and all(x.dtype==np.float64 for x in (H,v,g)),
          'Changed recorded direction or model coordinates')
    proposed=list(dict.fromkeys((execution.POLICY['opening_radii'] if i==first else [])+[incoming]))
    attempts=tag['attempts']
    check(attempts and [x[0] for x in attempts]==proposed[:len(attempts)] and
          all(x[1]!='rotated18' for x in attempts[:-1]),
          'Missing prior attempted radius or repeat of a successful selection')
    if rotated:
        check(attempts[-1]==[selected,'rotated18'] and
              math.isfinite(tag['rotation_defect']) and tag['rotation_defect']>=0,
              'Unexpected selected rotation')
        exact=original.producer.module(execution.POLICY['model_check'])
        observed=exact.reference_check(H,g,v,selected,tag['rotated_drop_Nmm'])
        check(observed==tag['exact'] and observed['within_closed_ball'] and observed['descent'] and
              observed['discrepancy_over_model_drop']<=execution.POLICY['exact_model_tolerance'] and
              abs(tag['direct_drop_Nmm']/observed['drop_Nmm']-1)<=execution.POLICY['exact_model_tolerance'],
              'Different original dyadic model or non-descent')
        slope,curvature=model['slope_Nmm'],model['curvature_Nmm']
        audit.reduction(i,'original directional drop',652,
            tag['direct_drop_Nmm'],-slope-.5*curvature,
            float(abs(v)@abs(g))+.5*float(abs(v)@(abs(H)@abs(v))))
    else:
        check(tag['method']==core.DIRECTION and tag['exact'] is None and
              selected==incoming and len(attempts)==len(proposed) and
              attempts[-1][1]!='rotated18','Changed original shifted fallback')
    return dict(i=i,source=ref,matrix=model['matrix'],radius=selected,original_radius=incoming,
                extended=rotated,selection=tag,actual_new_balance_inferred=False)


def shift_method(meta,core):
    tag=meta.get('rotated_selection')
    if tag is None:
        return core.DIRECTION
    check(tag['method'] in (execution.RAY,core.DIRECTION),'Unsupported reported method')
    return tag['method']


_anchor="    changed = body\n"
_edit="    pairs=pairs+((\"shift_method=mm['owner']['shift_method']==core.DIRECTION,\", \"shift_method=mm['owner']['shift_method']==shift_method(meta,core),\"),)\n"
_scope='scope = dict(original.run.__globals__, actual=actual,'
_run=_defs[_defs.index('def run(args):'):]
check(_run.count(_anchor)==1 and _run.count(_scope)==1,'Different binding of earlier reader')
_run=_run.replace(_anchor,_edit+_anchor).replace(_scope,_scope+' shift_method=shift_method,')
exec(compile(_run,str(HERE)+'::rotation-aware-reader','exec'),globals())

if __name__=='__main__':
    exec(compile("if True:"+_cli,str(HERE)+'::arguments','exec'),globals())
