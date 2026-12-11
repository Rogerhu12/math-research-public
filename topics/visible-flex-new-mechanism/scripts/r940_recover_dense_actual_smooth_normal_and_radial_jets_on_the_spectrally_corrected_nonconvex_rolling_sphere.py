"""Recover fresh smooth normal and radial jets on a complete nonconvex rolling shell."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull
from r940_move_the_complete_opened_rolling_sphere_using_its_closed_laplace_spectrum_and_two_physical_moments import (sphere,unit,raw_hull,radial,near,finite,Price,normal_bank,Boundary,ClosedCarrier,bank_material,load_single)
from r940_carry_the_full_rolling_material_two_frame_and_invert_resistant_rays_by_a_convex_kernel_and_ball_program import ActualSurface,physical_ray,convex_ray
from r940_put_one_finite_common_negative_curvature_site_and_genuine_radial_physical_steps_in_the_opened_sphere import tensors,tangent,quadratic
from r940_adjust_an_entire_nonconvex_rolling_sphere_using_six_spectral_rows_two_moments_and_a_protected_axial_width import eval_caps,applied


def true_jets(surface,x,n):
    center=surface.s*surface.C;v=x-center;r=np.linalg.norm(v);u=v/r
    y=(x-surface.R*n)/surface.s;f,gv,H=surface.level(y);proj=np.eye(3)-np.outer(n,n)
    ev,V=np.linalg.eigh(proj@H@proj/np.linalg.norm(gv));S=(V*(ev/(surface.s+surface.R*ev)))@V.T
    E=tangent(u);co=u@n;grad=-r*(n@E)/co;D=r*(np.eye(3)-np.outer(u,n)/co)@E
    h=(r*r*np.eye(2)+2*np.outer(grad,grad)-r/co*(D.T@S@D))/r
    return u,r,grad,h


def use(z,uv,E,p0,p1,p2):
    z=tuple(x+y for x,y in zip(z,quadratic(uv,E,p0['center'],float(p0['rad']),p0['quadratic'])))
    for part,frac,key0,key1 in [(p0,1.,'other_centers','other_radii'),(p1,float(p2['former_fraction']) if p2 is not None else 0.,'centers','radii'),(p2,1.,'centers','radii')]:
        if part is None:continue
        good=abs(part['coeff'])>0
        if np.any(good):z=applied(z,eval_caps(uv,E,part[key0][good],part[key1][good]),part['coeff'][good]*frac)
    return z


def main():
    q=json.loads(Path(sys.argv[1]).read_text());geo=json.loads(Path(sys.argv[2]).read_text());ws=json.loads(Path(sys.argv[3]).read_text())['waists'];pg=load_single(sys.argv[4]);out=Path(sys.argv[5]);out.mkdir(exist_ok=True,parents=True)
    hist,sp,prev=map(Path,sys.argv[6:9]);raws=sorted(hist.rglob('phase-*-complete-material-rays.npz'));pa=sorted(hist.rglob('physical-nonconvex-*.npz'));sc=sorted(sp.rglob('physical-spectral-step-*.npz'));prev=sorted(prev.rglob('new-spatial-spectrum-and-curvature-phase-*.npz'))
    assert len(raws)==len(pa)==3 and len(sc)==len(prev)==2
    curve=q['curve'];orig=np.array(Boundary(ws[pg['waist']],pg).waist['k']);pg['zero_based_curvature_changes']={str(i):float(v*curve[0]) for i,v in enumerate(orig)}
    pg.update(r=.955,rolling_background=dict(left=[curve[1]]*2,right=[curve[2]]*2,corner=[.00008,.00008]))
    B=ClosedCarrier(ws[pg['waist']],pg,0.);cloud=bank_material(geo)[0];ns=unit(normal_bank(1900).astype(float))
    grid=sphere(q['seed_level'])[0];rawdirections=unit(normal_bank(q['raw_count']).astype(float))
    for j in range(3):
        base=np.load(raws[j]);p0=np.load(pa[j]);p1=np.load(sc[j-1]) if j else None;p2=np.load(prev[j-1]) if j else None
        s=float(base['scale']);R=float(base['parallel']);h,y=q['axes'][j];P=Price(B,cloud,ns,.86*(1-j/2),3.77);sites=np.column_stack((P.xz[:,0],P.pr[:,1],P.xz[:,1]))
        surf=ActualSurface(B,sites,[h,y,h],P.S,s,R)
        poly=raw_hull(B,P,h,y);rr,_=radial(grid,B.C3,s,R,*poly);seeds=[]
        for v,w in zip(grid,rr):
            x=B.C3+v*w/s;dv=near(x,*poly[2:]);seeds.append(unit((x-B.C3-dv)[None,:])[0])
        vraw=np.vstack((rawdirections,np.asarray(seeds)));output=[]
        for v in vraw:
            x,n,_,_=surf.one(v);output.append(true_jets(surf,x,n))
        def evaluate(record):
            coords=np.array([w[0] for w in record]);E=np.stack([tangent(u) for u in coords]);z=tuple(np.asarray([w[k] for w in record]) for k in [1,2,3]);changed=use(z,coords,E,p0,p1,p2)
            G,II,k,sup=tensors(*changed)
            return coords,E,z,changed,k,sup
        coords,E,z,changed,k,sup=evaluate(output);gap=np.linalg.norm(coords[len(rawdirections):]-grid,axis=1)
        # At the largest raw-to-target direction deviations and focal peaks, solve
        # for the requested physical ray itself, then retain that physical address.
        score=abs(k[len(rawdirections):]).max(axis=1)*.969861
        picks=np.unique(np.r_[np.argsort(gap)[-q['extra_exact']:],np.argsort(score)[-q['extra_exact']:]])
        errors=[];kept=0;maxres=0.
        for i in picks:
            try:
                try:ans=physical_ray(surf,grid[i],seeds[i])
                except (AssertionError,ArithmeticError):ans=convex_ray(surf,grid[i])
                x,n,_,_,_,er,_=ans;output.append(true_jets(surf,x,n));maxres=max(maxres,er);kept+=1
            except (AssertionError,ArithmeticError) as ex:errors.append([int(i),str(ex)])
        coords,E,z,changed,k,sup=evaluate(output);rr,g,H=changed;ka=np.max(abs(k),axis=1)*.969861
        ix=np.argmax(ka);order=np.argsort(ka)[::-1][:12]
        # A spherical Delaunay mesh of physically evaluated rays gives independent
        # unmarked values. The covering mesh can be quite nonuniform near corners.
        unique=np.unique(np.rint(coords*1e9).astype(np.int64),axis=0,return_index=True)[1];U=coords[unique];faces=ConvexHull(U).simplices.copy()
        sign=np.einsum('ij,ij->i',np.cross(U[faces[:,1]]-U[faces[:,0]],U[faces[:,2]]-U[faces[:,0]]),U[faces[:,0]])>0
        faces[~sign]=faces[~sign][:,[0,2,1]]
        tri=U[faces];mesh_chord=float(max(np.linalg.norm(tri[:,0]-tri[:,1],axis=1).max(),np.linalg.norm(tri[:,0]-tri[:,2],axis=1).max(),np.linalg.norm(tri[:,1]-tri[:,2],axis=1).max()))
        summary=dict(phase=j/2,guard=len(coords),refined=kept,missing=errors,physical_max_residual=maxres,max_seed_angle_chord=float(max(gap)),mesh_chord=mesh_chord,
            max_focal=float(ka[ix]),extreme_location=coords[ix].tolist(),min_support=float(min(sup)),n_excess=int(np.sum(ka>=1)),min_K=float(np.min(k.prod(axis=1))),peak_addresses=coords[order].tolist())
        try:
            Z=s*B.C3+U*rr[unique,None];ee,_,aa,mm,_,_=finite(Z,U,faces);summary.update(A=float(aa),H=float(mm),eigen=np.exp(ee).tolist())
        except AssertionError:summary['inverted_triangle']=True
        print('NEW TRUE SMOOTH GUARDS',json.dumps(summary),flush=True)
        np.savez_compressed(out/f'additional-true-shell-jets-{j}.npz',p=coords,r=z[0],g=z[1],H=z[2],k=k,support=sup)
        (out/f'smooth-guard-{j}.json').write_text(json.dumps(summary,indent=2))
if __name__=='__main__':main()
