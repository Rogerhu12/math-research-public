"""Move both cap placements, recover the entire previous state, and measure one genuine common material metric."""
import json
import sys
from pathlib import Path

import numpy as np

import r939_restore_all_four_physical_tangent_layers_and_bound_the_rigid_registration_of_their_actual_endpoint_marks as saved
import r939_solve_one_global_integrable_height_while_moving_both_real_poles_and_preserving_their_exact_spherical_disks as solver
import r939_certify_the_two_orthogonal_marked_endpoint_fits_on_the_archived_spindle_sphere_vertex_clouds as mark

mod=saved.mod


def landmarks(j,poles):
    X=np.vstack([j[0,0],poles[0][0]]);Y=np.vstack([j[-1,0],poles[-1][0]])
    finite=saved.registration(X,Y)
    return dict(finite=finite,rational=mark.certify(X,Y,finite))


def take_axes(model,s,u):
    return model.material(s,u)


def json_default(x):
    if isinstance(x,np.generic):return x.item()
    raise TypeError(type(x).__name__)


def final_read(j,g,s,u,times,poles,model,coeff,shift):
    hB=take_axes(model,s,u)
    J,pp=solver.displaced(j,hB,times,poles,coeff,shift)
    val=mod.read(J,g)[0]
    # At an independently chosen time layout the fixed target is still evaluated on the ORIGINAL nine worlds.
    geom=mod.geometry(J,pp)
    anchor=saved.anchor_diameter(J[0,0],s,u,pp[0][0])
    marks=landmarks(J,pp)
    whole=None if not anchor['conditional'] else (geom['diameters'][1]-.002-anchor['upper'])/2
    return J,pp,dict(g=val,geometry=geom,diameter_anchor=anchor,conditional_Hausdorff=whole,markers=marks)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    family=saved.family();model=solver.Height(family.movie.S,cfg['radial_pieces'],cfg['angular_degree'])
    result=dict(recovery=[],initial=[],strengths=[],held=[],scope='continuous formulas, numerical world jets, exact binary64 mark witnesses')
    coeff=np.zeros((3,model.n));shift=np.array(cfg['cap_shifts'])
    def save():
        (out/'summary.json').write_text(json.dumps(result,indent=2,default=json_default)+'\n')
        np.savez_compressed(out/'recover.npz',new_height_coefficients=coeff,cap_shifts=shift,
                            nrad=cfg['radial_pieces'],harmonics=cfg['angular_degree'])
    save();blocks=[];sheets=[]
    for iz in (0,1):
        j,g,s,u,ts,poles,err=saved.recovered(family,iz,out,columns=(iz==1))
        blocks.append((j,g,s,u,ts,poles))
        result['recovery'].append(dict(layout=iz,world_and_metric_max_errors=err,sites=len(s),
                              stored_all_six=True,sparse_three_response_columns=bool(iz==1)))
        anchors=saved.anchor_diameter(j[0,0],s,u,poles[0][0]);mr=landmarks(j,poles)
        p0=poles[0][0];p1=poles[-1][0]
        result['initial'].append(dict(original=mod.read(j,g)[0],anchor=anchors,markers=mr,
                                      poles=[p0.tolist(),p1.tolist()]))
        save()
        print('AXIAL_RESTORED',iz,json.dumps([err,anchors,mr['rational']['lower'],mr['finite']['upper']]),flush=True)
        select=np.arange(0,len(ts),2)
        sheets.append(solver.Sheet(j[select],g,take_axes(model,s,u),ts[select],[poles[i] for i in select],shift))
    solution,trace=solver.solve(sheets,model.n,cfg['coefficient_box'],cfg['pair_band_levels'])
    result['convex_steps']=trace;save()
    print('AXIAL_SHEETS',json.dumps(trace),flush=True)
    best=float('inf');chosen=None
    for strength in [0.,.25,.55,1.]:
        row=[];score=0.
        for j,g,s,u,ts,poles in blocks:
            J,pp=solver.displaced(j,take_axes(model,s,u),ts,poles,strength*solution,shift)
            geom=mod.geometry(J[::2],pp[::2]);v=mod.read(J,g)[0]
            row.append(dict(g=v,k=geom['k'],balls=geom['ball'],D=geom['diameters'],pole=geom['pole_chord']))
            score=max(score,v['max']+1.5*max(0.,geom['k']-1.38)+10*max(0.,max(geom['ball'])))
        result['strengths'].append(dict(strength=strength,score=score,rows=row))
        if score<best:best=score;chosen=strength
    coeff=chosen*solution;result['chosen']=chosen;save()
    print('AXIAL_TRUE_TRIALS',json.dumps(result['strengths']),flush=True)
    for iz,block in enumerate(blocks):
        J,pp,row=final_read(*block,model,coeff,shift)
        result['held'].append(row)
        s,u,ts=block[2:5]
        np.savez_compressed(out/f'final-six-{iz}.npz',world=J,one_reference=block[1],s=s,u=u,times=ts,
                            poles=[p[0] for p in pp])
        save();print('AXIAL_COMPLETE',iz,json.dumps([row['g'],row['geometry'],row['diameter_anchor'],
                      row['conditional_Hausdorff'],row['markers']['rational']['lower'],row['markers']['finite']['upper']]),flush=True)
    s,u=family.movie.grid(cfg['independent_grid'])
    ss,aa=np.broadcast_arrays(s[:,None],u);ss=ss.ravel();aa=aa.ravel()
    ts=np.linspace(0.,1.,25);j=[];target=[];poles=[]
    for i,t in enumerate(ts):
        state=family.movie.jets(t,s,u).reshape(6,-1,3)
        if i%3==0:target.append(state.copy()) # the original 474825 worlds define the already frozen target
        for L in family.layers:state=family.apply(L,t,state)
        j.append(state);poles.append(family.movie.poles(t))
    g=mod.reference(np.stack(target))
    J,pp,row=final_read(np.stack(j),g,ss,aa,ts,poles,model,coeff,shift)
    result['held'].append(row)
    np.savez_compressed(out/'independent-final-six.npz',world=J,one_reference=g,s=ss,u=aa,times=ts,poles=[p[0] for p in pp])
    save();print('AXIAL_INDEPENDENT',json.dumps([row['g'],row['geometry'],row['diameter_anchor'],
                 row['conditional_Hausdorff'],row['markers']['rational']['lower'],row['markers']['finite']['upper']]),flush=True)


if __name__=='__main__':main()
