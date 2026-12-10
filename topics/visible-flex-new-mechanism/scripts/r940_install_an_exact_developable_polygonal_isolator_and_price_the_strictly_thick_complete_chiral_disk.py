"""Make three disjoint, exact Euclidean cylindrical sectors on the enlarged polar disk, extend one world map, and reprice the real cap."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from flint import arb,ctx
import r940_install_a_c2_flat_circular_polar_seat_on_the_taller_zero_period_chiral_cap as polar
from r940_raise_actual_convex_ridges_on_the_whole_flux_closed_chiral_cap_by_marked_disk_energy_and_directed_spatial_support import prepare,price
from r940_optimize_the_eight_free_physical_ridge_centers_and_positive_disk_clock_on_the_attained_flux_closed_cap import posmap,mapped_gram
from r940_enclose_the_global_jacobian_of_a_local_cubic_harmonic_disk_clock_on_the_attained_physical_ridge import mat
from r940_locate_two_complete_marked_spatial_meshes_on_the_corrected_positive_chiral_cap_by_primal_and_dual_ray_witnesses import ar,witnesses,certify
def S(t):
    s=np.clip(t,0.,1.)
    return s**3*(10+s*(-15+6*s))
def interval(x):
    return [np.nextafter(float(x.lower()),-np.inf),np.nextafter(float(x.upper()),np.inf)]
def warp(X,dirs,angles,B):
    # Gauss-Legendre integrates the smooth trigonometric primitive independently on the two polynomial spans.
    c=B/2;d=B-c
    high=S((X[:,2]-1.48)/.1);shift=np.zeros_like(X);valid=high>0
    nodes,wt=np.polynomial.legendre.leggauss(18)
    for n,A in zip(dirs,angles):
        t=(X[valid,:2]@n-c)/d;g=np.zeros((len(t),2))
        for j in (0,1):
            width=np.clip(t-j,0.,1);v=.5*width[:,None]*(nodes+1)
            ph=-A*S(v if j==0 else 1-v)
            g[:,0]+=.5*d*width*((-2*np.sin(ph/2)**2)@wt)
            g[:,1]+=.5*d*width*(np.sin(ph)@wt)
        shift[valid,:2]+=g[:,0,None]*n
        shift[valid,2]+=g[:,1]
    return X+high[:,None]*shift
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());inp=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True);ctx.prec=180
    oldgeom=json.loads(next(inp.rglob('whole-flat-seat-geometry.json')).read_text());assert oldgeom['member']==cfg['seed']
    g0=polar.verify_arrays(next(inp.rglob('flux-closed-chiral-cap-directed-polygon-and-normal-lanes.npz')),cfg['polygon']);g={k:g0[k] for k in g0.files}
    pp=polar.verify_arrays(next(inp.rglob('actual-flat-polar-disk-on-the-tall-zero-period-upper-cap.npz')),cfg['seed']);B=float(pp['flat_radius']);b=float(pp['ell3_axial']);q=float(pp['ell3_radial']);zc=float(pp['center_height']);E=float(pp['switch'])
    assert B==.125 and float(pp['rolling_radius'])==.30
    flat=polar.verify_arrays(next(inp.rglob('actual-taller-physical-ridge-with-an-independent-low-opposite-disk-diameter-budget.npz')),cfg['tall'])
    old=polar.verify_arrays(next(inp.rglob('actual-optimized-eight-center-ridge-and-composed-positive-clock.npz')),cfg['parent'])
    clk=polar.verify_arrays(next(inp.rglob('actual-positive-local-cubic-correction-of-the-ridge-disk-harmonic-chart.npz')),cfg['clock'])
    directions=np.array([[1.,0.],[-.5,np.sqrt(3)/2],[-.5,-np.sqrt(3)/2]])
    angles=np.array([1,2,3])*2.**-18
    # Analytic operator bounds on the whole ambient map, including both positive-sector continuations where supports may overlap.
    total=sum(ar(v) for v in angles);d=ar(B)/2;w=arb('0.1');disp=2*d*total
    eta=total+arb('1.875')/w*disp
    H=arb('1.875')/d*total+2*arb('1.875')*total/w+6*disp/w**2
    rho=(1-eta)**2/((1+eta)/ar(oldgeom['rolling_lower'])+H)
    D=ar(oldgeom['whole_two_cap_D'])+2*disp
    mix=(arb('1.48')-arb('1.41'))/(arb('1.604')-arb('1.41'))
    positive=arb('.0023945')*mix-disp-(arb('2.5')+arb('.572'))*(2*eta/(1-eta))
    assert rho>arb('.286') and D<arb('2.86') and positive>0
    # The area of the supporting low hemisphere/old port is unaffected; its verified margin persists.
    O=g['O'];info=json.loads(next(inp.rglob('flux-closed-center-polygon.json')).read_text());g['minimum_colatitude']=np.arctan2(info['horizontal_chord'],1.410+abs(float(O[2])))
    phi=[(2*arb.pi()*k/128).sin_cos() for k in range(128)]
    pts=[]
    for i in range(-16,17):
        t=arb(i)/16;v=16**3-abs(i)**3;rr=ar(B)+ar(q)*(arb(v).root(3)/16 if v else arb(0));zz=ar(zc)+ar(b)*t
        pts.extend([[interval(rr*co),interval(rr*si),interval(zz)] for si,co in phi])
    dd=np.vstack((flat['centers'],flat['old_centers']));g['Y']=np.concatenate((g['Y'],np.stack((dd,dd),axis=2),np.array(pts)))
    err=ar(b)/16+(ar(B)+ar(q))*(1-(arb.pi()/128).cos())
    g['rho_inner']=min(float(g['rho_inner']),.3-float(pp['switch'])*3-2.**-20*np.log(8))-1e-11
    g['rho_outer']=max(float(g['rho_outer']),.3+float(err.upper())+1e-11)
    meshes=[]
    for grid in cfg['meshes']:
        m,Q,T,Z=prepare(g,grid);n=len(T);qm=Q.copy()
        for c in old['layers']:qm+=posmap(qm,c)@c.reshape(-1,2)
        qm+=mat(qm,int(clk['cell_count']))@clk['controls'].reshape(-1,2)
        ii,aa,norm=witnesses(g['Y'].mean(axis=2),O,m['w'],(g['rho_inner']+g['rho_outer'])/2);lo,hi,wn=certify(g,m['w'],ii,aa,norm)
        X=O+(.5*(lo+hi))[:,None]*wn;X[:n]=g['X'][m['rimids']].mean(axis=2)
        NX=warp(X,directions,angles,B)
        meshes.append(dict(grid=grid,vertex_count=len(X),gram=mapped_gram(NX,m['faces'],qm),energy=price(NX,m,Q,T,Z,False),ray_width=float((hi-lo).max()),max_change=float(np.linalg.norm(NX-X,axis=1).max())))
        np.savez_compressed(out/f'complete-developable-seat-closed-disk-{n}.npz',X=NX,Q=qm,faces=m['faces'],old_ray_lower=lo,old_ray_upper=hi)
    dst=out/'complete-creased-free-developable-isolator-on-the-zero-flux-cap.npz'
    np.savez_compressed(dst,parent=cfg['tall'],seat=oldgeom['member'],directions_symbolic='[1,0],[-1/2,+sqrt(3)/2],[-1/2,-sqrt(3)/2]',angles=angles,radius=B,flat_inradius=B/2,zlow=1.48,zwidth=.1)
    zz=g['X'][:,2,:];zdiff=float(zz[:,0].max()-zz[:,1].min()-1e-12);assert zdiff>0
    res=dict(unchanged_flat_disk=B/2,full_flat_domain=B,old_radius=oldgeom['rolling_lower'],tube_lower=float(rho.lower())-1e-11,diameter_upper=float(D.upper())+1e-12,high_flow_lower=float(positive.lower())-1e-12,
        displacement=float(disp.upper())+1e-12,first=float(eta.upper())+1e-12,second=float(H.upper())+1e-12,true_rim_height_variation=zdiff,meshes=meshes,member=hashlib.sha256(dst.read_bytes()).hexdigest())
    print(json.dumps(res),flush=True);(out/'complete-bent-isolation-disk.json').write_text(json.dumps(res))
if __name__=='__main__':main()
