"""Read both physical gradients on each corrected shape and retain source-block progress."""
from pathlib import Path
import time
import numpy as np
import amplitude_radial_equilibrium_4f20805d as radial
import amplitude_radial_finish_4f20805d as pieces
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_multithickness_registered_sweeps_4f20805d as sweeps
import fold_source_blocks_4f20805d as blocks
from fold_wall_complete_material_virtual_work_4f20805d import forces
from amplitude_multithickness_source_geometry_4f20805d import require
from amplitude_joint_material_half_space_4f20805d import replay


class CheckedRule(radial.SplitQuadrature):
    """The standard source energy-gradient; final evaluations also measure all canonical forces."""
    def __init__(self,model,rule,folder,contract,args):
        super().__init__(model,rule,False)
        self.folder,self.contract,self.args=folder,contract,args

    def energy_gradient(self,x):
        E=0.;g=np.zeros_like(x)
        for block,_,_ in self.blocks():
            if time.monotonic()>=self.args.deadline:
                raise TimeoutError('Last accepted field saved before an incomplete trial sweep')
            e,v=block.energy_gradient(x)
            E+=e;g+=v
        return E,g

    def fields(self,x):
        model=self.shell;rule=self.rule;order=rule.meta['order']
        source_hash=nested.signature(dict(physical=self.contract,field=radial.digest(x),rule=rule.meta))
        folder=self.folder/source_hash
        folder.mkdir(parents=True,exist_ok=True)
        prefix=folder/'physical.npz'
        data=dict(energy=np.zeros(2),peaks=np.zeros(3),minarea=np.array(np.finfo(float).max),
                  gradient=np.zeros(model.size),canonical=np.zeros(model.canonical.size),replay=np.zeros((39,6)))
        start=0
        all_blocks=blocks.spans(rule)
        require(len(all_blocks)==(328 if order==3 else 556),'Different physical source coverage')
        if prefix.exists():
            with np.load(prefix,allow_pickle=False) as z:
                require(str(z['signature'])==source_hash and 0<int(z['done'])<=len(all_blocks),'Wrong corrected source prefix')
                start=int(z['done'])
                for key,v in data.items():
                    require(z[key].shape==v.shape and np.isfinite(z[key]).all(),'Changed source payload '+key)
                    data[key]=z[key].copy()
        for i,(chart,side,sl) in enumerate(all_blocks[start:],start+1):
            tile=pieces.ChartBlock(rule,chart,side,sl)
            (b,j0,sign),=radial.SplitQuadrature(model,tile,False).blocks()
            (can,j1,sign1),=radial.SplitQuadrature(model.canonical,tile,False).blocks()
            # The joint columns are actual old + selected physical columns. Check all omitted
            # canonical six-jets again even if a process-local cache served the first geometry.
            from copy import copy
            original=copy(b);original.basis=copy(b.basis);original.basis.extra=b.basis.extra[:15]
            data['replay']=np.maximum(data['replay'],replay(original,can,model.canonical_indices,
                                                           model.canonical_transform))
            require(sign==sign1 and np.max(abs(j1-j0))<1e-8*max(1.,np.max(abs(j0))) and
                    np.max(abs(b.s.weights-can.s.weights))<1e-8*max(1.,np.max(abs(b.s.weights))),
                    'Different surface chart or source weights')
            y,f,wm,wb,j=forces(b,x)
            data['energy'] += (wm.sum(),wb.sum())
            data['gradient']+=b.basis.adj(f)
            data['canonical']+=can.basis.adj(f)
            data['minarea']=np.minimum(data['minarea'],np.min(j/j0))
            _,_,e,k=b.forms_at(y)
            for p,form in enumerate((e,e-sign*b.h*k/2,e+sign*b.h*k/2)):
                aa,ab,bb=form
                mean=.5*(b.s.ai[0]*aa+2*b.s.ai[1]*ab+b.s.ai[2]*bb)
                radius=np.sqrt(np.maximum(0.,mean**2-b.s.detai*(aa*bb-ab**2)))
                data['peaks'][p]=max(data['peaks'][p],float(np.max(abs(mean)+radius)))
            if i%8==0 or i==len(all_blocks) or time.monotonic()>=self.args.deadline:
                sweeps.write_npz(prefix,signature=source_hash,done=i,**data)
                if i<len(all_blocks) and time.monotonic()>=self.args.deadline:
                    raise TimeoutError('Saved measured source forces and peaks through block '+str(i))
        membrane,bending=data['energy']/1000
        mid,outer,inner=data['peaks']
        obs=dict(total_J=float(membrane+bending),membrane_J=float(membrane),bending_J=float(bending),
            quadrature_mid_abs=float(mid),quadrature_exterior_abs=float(outer),quadrature_interior_abs=float(inner),
            maximum_surface_abs=float(max(outer,inner)),min_area_ratio=float(data['minarea']))
        data['record']=dict(file=str(prefix.relative_to(self.args.out)),sha256=radial.sha(prefix),blocks=len(all_blocks),
            previous_blocks=start,source_sha256=source_hash,field_sha256=radial.digest(x),
            joined_gradient_sha256=radial.digest(data['gradient']),canonical_gradient_sha256=radial.digest(data['canonical']),
            max_represented_six_jet_relative=float(data['replay'].max()))
        return obs,data

    def evaluate(self,x,probes=()):
        require(not len(probes),'No tangent probe is provided by a force-only read')
        obs,data=self.fields(x)
        return obs,data['gradient'],[]
