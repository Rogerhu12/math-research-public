"""Measure only missing natural couplings and the two families of new virtual work."""
import numpy as np

import amplitude_H010_low30_registered_radial_and_material_extension_4f20805d as source

owner, shared, radial, require = source.owner, source.shared, source.radial, source.require


def measure(a,model,rule,tag,signature,z,g,oldmap,rad,phase,old_obs,need_metric):
    data=dict(energy=np.zeros(2),added_radial=np.zeros(264),added_material=np.zeros(36),
              original_probe=np.zeros(1),min_area=np.full(1,np.finfo(float).max))
    bulk=np.arange(model.basis.size).reshape(model.basis.shape)
    mixed=bulk[:,90:120].ravel()
    old24=np.arange(3975,3999)
    probe=np.zeros(4035)
    ids=np.unique([0,17,111,3696,3710,3711,3734,int(np.argmax(np.abs(g)))])
    probe[oldmap[ids]]=np.cos(.55*(ids+1))
    zero=np.zeros_like(z)
    tests=[np.cos(f*(1+np.arange(len(z))))/np.sqrt(len(z)) for f in (.39,.713)]
    if need_metric:
        data.update(meridian_phase=np.zeros((990,36)),reverse_meridian_phase=np.zeros((990,36)),
                    radial24=np.zeros((264,24)),reverse_radial24=np.zeros((264,24)),actions=np.zeros((2,4035)))
    def step(term,s):
        chart,side,lo,hi=term
        q=owner.metric.pieces.ChartBlock(rule,chart,side,slice(lo,hi))
        b,j0,_=next(radial.SplitQuadrature(model,q,False).blocks())
        require(len(b.basis.extra)==75 and b.basis.shape==(11,120,3) and b.h==.1,
                'Wrong H010 material source dimensions')
        _,f,wm,wb,area=owner.forces(b,z)
        s['energy']+=(wm.sum()/1000.,wb.sum()/1000.)
        s['min_area'][0]=min(s['min_area'][0],np.min(area/j0))
        b264=owner.geometry.subset(b.basis,112,120,[])
        s['added_radial']+=b264.adj(f)
        v=np.stack(b.basis.extra[39:])
        s['added_material']+=v[:,1:].reshape(36,-1)@f.ravel()
        s['original_probe'][0]+=np.vdot(b.basis.apply(probe)[1:],f).real
        if not need_metric:
            return
        T=owner.metric.local_material_tangent(b,zero)
        b990=owner.geometry.subset(b.basis,90,120,[])
        for key,old_basis,newcols in (('meridian_phase',b990,v),('radial24',b264,b.basis.extra[15:39])):
            J=owner.screen.jets_matrix(newcols)
            for label,t in ((key,T),('reverse_'+key,T.swapaxes(-1,-2))):
                response=t@J
                for column in range(J.shape[-1]):
                    force=response[...,column].reshape(*response.shape[:2],5,3).transpose(2,0,1,3)
                    s[label][:,column]+=old_basis.adj(force)
        action=b.hessian_action(zero)
        for i,test in enumerate(tests):
            s['actions'][i]+=action(test)
    folder=a.out/'joined_source';folder.mkdir(exist_ok=True)
    rec=owner.column.chord.durable(a,folder/(tag+'.npz'),
        dict(frame=signature,old_physical=radial.digest(g),embedded=radial.digest(z),rule=tag),
        rule,data,step)
    require(rec['blocks']==(328 if tag=='G3' else 556) and
            np.allclose(data['energy'],[old_obs['membrane_J'],old_obs['bending_J']],atol=2e-12,rtol=2e-8) and
            np.isclose(data['original_probe'][0],probe[oldmap]@g,atol=1e-8,rtol=2e-8) and
            np.isclose(data['min_area'][0],old_obs['min_area_ratio'],atol=1e-10,rtol=1e-8),
            'The existing physical variation, energy or material area changed')
    gradient=np.zeros_like(z)
    gradient[oldmap]=g
    gradient[rad]=data['added_radial']
    gradient[phase]=data['added_material']
    rec.update(old_force_sha256=radial.digest(g),full_force_sha256=radial.digest(gradient),
               added_radial_work_Nmm=data['added_radial'].tolist(),added_material_work_Nmm=data['added_material'].tolist())
    if need_metric:
        H=model._reference
        rec['new_natural_blocks']={}
        for key,i,j in (('meridian_phase',mixed,phase),('radial24',rad,old24)):
            fwd=data[key];rev=data['reverse_'+key]
            skew=owner.metric.relative(fwd,rev)
            require(skew<=1e-7,'The measured natural bilinear form changed under interchange')
            block=.5*(fwd+rev)
            H[np.ix_(i,j)]=block;H[np.ix_(j,i)]=block.T
            rec['new_natural_blocks'][key]=dict(shape=list(block.shape),sha256=radial.digest(block),skew=skew)
        err=[owner.metric.relative(H@test,a0) for test,a0 in zip(tests,data['actions'],strict=True)]
        require(max(err)<=2e-8,'The combined original matrices and new couplings differ from the physical Hessian')
        rec['full_natural_HVP_relative']=err
    return gradient,rec
