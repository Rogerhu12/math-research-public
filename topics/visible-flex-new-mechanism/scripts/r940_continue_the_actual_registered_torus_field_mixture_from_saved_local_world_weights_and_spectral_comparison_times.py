"""Continue only absent local physical fits and unchecked material times from the native archive."""
import inspect
import continuous_registered_mixtures_of_actual_physical_fields as original


def main():
    s=inspect.getsource(original.main)
    edits=[["    save()\n    for i,t in enumerate(nodes[1:],1):","    previous=Path('previous')\n    checkpoint=json.loads((previous/'partial_registered_mix_after_the_native_time_limit.json').read_text())\n    if checkpoint['base_world']!=saved.WORLD or checkpoint['previous_selection']!=oldsel or checkpoint['target']!=record['target']:\n        raise ArithmeticError('wrong partial time-mix movie')\n    with np.load(previous/'partial_registered_mix_after_the_native_time_limit.npz') as z:\n        if str(z['source'])!=saved.WORLD or int(z['weight_denominator'])!=WD or int(z['parent_selection'])!=oldsel or not np.array_equal(z['nodes'],nodes) or not np.array_equal(z['physical_clock'],clock):\n            raise ArithmeticError('different partial time nodes or Fourier field')\n        weights[:]=z['weights']\n    S.update(checkpoint);done=len(S['local']);ntest=int(S.get('compared_times',0))\n    if done>len(nodes)-1 or any(float(row[0])!=nodes[i] or not np.array_equal(row[3],weights[i]) for i,row in enumerate(S['local'],1)) or np.any(weights[done+1:]):\n        raise ArithmeticError('inconsistent retained local material field')\n    if ntest and done!=len(nodes)-1:raise ArithmeticError('comparison before local fits finished')\n    S['restored_local_nodes']=done;S['restored_comparison_times']=ntest\n    print('restored the actual independently stored local world gains and tested times',done,len(nodes)-1,ntest,flush=True)\n    save()\n    if S['finished']:return\n    for i,t in enumerate(nodes[1:],1):\n        if i<=done:continue"],["        if i%12==0:save()","        save()\n        if i%10==0:print('completed new local physical time',i,len(nodes)-1,flush=True)"],["    for j,t in enumerate(tests):\n        s=model.state(t);w=interpolate(nodes,weights,t)/WD","    if ntest:\n        cost[:]=np.asarray(S['peaks']);worst[:]=np.asarray(S['worst_sites'])\n        if not 0<=ntest<=len(tests):raise ArithmeticError('saved comparison extent')\n    for j,t in enumerate(tests):\n        if j<ntest:continue\n        s=model.state(t);w=interpolate(nodes,weights,t)/WD"],["if (j+1)%40==0:","if (j+1)%10==0:"]]
    for old,new in edits:
        if s.count(old)!=1:raise ArithmeticError('unexpected original mixture implementation')
        s=s.replace(old,new)
    env=dict(original.__dict__)
    exec(compile(s,'saved_registered_torus_continuation','exec'),env)
    env['main']()


if __name__=='__main__':main()
