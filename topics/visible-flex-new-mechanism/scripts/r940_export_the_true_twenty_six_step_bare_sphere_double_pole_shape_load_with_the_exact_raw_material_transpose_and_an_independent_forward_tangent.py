"""Import the genuine 26-step carrier, price both global polar registrations and export exact sparse world-load transposes."""
import copy
import gc
import json
import sys
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from moving_whole_parent import geometry,faces_check,unit
from refined_whole_parent import Fine,bad_world,deformation
from static_two_poles import symmetric_columns
from composed_static import ComposedStatic,restore_regular_part
from orbit_budget import build_groups

def log(k,d):
    print(k,json.dumps(d),flush=True)

def independent_stiffness_tangent(S,v):
    dK=np.zeros((len(v),2));dA=np.empty(len(S.f));reg=np.stack([S.reg.real,S.reg.imag],axis=1)
    for st in range(0,len(S.f),14500):
        sl=slice(st,st+14500);f=S.f[sl];p=S.v[f];A=S.area[sl]
        norm=unit(np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]))
        D=np.cross(norm[:,None,:],np.roll(p,-2,axis=1)-np.roll(p,-1,axis=1))/(2*A[:,None,None])
        # P_ij = d V_i / d x_j on the tangent plane. Constants cancel identically in each face.
        dv=v[f]-v[f[:,:1]]
        P=np.einsum('fki,fkj->fij',dv,D)
        div=np.einsum('fii->f',P);dA[sl]=A*div
        B=np.einsum('fki,fka->fia',D,reg[f]-reg[f[:,:1]])
        t=div[:,None,None]*B-np.einsum('fij,fja->fia',P+P.transpose(0,2,1),B)
        e=A[:,None,None]*np.einsum('fki,fia->fka',D,t)
        for j in range(3):np.add.at(dK,f[:,j],e[:,j])
    c=S.lu.solve(-dK[:-1])
    return np.r_[c[:,0]+1j*c[:,1],0j],dA

def repriced(S,dw,dA,h,L):
    R=copy.copy(S);R.area=S.area+h*dA
    restore_regular_part(R,S.reg+h*dw,False)
    return ComposedStatic(R,L).value

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    parent=next(root.rglob(cfg['parent_member']))
    with np.load(parent) as z:
        w=z['world_six_global_rows'];pole=z['pole_six'];normal=z['world_normal'];s=z['material_s'].ravel();P=float(z['period']);F=z['F']
    nr,na=w.shape[:2];V=np.concatenate([w.reshape(-1,6,3),pole]);r=.1*cfg['diameter']+.001;d=cfg['diameter']
    pn=unit(np.cross(pole[:,1],pole[:,2]));pn*=np.where(pn[:,1]*pole[:,0,1]>0,1.,-1.)[:,None]
    exact_normal=np.vstack([normal.reshape(-1,3),pn]);bad=bad_world(w,pole,normal,d,r)
    g0=geometry(w,pole,normal,d,r);fc=faces_check(w,pole,normal,F)
    log('FRESH_TRUE_26PHYSICAL_PARENT',dict(shape=list(w.shape),original_geometry=g0,physical_faces=fc,diameter=d,r=r,source_time=2,
        curvature_difference=abs(g0['max_abs_curvature']-cfg['expected_curvature'])))
    if abs(g0['max_abs_curvature']-cfg['expected_curvature'])>5e-8 or fc['nonpositive']!=0:raise ValueError('genuine 26-step physical parent mismatch')
    reports=[];L=cfg['order'];ds=None;group_meta=[]
    for lev,stride in enumerate(cfg['strides']):
        rr=np.unique(np.r_[np.arange(0,nr,stride),nr-1,nr//2,np.argmin(abs(w[:,0,0,1]-1.08))]);aa=np.arange(na)
        S=Fine(w,pole,s,P,2,rr,aa);S.solve();m=ComposedStatic(S,L)
        first=int(np.argmin(np.linalg.norm(pole[:,0]-w[rr[0],:,0].mean(axis=0),axis=1)))
        target_indices=np.r_[(rr[:,None]*na+aa[None,:]).ravel(),[nr*na+first,nr*na+1-first]]
        if not np.array_equal(V[target_indices,0],S.v):raise RuntimeError('material parent indexing')
        G=m.physical_gradient()
        if lev==0:
            blocks,_=symmetric_columns(S.v,G,bad,cfg['radii'])
            ds,group_meta=build_groups(V,exact_normal,blocks,r,d,cfg['maximum_orbit_step'])
            ids=np.flatnonzero(np.any(ds!=0,axis=(1,2)))
            np.savez_compressed(out/'actual-26-coarse-test-direction-and-world-orbits.npz',ids=ids,full_direction=ds[ids],
                world_centers=np.stack([a for a,b,c,d in blocks]),radii=np.asarray([b for a,b,c,d in blocks]),
                vectors=np.stack([c for a,b,c,d in blocks]),group_amplitude=[x['amplitude'] for x in group_meta])
        work=float(np.einsum('ij,ij->',G,ds[target_indices,0]));scale=np.array([max(np.linalg.norm(G,axis=1)),np.linalg.norm(G)])
        np.savez_compressed(out/f'full-26-polar-world-load-and-exact-material-scatter-{lev}.npz',parent_flat_ids=target_indices,
            parent_grid_shape=[nr,na],world_gradient=G,regular_complex_part=S.reg,raw_unit_sphere=S.qraw,physical_vertices=S.v,faces=S.f,
            physical_face_area=S.area,signed_face_pressure=m.pressure,registered_sphere_moments=m.moments,nonaxis_weights=m.weight,
            material_rows=rr,material_angle_ids=aa,two_axis_and_opposite_ids=[m.n,m.s,m.o],whole_degree6_score=m.value,
            gauge_numeric=np.array([m.k,S.vp,S.vt,m.wn,m.ws,m.wo]),full_parent_motion_work=work,parent_d=r*0+d,parent_r=r,
            lower_upper_Mobius_round_scale=[m.minimum_scale,m.maximum_scale])
        rec=dict(grid=lev,real_vertices=len(S.v),real_faces=len(S.f),J=m.value,base_reversed_faces=m.base_flips,
            minimum_base_oriented_determinant=m.base_min,scale_range=[m.minimum_scale,m.maximum_scale],predicted_test_work=work,
            max_nodal_and_all_load_norm=scale.tolist(),scattered_position_only=True)
        dw,da=independent_stiffness_tangent(S,ds[target_indices,0])
        fd=[]
        for h in (.02,.01):
            fm=repriced(S,dw,da,-h,L);fp=repriced(S,dw,da,h,L);fd.append((fp-fm)/(2*h))
        rich=(4*fd[1]-fd[0])/3;rec.update(independent_tangent_central=fd,independent_richardson_work=rich,
                  tangent_relative=abs(rich-work)/max(abs(work),1e-12),tangent_absolute=abs(rich-work))
        if rec['tangent_relative']>2e-5:raise ArithmeticError(('independent F->K and Q derivative mismatch',rec))
        log('REAL_26_GLOBAL_SPHERE_OBJECTIVE_AND_SCATTERED_JVP',rec)
        reports.append(rec);del m,S,dw,da;gc.collect()
        # Real physical trial uses a new complete front map, plus new 540930 station and face measurements.
        trial=V+cfg['trial']*ds
        SS=Fine(trial[:-2].reshape(w.shape),trial[-2:],s,P,2,rr,aa);SS.solve();mm=ComposedStatic(SS,L)
        row=dict(actual_step=cfg['trial'],new_J=mm.value,change=mm.value-rec['J'],new_base_flips=mm.base_flips,
            new_world_geom=geometry(trial[:-2].reshape(w.shape),trial[-2:],normal,d,r),new_all_faces=faces_check(trial[:-2].reshape(w.shape),trial[-2:],normal,F))
        rec.update(row)
        log('REPRICED_TRUE_26_PHYSICAL_TEST',dict(grid=lev,**row))
        (out/'true-26-composed-polar-pressure-and-material-transpose.json').write_text(json.dumps(reports,indent=2)+'\n')
        del trial,SS,mm;gc.collect()
    (out/'sparse-material-chain-description.txt').write_text('For each independent grid j, rows 0..2112 are flattened by row*256+angle. Last two canonical parent IDs are the original two pole_six entries, in their original order. For any full raw world jet direction dW assign load only to jet 0: dJ=sum(world_gradient[a]*dW[parent_flat_ids[a],0]) over all vertices and world components. All five non-position jet slots have zero direct load. A material or symmetry reduced basis must apply its own exact transpose to this full scatter. The same material rows are used for the canonical axis poles, hard gauge trace and the physical Poisson stiffness. Results refer to the explicitly supplied 26-step bare parent only.\\n')
if __name__=='__main__':main()
