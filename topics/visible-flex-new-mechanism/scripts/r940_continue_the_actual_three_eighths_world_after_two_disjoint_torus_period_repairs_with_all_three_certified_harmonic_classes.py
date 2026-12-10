"""Preserve the actual post-window prefix and differentiate all three certified time classes again."""
import inspect
import json
from pathlib import Path
from shutil import copyfile
import numpy as np
from flint import arb
from scipy.linalg import eigh
import joint_period_physical_torus_step as fit
import full_world_from_accepted_disjoint_profiles as original
from directed_energy_pairs import integrate,distance

RUN=48531958095
ZIP='14977d11c887e9ef00223f93ba00f4c12ec81a459cbc61e46f487fe84d899fd9'
TARGET='2353fd2469e0447f7a060568b11c1a94804e910af6f20f5b3f63ea7bb431edfd'
WORLD='faa54c2eef8ef9c63699433556b6f9c546d8f967e406facee6fa28b4e66b229d'
PREFIX='accepted_after_the_two_disjoint_period_repairs_'
RECEIPT='the_full_tensor_harmonic_and_physical_contact_joint_step_on_the_actual_released_endpoint_torus.json'
RAW='complete_period_informed_gram_newton_world_material_and_reduced_cone_directions.npz'
PAIR='world_and_material_correction_from_the_true_two_window_seed_with_both_certified_periods.json'


def replace(s,old,new):
    if s.count(old)!=1:raise ArithmeticError('changed shared source fragment '+old[:70])
    return s.replace(old,new)


def marked_directions(record):
    a=record['true_matrices']
    def metric(j):
        x=[float(arb(c).mid()) for c in a[str(j)]]
        return np.array([[x[0],x[1]],[x[1],x[2]]])
    return np.vstack([eigh(metric(j),metric(0))[1].T for j in (140,328)])


class Chain:
    def __init__(self,source,p):
        self.before=np.load(p/(PREFIX+'0001_directions.npz'))
        self.first=json.loads((p/(PREFIX+'0001_receipt.json')).read_text());self.source=source
        binder=json.loads((p/'bound_complete_physical_parent.json').read_text())
        if (binder['run']!=RUN or binder['sha256']!=ZIP or self.first['target_sha']!=TARGET or
                source['candidate']!=WORLD or str(self.before['world_sha'])!=WORLD or
                self.first['trials'][self.first['chosen']]['gain']!=3/8 or
                not all(source['upper_below_old_lower'])):
            raise ArithmeticError('incorrect actual post-window accepted source')
        key="binding=json.loads((p/'bound_complete_physical_parent.json').read_text())"
        code=replace(inspect.getsource(original.Seed),key,"binding=old_binding")
        env={**original.__dict__,'old_binding':self.first['physical_seed']['source']}
        exec(compile(code,'immutable-two-window-input','exec'),env)
        self.original_seed=env['Seed']()
        self.tags=[PREFIX+'0001'];self.true=source
    def install(self,p,K,layers,proof,proj,ref,g):
        incoming,details=self.original_seed(p,K,ref.sha)
        if fit.digest(incoming)!=self.first['previous_world_sha']:
            raise ArithmeticError('the original two physical windows failed to replay')
        new,proof,radii=fit.restore_selected_steps(p,self.tags,incoming,layers,proof,proj,ref.sha,g['locks'].radius)
        self.world=new
        details.update(post_window_tags=self.tags.copy(),new_input=fit.digest(new))
        return new,proof,radii,details


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    chain=Chain(json.loads((p/PAIR).read_text()),p)
    s=inspect.getsource(fit.main)
    marker='    g[\'proof\']=proof;g[\'D\']=float(arb(proof[\'initial_physical_diameter\']).upper())'
    s=replace(s,marker,'''    K,proof,extra,seed_details=chain.install(p,K,layers,proof,proj,ref,g)
    radii.extend(extra)
'''+marker)
    key='    vref=np.log(np.einsum(\'ij,jk,ik->i\',vs,Hsmall,vs))'
    s=replace(s,key,'''    actual=marked_directions(chain.true)
    vs=np.vstack((vs,actual/np.linalg.norm(actual,axis=1)[:,None]))
'''+key)
    env={**fit.__dict__,'chain':chain,'marked_directions':marked_directions}
    exec(compile(s,'full-fit-after-two-real-window-steps','exec'),env)
    history=[f'accepted_full_period_step_{j:04d}' for j in range(1,5)]
    progress=[]
    for i in (2,3):
        env['main'](history,continue_frozen=True)
        rec=json.loads((o/RECEIPT).read_text())
        if rec['previous_world_sha']!=fit.digest(chain.world) or rec['physical_seed']['post_window_tags']!=chain.tags:
            raise ArithmeticError('coupled operator changed its real input')
        if rec['chosen'] is None:
            progress.append(dict(selected=None,parent=rec['previous_world_sha'],trials=rec['trials']))
            break
        z=np.load(o/RAW);new=fit.Projector().world(chain.world,z['selected_ticks'])
        if fit.digest(new)!=str(z['world_sha']):raise ArithmeticError('wrong candidate world')
        j=rec['chosen'];trial=rec['trials'][j]
        mats,counts=integrate([new[k] for k in (0,140,328)],o)
        table={str(k):list(map(str,v)) for k,v in zip((0,140,328),mats)}
        pairs=[list(map(str,distance(m,mats[0]))) for m in mats[1:]]
        sharper=[arb(a[1]).upper()<arb(b[0]).lower() for a,b in zip(pairs,chain.true['pair_result'])]
        tag=PREFIX+f'{i:04d}'
        for name,suffix in ((RECEIPT,'_receipt.json'),(RAW,'_directions.npz')):
            copyfile(o/name,o/(tag+suffix));copyfile(o/name,p/(tag+suffix))
        row=dict(selected=j,actual_parent=rec['previous_world_sha'],candidate=fit.digest(new),gain=trial['gain'],
                 true_matrices=table,pair_result=pairs,counts=counts,strict_improvements=sharper,trial=trial,tag=tag)
        progress.append(row);chain.true=row;chain.tags.append(tag)
        print('actual continuation on both directed period windows and the original tensor',row,flush=True)
        fit.report(o,'successive_worlds_after_the_two_disjoint_physical_period_repairs_with_the_same_three_certified_harmonic_matrices.json',
                   dict(parent=RUN,seed=WORLD,done=progress))
    fit.report(o,'successive_worlds_after_the_two_disjoint_physical_period_repairs_with_the_same_three_certified_harmonic_matrices.json',
               dict(parent=RUN,seed=WORLD,done=progress))
    print('retained certified-pair physical chain',chain.tags,flush=True)


if __name__=='__main__':main()
