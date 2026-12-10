"""Continue the actual marked physical torus with complex area-cycle loads in its full trust-box solve."""
import inspect
import json
from pathlib import Path
from shutil import copyfile

import numpy as np
import coupled_full_character_spectra as parent
from selected_true_area_cycle_input import ID,ZIP
from true_area_triangle_cycles import target_gram,physical,audit
from directed_energy_pairs import integrate,distance

TARGET={}
CHECKS=[]
OUTPUT='the_coupled_complex_three_character_area_and_complete_physical_torus_trial.json'


def goal(ref,shape):
    key=(ref.sha,tuple(shape))
    if key not in TARGET:TARGET[key]=target_gram(ref,shape,parent.Periods,parent.fit.points)
    return TARGET[key]


def metric_values(ref,shape):
    before=parent.metric_values(ref,shape);goal(ref,shape)
    return np.r_[before[:-1],0.,before[-1]]


class Values(parent.Values):
    def periods(self,vs):
        old,rows=super().periods(vs)
        ref=parent.seven.CACHE['ref'];target=goal(ref,self.ph.shape)
        X=self.g['BH'].jets(self.raw)[:,0]
        value,_,(dx,dT)=physical(self.ph,X,self.b,target,True)
        row=self.bh.global_row([dx,dT[:,0],dT[:,1]])
        if len(CHECKS)<3 and (self.t in (0.,1.) or (.39<self.t<.72 and len(CHECKS)==1)):
            rand=np.random.default_rng(16478+len(CHECKS));c=.13*rand.normal(size=(self.bh.B[0].shape[1],3))
            displacement=self.bh.B[0]@c
            derivative=np.stack([self.bh.B[j]@c for j in (1,2)],axis=1).reshape(*self.hT.shape)
            CHECKS.append([float(self.t),*audit(self.ph,X,self.b,target,displacement,derivative,parent.Periods)])
        return np.r_[old[:-1],value,old[-1]],np.vstack((rows[:-1],row,rows[-1:]))


def world_values(K,ts,g,times,ref,shape):
    B=parent.fit.Basis(parent.fit.points(shape),*parent.fit.SH,1);maps=g['maps'];out=[];parts=[]
    target=goal(ref,shape)
    for t in times:
        w=B.jets(parent.fit.mix(ts,t,K)/parent.fit.DEN)
        j=np.clip(np.searchsorted(maps['knots'],t,side='right')-1,0,len(maps['knots'])-2)
        a=np.clip((t-maps['knots'][j])/(maps['knots'][j+1]-maps['knots'][j]),0.,1.)
        b=((1-a)*maps['centers'][j]+a*maps['centers'][j+1])/int(maps['denominator'])
        P=parent.Periods(w[:,1:3].reshape(*shape,2,3))
        v,components=physical(P,w[:,0],b,target);parts.append(components)
        out.append(np.r_[parent.spectrum(P,w[:,0],b),v,parent.seven.mode(P,w[:,0],b)])
    A=np.stack(out);g0=metric_values(ref,shape);diff=abs(A-g0)
    return dict(target=float(g0[-1]),initial=float(A[0,-1]),terminal=float(A[-1,-1]),range=float(np.ptp(A[:,-1])),
                maximum_error=float(diff[:,-1].max()),peak_time=float(times[diff[:,-1].argmax()]),
                gram_target=g0[:2].tolist(),gram_maximum_error=diff[:,:2].max(0).tolist(),
                complex_cycle_peak=float(A[:,-2].max()),complex_cycle_peak_time=float(times[A[:,-2].argmax()]),
                edge_real_imag_cycle_residuals=np.max(parts,axis=0).tolist())


def prepare_restore():
    replace=parent.exchange.replace_one
    code=inspect.getsource(parent.oldbox.restore)
    code=replace(code,"'last_marked_character_receipt.json'","'actual_complex_gram_parent_receipt.json'")
    code=replace(code,"'last_marked_character_directions.npz'","'actual_complex_gram_parent_directions.npz'")
    code=replace(code,"period['parent']!=seven.RUN","period['parent']!=accepted_parent")
    env={**parent.oldbox.__dict__,'PARENT':ID,'ZIP':ZIP,'accepted_parent':parent.PARENT,'KEY':parent.FINAL}
    exec(compile(code,'restore-the-actual-character-spectrum-physical-torus','exec'),env)
    return env['restore']


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    prev=json.loads((p/'actual_complex_gram_parent_receipt.json').read_text())
    steps=9+int(prev['chosen'] is not None)
    replace=parent.exchange.replace_one
    raw=inspect.getsource(parent.restore_directions)
    raw=replace(raw,"'returned_full_box_directions.npz'","'actual_complex_gram_parent_directions.npz'")
    env={**parent.__dict__,'prepare_restore':prepare_restore,'world_values':world_values,'metric_values':metric_values,'Values':Values}
    exec(compile(raw,'physical-direction-archive-at-the-returned-shape','exec'),env)
    code=inspect.getsource(parent.assemble)
    code=replace(code,'rh=12','rh=13')
    code=replace(code,"'rank=min(5,int'","'rank=min(6,int'")
    code=replace(code,'((8,-1),(10,-3),(11,-2))','((8,-1),(10,-4),(11,-3),(12,-2))')
    exec(compile(code,'complete-physical-box-and-signed-complex-cycles','exec'),env)
    env['assemble'](p,steps,prev['chosen'] is None)
    rec=json.loads((out/parent.seven.RECEIPT).read_text())
    selected=rec['chosen'];cache=parent.seven.CACHE
    if rec['previous_world_sha']!=cache['source'] or rec['target_sha']!=cache['target']:
        raise ArithmeticError('different physical shape or target')
    data=dict(parent=ID,source=cache['source'],target=cache['target'],marked_knots=cache['ids'],
              initial_trial_integrals=cache['matrix_intervals'],initial_pair_ratios=cache['initial_pairs'],
              baseline=rec['mode_baseline'],selected=selected,cycle_physical_audits=CHECKS,box=parent.oldbox.STATE['box'])
    if selected is not None:
        with np.load(out/parent.seven.RAW) as z:
            Y=parent.fit.Projector().world(cache['K'],z['selected_ticks'])
            if parent.fit.digest(Y)!=str(z['world_sha']):raise ArithmeticError('integer physical selection mismatch')
        mats,cnt=integrate([Y[i] for i in cache['ids']],out)
        data.update(final_world=parent.fit.digest(Y),final_trial_integrals=[list(map(str,m)) for m in mats],
                    final_pair_ratios=[list(map(str,distance(m,mats[0]))) for m in mats[1:]],
                    final_counts=cnt,actual_trial=rec['trials'][selected])
        for n,suffix in ((parent.seven.RECEIPT,'_receipt.json'),(parent.seven.RAW,'_directions.npz')):
            copyfile(out/n,out/(parent.seven.TAG+str(steps+1).zfill(4)+suffix))
    parent.fit.report(out,OUTPUT,data)
    print('complex triangles of the true physical harmonic measures',data,flush=True)


if __name__=='__main__':main()
