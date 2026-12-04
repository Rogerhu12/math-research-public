"""Measure the missing twelve material-phase virtual works of real F15 held fields on a common source grid."""
from copy import copy
from pathlib import Path

import numpy as np
from scipy.linalg import eigh,lstsq

from contact_F15_30deg_fine_4f20805d import check,raw
from contact_multiple_source_tiles_4f20805d import _atomic_state


def phase_reference(old,fine,H0,allowed_frames):
    """Retain a measured native reference. Twelve true natural actions complete the border for all fixtures."""
    n=old.size
    check(fine.size==n+12 and old.K==fine.K and old.M==fine.M==8 and H0.shape==(n,n),
          'Different physical displacement chart')
    H=np.empty((n+12,n+12));H[:n,:n]=H0
    action=fine.hessian_action(np.zeros(n+12))
    for j in range(n,n+12):
        v=np.zeros(n+12);v[j]=1;H[:,j]=action(v)
    H[n:,:n]=H[:n,n:].T;H[n:,n:]=(H[n:,n:]+H[n:,n:].T)/2
    probes=[]
    for frequency in (.619,1.117):
        v=np.cos((1+np.arange(n+12))*frequency);v/=np.linalg.norm(v)
        truth=action(v);rel=np.linalg.norm(H@v-truth)/np.linalg.norm(truth)
        check(rel<2e-8,'The measured reference border differs from its direct native shell action')
        probes.append(float(rel))
    old._reference=H0;fine._reference=H
    old_frames={};new_frames={}
    for end,frame in allowed_frames.items():
        from q151_ritz import D
        A0,W0=frame
        top,low=(fine.frame(((fine.grid.d<=.1*D)&(fine.grid.side==sgn))[:,None]) for sgn in (1,-1))
        A=top if end=='free' else np.vstack((top,low[-1]))
        m=6 if end=='free' else 7
        check(end in ('free','sync') and A.shape==(m,n+12) and W0.shape==(n,n-m) and A0.shape==(m,n)
              and max(np.linalg.norm(A[:,:n]-A0,axis=1)/np.linalg.norm(A0,axis=1))<2e-10,'Wrong upper/lower physical controls')
        scales=np.linalg.norm(A0,axis=1)[:,None]
        lift,_,rank,_=lstsq(A0/scales,A[:,n:]/scales,lapack_driver='gelsy')
        check(rank==m,'Missing physical pose row')
        oldW=np.vstack((W0,np.zeros((12,n-m))));cols=np.vstack((-lift,np.eye(12)))
        def eigen_scale(G):
            vals,V=eigh((G+G.T)/2);floor=max(1e-10,float(vals[-1])*1e-13)
            check(np.isfinite(vals).all() and vals[0]>=-1e-9*max(1.,vals[-1]),'Indefinite native reference metric')
            return vals,V,np.maximum(vals,floor)
        _,V,den=eigen_scale(oldW.T@H@oldW);cross=oldW.T@H@cols
        cols-=oldW@(V@((V.T@cross)/den[:,None]))
        vals,V,den=eigen_scale(cols.T@H@cols)
        modes=(cols@V)/np.sqrt(den)
        W=np.column_stack((oldW,modes))
        check(np.array_equal(W[:n,:n-m],W0) and not np.any(W[n:,:n-m]) and np.linalg.matrix_rank(W)==n+12-m
              and np.max(abs((A/np.linalg.norm(A,axis=1)[:,None])@W))<1e-7,'Incomplete allowed material-phase chart')
        old_frames[end]=dict(A_sha=raw(A0),W_sha=raw(W0))
        new_frames[end]=dict(A=A,W=W,new_reference_spectrum=vals.tolist(),new_scales=den.tolist())
    return new_frames,dict(physical_coordinates=n+12,reference_action_relative=probes,
                            original_H0_sha256=raw(H0),extended_H0_sha256=raw(H),original_frames=old_frames)


def missing_shell_work(stream,fields,identity,destination,guard,previous=None,save_every=32):
    """Evaluate the twelve missing shape derivatives without repeating any full equilibrium or stored gradient."""
    import json
    fields=dict(sorted(fields.items()))
    names=list(fields)
    n=stream.size-12
    check(fields and all(f['x'].shape==(n,) and f['shell_gradient'].shape==(n,) for f in fields.values()),
          'Different F15 displacement and material gradient')
    check(len(stream.old.basis.extra)==27,'Expected the original fifteen and twelve direct material columns')
    # A retained physical action and the energy independently check each field on the same actual grid.
    direction=np.sin(.827*(1+np.arange(n)));direction/=np.linalg.norm(direction)
    src=dict(source=identity,source_grid=stream.rule,tile_count=len(stream.schedule),direction=raw(direction),
             fields={k:[raw(a['x']),raw(a['shell_gradient']),a['shell_J']] for k,a in fields.items()})
    totals=np.zeros((len(names),14));done=0;comparisons={}
    if previous is not None:
        with np.load(previous,allow_pickle=False) as saved:
            meta=json.loads(saved['metadata'].item());v=saved['totals'].copy()
            check(meta['identity']==src and raw(v)==meta['payload']['totals'] and v.shape==totals.shape
                  and 0<=meta['done']<=len(stream.schedule),'Wrong parent fields or partial material work')
            totals=v;done=meta['done'];comparisons=meta['checks']
    groups={}
    for i,(chart,side,_,_) in enumerate(stream.schedule):groups.setdefault((chart,side),[]).append(i)
    test={g[len(g)//2] for g in groups.values()}
    for i in range(done,len(stream.schedule)):
        guard();block,_=stream.block(i);basis=block.basis
        retained=copy(basis);retained.extra=basis.extra[:-12]
        modes=np.stack([s[1:] for s in basis.extra[-12:]])
        old_action=retained.apply(direction)[1:]
        for j,name in enumerate(names):
            q=fields[name];x=q['x'];full=np.r_[x,np.zeros(12)]
            measured=copy(block);measured.basis=copy(basis)
            y=block.grid.y0+retained.apply(x)
            measured.jets=lambda _,y=y:y
            def reduced(force):
                return np.r_[np.einsum('aruvc,ruvc->a',modes,force,optimize=False),np.vdot(old_action,force).real]
            measured.basis.adj=reduced
            E,g=measured.energy_gradient(full)
            totals[j,:13]+=g;totals[j,13]+=E
            if i in test:
                independent=copy(block);independent.basis=copy(basis)
                e,gfull=independent.energy_gradient(full)
                expected=np.r_[gfull[-12:],gfull[:n]@direction]
                err=float(np.max(abs(g-expected)))
                check(abs(e-E)<1e-10+1e-9*abs(e) and err<1e-9+1e-8*np.max(abs(expected)),
                      'Reduced material work disagrees with the complete original adjoint at the same field')
                comparisons.setdefault(str(i),{})[name]=dict(energy_abs_Nmm=abs(E-e),work_max_abs=err)
        if destination is not None and ((i+1)%save_every==0 or i+1==len(stream.schedule)):
            _atomic_state(Path(destination),dict(identity=src,done=i+1,checks=comparisons,payload={'totals':raw(totals)}),{'totals':totals})
    out={}
    for j,k in enumerate(names):
        q=fields[k];expected=q['shell_gradient']@direction
        err=abs(totals[j,12]-expected);dE=abs(totals[j,13]-1000*q['shell_J'])
        check(dE<=2e-8+2e-8*abs(1000*q['shell_J']) and err<=2e-8+2e-7*abs(expected),
              'Source quadrature energy or retained material work fails at '+k)
        out[k]=dict(new_shell_gradient=totals[j,:12].copy(),retained_work=float(expected),
                    retained_work_abs_error=float(err),shell_energy_abs_error_Nmm=float(dE))
    return out,dict(source=src,restored_tiles=done,computed_tiles=len(stream.schedule)-done,checks=comparisons)
