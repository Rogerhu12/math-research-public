"""Evaluate new local Cartesian controls on the actually endpoint-corrected closed torus."""
from pathlib import Path
import json
import numpy as np
from scipy.sparse import save_npz
from sparse_cartesian_world import SiteRows,invariant_tensor_loads
from coupled_physical_world import CoupledPhysicalWorld
from canonical_joint_normal import K,B,moment,material,report
from canonical_geometry_rays import GeometryConstraints
from return_jets import PeriodAreaReturn,invariants,variation
from scaled_waves import physical_weights,unit_hodge
from spatial_target import SpatialTarget


SHAPE=(7,9)


def geometry_and_return(out,world,ts,z,check,work,hgrid):
    blocks=[];Gs=[];links=[];ends=[];report_rows=[]
    for it,t in enumerate(ts):
        prefix=out/f'sparse-actual-phase-{it:02d}'
        W=world.jets(t,work);op=PeriodAreaReturn(W,np.zeros_like(W),B,1.,(67,73))
        control=SiteRows(work,W,SHAPE,op,B,1.)
        val,o=invariants(W,(67,73));jac=control.sum_rows(invariant_tensor_loads(o))
        identity=float(np.max(abs(jac[:,-3:]-np.eye(3))))
        probe=np.cos(np.arange(jac.shape[1])*.21+.11);probe/=np.linalg.norm(probe)
        invariant_error=float(np.max(abs(jac@probe-variation(o,control.eval_coeff(probe),(67,73)))))
        if identity>1e-6 or invariant_error>2e-8:raise ArithmeticError(('three true sparse invariant rows',identity,invariant_error))
        wgeo=world.jets(t,check);gop=GeometryConstraints(wgeo,world.cap/10,world.cap if it==0 else None,115)
        sc=SiteRows(check,wgeo,SHAPE,op,B,1.)
        chk=sc.check(gop);gmat=sc.geometry(gop)
        save_npz(str(prefix)+'-focal-chord-diameter.npz',gmat)
        nfar=len(gop.diameter)
        # Keeping the full nonlinear jets below will allow new Rayleigh
        # directions on this space-time table without reevaluating the surface.
        q,J=world.model.chart(t,z);Y=world.jets(t,q);mop=SiteRows(q,Y,SHAPE,op,B,1.)
        T=J.swapaxes(1,2)@Y[:,1:3];G=T@T.swapaxes(1,2)
        limits=[gop.max_curvature,gop.full_sampled_chord_upper,max(gop.diameter,default=0.)]
        np.savez_compressed(str(prefix)+'-metric-frame-and-global-multipliers.npz',q=q,J=J,Y=Y,
                            affine=mop.affine,eq=jac,geometry=gop.values,diameter_rows=nfar)
        Gs.append(G);blocks.append(val)
        row=dict(time=float(t),measurements=len(gop.values),geometry=limits,sparse_derivative=chk,
                 invariant_derivative=invariant_error,invariant_multiplier_identity=identity,nonzeros=int(gmat.nnz),
                 minimum_period_response=op.smin)
        if it==0 or it+1==len(ts):
            w=world.jets(t,hgrid);_,o=invariants(w,(77,89));hm=moment(o)
            hop=SiteRows(hgrid,w,SHAPE,op,B,1.);jh=np.empty((len(K),3*hop.n+3),complex)
            for k in range(len(K)):
                load=[]
                for component in (1.,1j):
                    weight=np.zeros(len(K),complex);weight[k]=component
                    S=physical_weights(o,K,weight);F=np.zeros((len(hgrid),6,3))
                    F[:,1:3]=(2*S@o.T).reshape(-1,2,3);load.append(F)
                d=hop.sum_rows(np.asarray(load));jh[k]=d[0]+1j*d[1]
            v=hop.eval_coeff(probe);h=3e-6
            hsign=[moment(invariants(w+b*h*v,(77,89))[1]) for b in (-1,1)]
            werr=float(np.max(abs(jh@probe-(hsign[1]-hsign[0])/(2*h))))
            if werr>8e-7:raise ArithmeticError(('sparse full endpoint physical harmonic derivative',werr))
            marks,cj=world.model.chart(t,world.model.registered);ym=world.jets(t,marks)
            ms=SiteRows(marks,ym,SHAPE,op,B,1.);sel=np.arange(len(marks))
            pos=[]
            for d in range(3):
                ww=np.zeros((len(marks),6,3));ww[:,0,d]=1;pos.append(ms.rows(sel,ww).toarray())
            ends.append((hm,unit_hodge(o.H),jh,ym[:,0],np.stack(pos,axis=1)))
            row['complex_endpoint_FD']=werr
        report_rows.append(row)
        print('new sparse Cartesian physical station, full six-jet contacts and period blocks',row,flush=True)
    report(out,'all-sparse-local-world-derivative-checks-on-the-corrected-torus.json',report_rows)
    M,HM,JH,marks,dm=zip(*ends)
    np.savez_compressed(out/'two-actual-sparse-cartesian-endpoint-character-and-mark-rows.npz',moment=M,H=HM,
                        derivative=JH,marks=marks,mark_jacobian=dm,k=K)
    return np.array(Gs),np.array(blocks),report_rows


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    world=CoupledPhysicalWorld(p,'verified_endpoint_compensation')
    corrected=np.load(p/'actual-whole-compact-endpoint-corrected-torus-samples.npz')
    times=corrected['time'];g=corrected['geometry'];worst=times[np.argmax(g[:,:2],axis=0)]
    ts=np.unique(np.r_[np.linspace(0,1,15),worst])
    z=np.vstack([world.model.sites,material((31,37),.279)])
    check=np.vstack([material((75,87),.353),material((31,37),.751)])
    work=material((67,73),0.);hgrid=material((77,89),0.)
    G,values,report_rows=geometry_and_return(out,world,ts,z,check,work,hgrid)
    observed=np.arange(len(z))%3!=2
    smooth=SpatialTarget(z[observed],G[:,observed],shape=(13,15))
    fit=smooth.fit();fit['all_real_material_and_time']=smooth.evaluate(z,G)
    # Each real control matrix is inspected as an exact dyadic rational.
    report(out,'single-positive-comparison-metric-before-local-physical-torus-steps.json',fit)
    np.savez_compressed(out/'complete-sparse-cartesian-torus-stations-and-shared-positive-tensor.npz',
                        times=ts,sites=z,geometry_sites=check,shape=SHAPE,cap=world.cap,gram=G,
                        invariants=values,target=smooth.C,frame=smooth.frame_controls,target_shape=smooth.shape)
    print('sparse full Cartesian actual torus and one true positive spatial comparison tensor',
          len(ts),int(np.prod(SHAPE)*3*len(ts)),fit['all_real_material_and_time'],
          max(v['sparse_derivative'] for v in report_rows),flush=True)


if __name__=='__main__':main()
