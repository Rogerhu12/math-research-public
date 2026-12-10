"""Open the exact accepted world and material layers after both disjoint period-window changes."""
import inspect,json
from pathlib import Path
import numpy as np
from flint import arb
import joint_period_physical_torus_step as fit
import full_world_from_accepted_disjoint_profiles as seed
import continue_two_window_worlds_with_actual_period_matrices as continued
from integrable_rotating_cylinder_world import physical_jets

RUN=48547826040
SUMMARY='successive_worlds_after_the_two_disjoint_physical_period_repairs_with_the_same_three_certified_harmonic_matrices.json'


class Actual:
    def __init__(self,p):
        bound=json.loads((p/'bound_complete_physical_parent.json').read_text())
        ledger=json.loads((p/SUMMARY).read_text())
        if bound['run']!=RUN or bound['sha256']!='a67cf2c54de6d0472a7aff750e4d999ad457d94ef0471dcbc09cf21ff964626c' or ledger['parent']!=continued.RUN or ledger['seed']!=continued.WORLD:
            raise ArithmeticError('wrong post-window physical continuation')
        history=[f'accepted_full_period_step_{j:04d}' for j in range(1,5)]
        s=inspect.getsource(fit.main);key='    seed_details=None'
        if s.count(key)!=1:raise ArithmeticError('cannot restore exact native physical prefix')
        s=s[:s.index(key)]+'    return K,ts,g,layers,proof,proj,ref\n'
        env=fit.__dict__.copy();exec(compile(s,'physical-prefix-before-two-real-windows','exec'),env)
        K,self.ts,self.g,self.layers,proof,proj,self.ref=env['main'](history,continue_frozen=True)
        prefix=continued.PREFIX
        rec=json.loads((p/(prefix+'0001_receipt.json')).read_text())
        ar=np.load(p/(prefix+'0001_directions.npz'));self.qh=ar['held_material'].copy()
        if str(ar['world_sha'])!=continued.WORLD or rec['target_sha']!=continued.TARGET or self.ref.sha!=continued.TARGET:
            raise ArithmeticError('different initial post-window state or tensor')
        phrase="binding=json.loads((p/'bound_complete_physical_parent.json').read_text())"
        old=inspect.getsource(seed.Seed)
        if old.count(phrase)!=1:raise ArithmeticError('unexpected physical patch constructor')
        env={**seed.__dict__,'saved_binding':rec['physical_seed']['source']}
        exec(compile(old.replace(phrase,'binding=saved_binding'),'two-window-physical-source','exec'),env)
        K,_=env['Seed']()(p,K,self.ref.sha)
        if fit.digest(K)!=rec['previous_world_sha']:raise ArithmeticError('incorrect replay of both actual patches')
        tags=[prefix+'0001']+[r['tag'] for r in ledger['done'] if r['selected'] is not None]
        self.K,self.proof,_=fit.restore_selected_steps(p,tags,K,self.layers,proof,proj,self.ref.sha,self.g['locks'].radius)
        self.world=fit.digest(self.K);last=[x for x in ledger['done'] if x['selected'] is not None]
        if self.world!=(last[-1]['candidate'] if last else ledger['seed']):raise ArithmeticError('incorrect last accepted physical field')
        self.B=self;self.signed=[arb(z['lower']).lower() for z in self.proof['signed']]
        self.D=arb(self.proof['initial_physical_diameter']).upper();self.r=np.nextafter(float((self.D/10).upper()),np.inf)
        self.raw_mark_scale=(arb(self.proof['raw_diameter']).lower()*arb(self.proof['physical_s0'][0]).lower()).lower()
        self.image=arb(self.proof['image_motion']).lower();self.area_basis=fit.Basis(fit.points((97,109),.437),*fit.SH,1)
    def query(self,t,q):
        W=physical_jets(self.K,self.ts,t,fit.context_at(self.g,self.ts,t,self.layers),q,self.area_basis)
        T=W[:,1:3];n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
        B=np.einsum('pia,pa->pi',W[:,3:],n)[:,[0,1,1,2]].reshape(-1,2,2)
        return W[:,0],T,n,-B@np.linalg.solve(T@T.swapaxes(-1,-2),T)
