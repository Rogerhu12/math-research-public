"""Piggyback exact material-B registration on the already required G3/G5 shell integrations."""
from copy import copy
import time
import numpy as np

import amplitude_source_B_registration_4f20805d as registration
import amplitude_G5_meridian_profiles_4f20805d as profiles
import amplitude_radial_equilibrium_4f20805d as radial
from amplitude_radial_profile_4f20805d import RemainingRule
from amplitude_nested_equilibria_4f20805d import signature


def moment_batch(block,fields,regs,x,y,verify):
    b=registration.reference_B(block,verify=verify)
    for i,v in enumerate(fields):
        # OriginalSpans.evaluate temporarily binds block.jets to the one active field.
        pos=y if v is x else block.grid.y0[0]+block.basis.apply(v)[0]
        registration.update(regs[i],b,pos,block.s.weights)


class RegisteredG3(radial.SplitQuadrature):
    def __init__(self,shell,rule,cache,ancillary):
        super().__init__(shell,rule,cache)
        self.ancillary=ancillary
        self.distances={}
        self.active=None

    def evaluate(self,x,probes=()):
        key=radial.digest(x)
        fields={key:x}
        fields.update({k:v for k,v in self.ancillary.items() if k not in self.distances and k!=key})
        self.active=(x,fields,[registration.new_moments() for _ in fields],set())
        try:
            result=super().evaluate(x,probes)
            _,_,regs,chartset=self.active
            if len(chartset)!=4 or any(r.blocks!=328 for r in regs):
                raise ValueError('B registration did not cover the full G3 source rule')
            for k,reg in zip(fields,regs,strict=True):
                self.distances[k]=reg.result()
            return result
        finally:
            self.active=None

    def blocks(self):
        for block,j,sign in super().blocks():
            yield block,j,sign
            if self.active is not None:
                x,fields,regs,chartset=self.active
                key=(bool(block.grid.dq[0]<0),int(block.grid.side[0]))
                moment_batch(block,fields.values(),regs,x,block.jets(x)[0],key not in chartset)
                chartset.add(key)


def fine(a,model,rule,x,ancillary,contract):
    fields={radial.digest(x):x}
    fields.update({k:v for k,v in ancillary.items() if k not in fields})
    regs=[registration.new_moments() for _ in fields]
    sig=signature(dict(origin=contract,fields=list(fields),rule=rule.meta,metric='proper_Kabsch_area_A'))
    fp=a.out/'states'/'fine_response.npz'
    en=np.zeros(2)
    pk=np.zeros(3)
    where=np.zeros((3,4))
    g=np.zeros(model.size)
    area=np.inf
    done=0
    if fp.is_file():
        with np.load(fp,allow_pickle=False) as z:
            if str(z['contract'])!=sig:
                raise ValueError('Different fields or source rule in G5 checkpoint')
            for name,array in [('energy',en),('peak',pk),('where',where),('gradient',g)]:
                if z[name].shape!=array.shape or not np.isfinite(z[name]).all():
                    raise ValueError('Invalid G5 array '+name)
                array[:]=z[name]
            done=int(z['completed'])
            area=float(z['area'])
            regs=[registration.restored(row) for row in z['moments']]
            if len(regs)!=len(fields) or any(r.blocks!=done for r in regs) or not 0<=done<=556:
                raise ValueError('Incorrect saved registration block count')
    checked=set()
    def save():
        profiles.save_npz(fp,contract=sig,completed=done,energy=en,peak=pk,where=where,gradient=g,area=area,
                          moments=np.stack([registration.packed(m) for m in regs]))
        radial.save(a.out/'fine_bank.json',dict(blocks=done,total=556,sha256=radial.sha(fp),contract=sig))
    for b,j0,sign in radial.SplitQuadrature(model,RemainingRule(rule,done),False).blocks():
        if time.monotonic()>=a.deadline:
            if done: save()
            raise TimeoutError('Source G5 readback stopped at a recoverable tile boundary')
        base=copy(b)
        y=b.jets(x)
        base.jets=lambda _:y
        _,gg=base.energy_gradient(x)
        g+=gg
        _,jac,e,k=base.forms_at(y)
        en+=[base.s.invariant(e,base.Cm)[0].sum()/1000.,base.s.invariant(k,base.Cb)[0].sum()/1000.]
        area=min(area,float(np.min(jac/j0)))
        for j,v in enumerate((e,e-sign*b.h*k/2,e+sign*b.h*k/2)):
            z=profiles.strain_abs(b.s,v)
            ir,ia=np.unravel_index(np.argmax(z),z.shape)
            if z[ir,ia]>pk[j]:
                pk[j]=z[ir,ia]
                where[j]=[int(b.grid.dq[0]<0),b.grid.side[ir],b.grid.q[ir],b.grid.u[ia]]
        tag=(bool(b.grid.dq[0]<0),int(b.grid.side[0]))
        moment_batch(b,fields.values(),regs,x,y[0],tag not in checked)
        checked.add(tag)
        done+=1
        if done%24==0 or done==556:
            save()
    if done!=556:
        raise ValueError('Incomplete independent source readback')
    keys=('quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs')
    locations={name:dict(chart='shoulder' if w[0] else 'cap',side=int(w[1]),source_q=float(w[2]),
                         azimuth_deg=float(np.rad2deg(w[3]))) for name,w in zip(keys,where)}
    obs=dict(membrane_J=float(en[0]),bending_J=float(en[1]),total_J=float(en.sum()),min_area_ratio=float(area),
             G5_sampled_peak_locations=locations,**dict(zip(keys,pk)))
    return obs,g,{k:r.result() for k,r in zip(fields,regs,strict=True)}
