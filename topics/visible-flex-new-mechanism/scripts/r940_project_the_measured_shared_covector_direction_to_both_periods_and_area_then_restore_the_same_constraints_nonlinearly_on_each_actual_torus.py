"""Return both marked periods and log area after the physical whole-surface direction and check on a separate grid."""
from pathlib import Path
import json
import numpy as np
from class_reserve import interp
from density_mob import Family
from covector_world import World,Series,array,vector_jet,material
from shared_covector import pack,prices,signed
from return_jets import Retract,PeriodAreaReturn,invariants,variation

def main():
    prev=Path('previous');out=Path('world');out.mkdir(exist_ok=True);fam=Family(prev)
    control=np.load(prev/'one-common-covector-and-independent-time-normal-physical-controls.npz')
    T,alpha,normal=control['node_times'],control['alpha'],control['normals']
    modes=Series(5);assert np.array_equal(control['modes'],modes.wave)
    base=np.load(prev/'geometry-reserved-canonical-conformal-controls.npz')
    ct,cc,cap=base['times'],base['coeff'],float(base['diameter_cap'])
    labs=np.load(prev/'retained-canonical-witness-labels.npz')['labels']
    rec=json.loads((prev/'independent-canonical-reserve-tube-and-physical-marks.json').read_text())[-1]
    ht=np.unique(np.r_[T,(np.arange(35)+.331)/35]);sh=(65,73);hi=(85,97);sg=(121,127)
    z=material(sh,.215);zh=material(hi,.391);zg=material(sg,.438)
    steps=np.array([0.,.001,.0025,.0045,.007,.014]);ref=None;area=None
    G=[[] for _ in steps];geo=[[] for _ in steps];marks=[[] for _ in steps];shapes=[];return_rows=[]
    grad0=[];grad1=[];summary=[];cdirs=[]
    for t in ht:
        pa=interp(t,ct,cc);w=World(fam,t,pa,ref,area);ref=w.ref_H;area=w.ref_area
        i=np.clip(np.searchsorted(T,t,side='right')-1,0,len(T)-2);u=(t-T[i])/(T[i+1]-T[i]);f=(1-u)*normal[i]+u*normal[i+1]
        def field(zz):
            raw=w.jets(zz);V=vector_jet(raw,modes.evaluate(alpha,zz),modes.evaluate(f,zz))
            return array(raw),array(V)
        Y,V=field(z);proj=PeriodAreaReturn(Y,V,w.form.b,w.scale,sh);cdirs.append(proj.cdir)
        def first(zz):
            Y,V=field(zz);op=Retract(Y,w.form.b,w.scale);_,U=op.apply(np.zeros(6),proj.cdir[:,None]);return Y,V,V+U[0]
        Yh,Vh,Ph=first(zh);Yg,_,Pg=first(zg)
        if t in (0.,1.):Ym,_,Pm=first(labs)
        hb,oh=invariants(Yh,hi)
        g0=Yh[:,1:3];vu=Vh[:,1:3];vc=Ph[:,1:3]
        grad0.append(g0@vu.swapaxes(1,2)+vu@g0.swapaxes(1,2));grad1.append(g0@vc.swapaxes(1,2)+vc@g0.swapaxes(1,2))
        shapes.append([t,proj.smin,float(abs(proj.d0).max()),float(abs(proj.dcorrect).max()),
                       float(abs(variation(oh,Ph,hi)).max()),float(np.linalg.norm(proj.cdir))])
        print('transformed actual three-constraint tangent',shapes[-1],flush=True) if t in (0.,1.) else None
        trows=[]
        for j,s in enumerate(steps):
            c,res,nit=proj.return_to_target(Y+s*proj.V,w.form.b,w.scale)
            W=Retract(Yh+s*Ph,w.form.b,w.scale).apply(c)
            Wg=Retract(Yg+s*Pg,w.form.b,w.scale).apply(c)
            hv,_=invariants(W,hi);Tg=W[:,1:3];G[j].append(Tg@Tg.swapaxes(1,2));geo[j].append(prices(Wg,cap/10,t in (0.,1.)))
            if t in (0.,1.):
                marks[j].append(Retract(Ym+s*Pm,w.form.b,w.scale).apply(c)[:,0])
            trows.append([float(t),float(s),float(abs(res).max()),float(abs(hv-hb).max()),float(np.linalg.norm(c)),float(nit),*c])
        return_rows.append(trows)
    raw=np.array(G[0]);Q=np.linalg.inv(np.linalg.cholesky(raw.mean(0)));E=pack(raw-raw.mean(0),Q)
    derivatives=[]
    for ds in (grad0,grad1):
        ds=np.array(ds);derivatives.append(float(2*np.mean((E*pack(ds-ds.mean(0),Q)).sum(-1))))
    R=np.array(return_rows);geom=np.array(geo);end=np.flatnonzero((ht==0)|(ht==1))
    for i,step in enumerate(steps):
        tab=np.array(G[i]);e=pack(tab-tab.mean(0),Q)
        Qg=np.linalg.inv(np.linalg.cholesky(tab.mean(0)));ev=np.linalg.eigvalsh(Qg@tab@Qg.swapaxes(-1,-2))
        row=dict(step=float(step),variance=float((e*e).sum(-1).mean()),relative_spectrum=[float(ev.min()),float(ev.max())],
            nonlinear_return=float(R[:,i,2].max()),independent_return=float(R[:,i,3].max()),max_nonlinear_parameter=float(R[:,i,4].max()),
            iterations=int(R[:,i,5].max()),focal=float(geom[i,:,0].max()),ball=float(geom[i,:,1].max()),
            diameters=geom[i,end,2].tolist(),motion=(np.array(signed(*marks[i],rec))/cap).tolist())
        summary.append(row);print('simultaneous covector density and nonlinear marked period-area return',row,flush=True)
    report=dict(times=len(ht),minimum_three_row_singular=float(np.min(np.array(shapes)[:,1])),independent_raw_and_projected_variance_slopes=derivatives,
                independent_first_order_constraint=float(np.max(np.array(shapes)[:,4])),rows=summary)
    print('independent complete phase-constrained differential',report['minimum_three_row_singular'],derivatives,report['independent_first_order_constraint'],flush=True)
    (out/'projected-covector-nonlinear-conformal-and-area-results.json').write_text(json.dumps(report))
    np.savez_compressed(out/'actual-all-phase-projected-world-controls-and-nonlinear-root-parameters.npz',times=ht,steps=steps,
        first_order_conjugate_generators=cdirs,nonlinear_returns=R,physical_geometry=geom)
if __name__=='__main__':main()
