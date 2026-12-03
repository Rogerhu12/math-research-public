"""Test two fixed phase-enrichment charts against prescribed geometric fields across the material half-turn."""
from copy import copy
import tempfile
from pathlib import Path
import numpy as np

from contact_F15_append_direct_midphases_4f20805d import physical_delta
from contact_F15_30deg_fine_4f20805d import raw


class TiledGeometry:
    """Bound memory used by direct geometric evaluations without changing any material coordinates."""
    def __init__(self,source):
        self.source=source;self.height=source.height

    def jets(self,chart,q,u,**kwargs):
        q=np.asarray(q);u=np.asarray(u)
        answer=np.empty((6,len(q),len(u),3))
        for i in range(0,len(q),2):
            for j in range(0,len(u),64):
                answer[:,i:i+2,j:j+64]=self.source.jets(chart,q[i:i+2],u[j:j+64],**kwargs)
        return answer


def shared_shell(old):
    """Native material grids and immutable old columns can be shared while an independent shell appends modes."""
    fine=copy(old)
    fine.basis=copy(old.basis);fine.basis.extra=list(old.basis.extra)
    fine.s=copy(old.s);fine.s.basis=fine.basis
    fine.enrichment=list(old.enrichment);fine.enrichment_coeff=dict(old.enrichment_coeff)
    fine._reference=None
    return fine


def fixed_angle_samples(old,fine,geom,cache,progress):
    from q151_ritz import L,R
    from q151_geometry import INNER
    g=fine.grid
    angles=np.arange(0.,180.,2.5)
    counts=[len(old.basis.extra),len(fine.basis.extra)]
    if counts!=[15,27] or fine.size!=old.size+12:
        raise ValueError('Expected one fixed original F15 chart with twelve appended material directions')
    # Store only signed-source fields per temporary tile; each BLAS design holds <= 2 rings x 32 angles.
    gram=np.zeros((27,27));rhs=np.zeros((27,len(angles)));reference=np.zeros(len(angles))
    jobs=[]
    for chart,pick in [('shoulder',g.dq<0),('cap',g.dq>=0)]:
        for side in (1,-1):
            indices=np.flatnonzero(pick&(g.side==side))
            for first in range(0,len(indices),2):
                for j in range(0,len(g.u),32):jobs.append((chart,side,indices[first:first+2],slice(j,j+32)))
    def design(r,sl):
        wt=np.sqrt(fine.weights[r,sl]/fine.area)[None,:,:,None]
        mat=np.stack([(col[:,r,sl]*wt).ravel() for col in fine.basis.extra])
        return wt,mat
    def direct(chart,q,u,side):
        natural=np.asarray(geom.jets(chart,q,u,side=side,alpha=0.,markers=False))*fine.scale*150/geom.height
        return np.column_stack([physical_delta(fine,geom,chart,q,u,side,angle,natural).ravel() for angle in angles])
    with tempfile.TemporaryDirectory(prefix='common-material-phases-',dir=cache) as tmp:
        root=Path(tmp)
        for i,(chart,side,r,sl) in enumerate(jobs):
            wt,mat=design(r,sl)
            source=direct(chart,g.q[r],g.u[sl],side)
            full_weight=np.broadcast_to(wt,(6,len(r),len(g.u[sl]),3)).ravel()
            source*=full_weight[:,None]
            np.save(root/(str(i)+'.npy'),source,allow_pickle=False)
            gram+=mat@mat.T;rhs+=mat@source;reference+=np.sum(source**2,axis=0)
            if (i+1)%32==0:progress(dict(native_fit_tiles=[i+1,len(jobs)]))
        co=[np.linalg.solve(gram[:n,:n],rhs[:n]) for n in counts]
        err=np.zeros((2,len(angles)))
        for i,(_,_,r,sl) in enumerate(jobs):
            _,mat=design(r,sl)
            source=np.load(root/(str(i)+'.npy'),allow_pickle=False)
            for k,n in enumerate(counts):
                residual=source-mat[:n].T@co[k]
                err[k]+=np.sum(residual**2,axis=0)
    osq=np.zeros(len(angles));off=np.zeros_like(err);largest=np.zeros_like(err)
    probes=[('shoulder',L*np.array([.017,.221,.411,.593,.819,.971])),
            ('cap',np.unique(np.r_[R*np.array([1.e-6,.013,.203,.417,.643,.909,.999]),INNER*np.array([.131,1/3,.73,1.])]))]
    u=2*np.pi*(np.arange(32)+.371)/32
    for chart,rows in probes:
        for side in (1,-1):
            for i in range(0,len(rows),2):
                q=rows[i:i+2];view=fine.sample(chart,q,u,side)
                mat=np.stack([c.ravel() for c in view.basis.extra]);src=direct(chart,q,u,side)
                osq+=np.sum(src**2,axis=0)
                for k,n in enumerate(counts):
                    residual=src-mat[:n].T@co[k]
                    off[k]+=np.sum(residual**2,axis=0)
                    largest[k]=np.maximum(largest[k],np.max(abs(residual),axis=0))
        progress(dict(independent_chart_completed=chart))
    records=[]
    for i,angle in enumerate(angles):
        row={'degrees':float(angle),'native_source_sixjet_norm':float(np.sqrt(reference[i])),
             'independent_source_sixjet_norm':float(np.sqrt(osq[i]))}
        for k,tag in enumerate(('F15','F7p5')):
            row[tag]=dict(native_coefficient_sha256=raw(co[k][:,i]),
               native_sixjet_error=float(np.sqrt(err[k,i])),
               native_relative=float(np.sqrt(err[k,i]/reference[i])) if reference[i] else None,
               independent_sixjet_error=float(np.sqrt(off[k,i])),
               independent_relative=float(np.sqrt(off[k,i]/osq[i])) if osq[i] else None,
               independent_max_abs_jet_error=float(largest[k,i]))
        records.append(row)
    action=fine.hessian_action(np.zeros(fine.size))
    energy=[]
    for angle in np.arange(7.5,180.,15.):
        name=f'phase_{angle:g}';a=fine.enrichment_coeff[name]
        v=np.zeros(fine.size);v[fine.basis.size:fine.basis.size+len(a)]=a
        w=np.zeros_like(v);w[fine.basis.size+len(a)-1]=a[-1]
        e=float(v@action(v));dw=float(w@action(w))
        energy.append(dict(degrees=float(angle),original_source_natural_Koiter_quadratic=e,
             independent_part_natural_Koiter_quadratic=dw,ratio=dw/e if e>0 else None))
    return dict(nonzero_physical_phase_candidates=71,native_material_tiles=len(jobs),actual_target_angles_degrees=angles.tolist(),
          gram_condition={tag:float(np.linalg.cond(gram[:n,:n])) for tag,n in zip(('F15','F7p5'),counts)},
          independent_q={key:q.tolist() for key,q in probes},independent_u=u.tolist(),source_field_samples=records,
          natural_Koiter_quadratic_Nmm=energy,trial_spaces=dict(F15=15,F7p5=27),
          scope='One fixed basis per phase spacing, all 72 material angles. Each prescribed source is projected using the native weighted six-jet norm on only the enrichment columns. The same coefficients are applied at independent points. These are finite source-field and natural-stiffness checks, with zero equilibrium solves.')
