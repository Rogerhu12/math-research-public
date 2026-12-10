"""Use all physical and material variables on the actual returned marked-character world."""
from pathlib import Path
import inspect,json
from shutil import copyfile
import numpy as np
from scipy.linalg import eigh
from flint import arb
import seventh_physical_marked_area_mode as seven
import joint_period_physical_torus_step as fit
import projected_harmonic_tensor_control_space as reduced
import exchange_held_returned_physical_sites as exchange
from full_interpolated_box_minimax import full_direction
from directed_energy_pairs import integrate,distance

from accepted_character_parent import PARENT,ZIP
SERIES=seven.TAG
KEY='the_seventh_exchanged_world_and_its_physical_harmonic_area_mode_with_genuine_certified_period_pairs.json'
FINAL='the_actual_marked_character_world_with_a_joint_all_variable_minimax_direction.json'
STATE={}


def restore(p,K,ts,q,ref):
    bound=json.loads((p/'bound_complete_physical_parent.json').read_text())
    period=json.loads((p/KEY).read_text());rec=json.loads((p/'last_marked_character_receipt.json').read_text())
    choice=rec['chosen'];sha=fit.digest(K)
    expected=period['final_world'] if choice is not None else period['source']
    if (bound['run']!=PARENT or bound['sha256']!=ZIP or period['selected']!=choice or
            period['parent']!=seven.RUN or expected!=sha or ref.sha!=period['target'] or ref.sha!=exchange.TARGET):
        raise ArithmeticError('wrong returned marked-area world, selection or tensor')
    with np.load(p/'last_marked_character_directions.npz') as data:
        if (not np.array_equal(q,data['held_material']) or str(data['target_sha'])!=ref.sha or
                str(data['previous_sha'])!=period['source'] or (choice is not None and str(data['world_sha'])!=sha)):
            raise ArithmeticError('the true parent held set or integer world changed')
    base=rec['trials'][choice]['period'] if choice is not None else rec['baseline_H']
    old=json.loads((p/seven.SAVED).read_text())
    where={tuple(k):i for i,k in enumerate(np.rint(q*2**31).astype(np.int64))}
    exchange.EXCHANGE.clear()
    for t,u,v,side,*_ in old['rows']:
        exchange.EXCHANGE.setdefault(t,set()).add((where[tuple(np.rint([u*2**31,v*2**31]).astype(np.int64))],int(side)))
    knots=period['marked_knots']
    tables=period['final_trial_integrals'] if choice is not None else period['initial_trial_integrals']
    table={int(i):list(map(arb,a)) for i,a in zip(knots,tables)}
    ids=sorted(set(knots).union(int(np.argmin(abs(ts-t))) for t in base[3:5]))
    missing=[i for i in ids if i not in table];counts=[]
    if missing:
        matrices,counts=integrate([K[i] for i in missing],Path('world'))
        table.update(zip(missing,matrices))
    mat=[table[i] for i in ids]
    hh=[]
    for m in mat:
        a,b,c=[float(v.mid()) for v in m];hh.append(np.array([[a,b],[b,c]]))
    dirs=np.vstack([eigh(m,hh[0])[1].T for m in hh[1:]])
    start=[list(map(str,distance(m,mat[0]))) for m in mat[1:]]
    seven.CACHE.update(ids=ids,source=sha,target=ref.sha,K=K,ts=ts,ref=ref,directions=dirs,matrix=mat,
                       matrix_intervals=[list(map(str,m)) for m in mat],initial_pairs=start,counts=counts,audit=[])
    STATE.update(inherited_ids=knots,newly_integrated_ids=missing,source=sha)
    hot=np.unique(np.r_[list(exchange.EXCHANGE),ts[ids]])
    k=np.clip(np.searchsorted(ts,hot,side='right')-1,0,len(ts)-2)
    sites=sorted({i for v in exchange.EXCHANGE.values() for i,_ in v})
    return hot,ts[np.unique(np.r_[k,k+1])],q[sites]



def restore_directions(p,nodes,K,ref):
    with np.load(p/'last_marked_character_directions.npz') as bank:
        if str(bank['previous_sha'])!=fit.digest(K) or str(bank['target_sha'])!=ref.sha:
            raise ArithmeticError('old full integrated directions do not match the actual baseline')
        old=bank['nodes'];D=bank['full_integrated_directions']
        i=np.clip(np.searchsorted(old,nodes,side='right')-1,0,len(old)-2)
        w=np.clip((nodes-old[i])/(old[i+1]-old[i]),0.,1.)
        out=(1-w[None,:,None])*D[:,i]+w[None,:,None]*D[:,i+1]
    return list(out),[dict(reused_full_integrated_directions=True,old_nodes=len(old),new_nodes=len(nodes))]


def build_program():
    replace=exchange.replace_one
    wrapper=inspect.getsource(seven.main)
    # Keep the complete previous nonlinear acceptance, except for a comparison with an obsolete second tensor.
    inject="""    s=replace(s,"if old['peak']>old_metric['peak']+1e-7 or hh[-1]>hb[-1]+1e-7:continue",
                "if hh[-1]>hb[-1]+1e-7:continue")
    key='    for power,hweight,gweight in ((.5,1.45,.55),(3.,2.65,.95)):'
    left=s.index(key);right=s.index('    dx,qp,qp_raw=correction',left)
    if STEP==7:
        fresh='    dirs,ls=restore_directions(Path("previous"),nodes,K,ref)\\n'
        s=s[:left]+fresh+s[right:]
    key='        old=stats(Y,ts,g,nextls,test,qheld,A,original_L)[0] if ref is not original else val'
    s=replace(s,key,'        if u["harmonic_area_mode"]["maximum_error"]>wave_base["maximum_error"]+1e-7:continue\\n'+key)
    s=replace(s,'    dx,qp,qp_raw=correction',
                '    full_box,box_info=full_direction(rows,motion,nodes,vref,.0075)\\n    dirs.append(full_box);STATE["box"]=box_info\\n    dx,qp,qp_raw=correction')
    s=replace(s,'info=dict(accepted_history=list(history),','info=dict(full_physical_box=STATE["box"],accepted_history=list(history),')
    r=inspect.getsource(reduced.correction)"""
    wrapper=replace(wrapper,'    r=inspect.getsource(reduced.correction)',inject)
    wrapper=replace(wrapper,"'n=len(nodes);rh=9'","'n=len(nodes);rh=10'")
    wrapper=replace(wrapper,'    rr=reduced.__dict__.copy();',
                    """    r=replace(r,'    D[:,:,0]=directions[0];D[:,:,1]=directions[1]',
                    '    D[:,:,0]=directions[0];D[:,:,1]=directions[1];D[:,:,9]=directions[2]')
    rr=reduced.__dict__.copy();""")
    wrapper=replace(wrapper,'CACHE=CACHE,world_modes=world_modes,','CACHE=CACHE,world_modes=world_modes,full_direction=full_direction,STATE=STATE,restore_directions=restore_directions,')
    wrapper=replace(wrapper,'for j in range(1,8)','for j in range(1,STEP+1)')
    wrapper=replace(wrapper,"TAG+'0008'+suff","TAG+str(STEP+1).zfill(4)+suff")
    wrapper=replace(wrapper,"result=dict(parent=RUN,","result=dict(full_space_minimax=STATE['box'],inherited_energy_knots=STATE['inherited_ids'],new_energy_knots=STATE['newly_integrated_ids'],parent=PARENT,")
    wrapper=replace(wrapper,"'"+KEY+"'","FINAL")
    receipt=json.loads((Path('previous')/'last_marked_character_receipt.json').read_text())
    env={**seven.__dict__,**globals(),'prepare':restore,'STEP':7+int(receipt['chosen'] is not None)}
    exec(compile(wrapper,'all-coefficients-physical-minimax','exec'),env)
    return env['main']


if __name__=='__main__':
    build_program()()
