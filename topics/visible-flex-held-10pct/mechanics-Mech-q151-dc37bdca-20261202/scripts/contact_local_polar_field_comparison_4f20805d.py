"""Independent polar-disk integrals for two actual shape fields with a common natural surface."""
import numpy as np
from scipy.special import roots_legendre
from contact_material_marker_disk_4f20805d import natural_quadratics,nonlinear_tile,raw_expansion


def phase_weights(shell,x):
    """Coordinates attached to each raw (pre-orthogonalization) phase function."""
    matrix,mask=raw_expansion(shell)
    weights=np.linalg.solve(matrix,np.asarray(x)[shell.basis.size:])
    return {name:float(w) for name,w,phase in zip(shell.enrichment,weights,mask) if phase}


def tile_forces(ref,y,weight,shell):
    """The five derivative-jet loads contract with the field's own basis.adj exactly once."""
    from q151_ritz import forms,NU
    a0,b0,_,j0=forms(ref);a,b,n,j=forms(y)
    if min(np.min(j0),np.min(j))<=0:raise ValueError('Singular open material point')
    invdet=1./(j0*j0)
    ai=(a0[2]*invdet,-a0[1]*invdet,a0[0]*invdet)
    def stresses(c,v):
        x,z,t=v
        tr=ai[0]*x+2*ai[1]*z+ai[2]*t
        v0=(1.-NU)*invdet;s=2*c*weight*j0
        return [(s*o)[...,None] for o in (tr*ai[0]-v0*t,tr*ai[1]+v0*z,tr*ai[2]-v0*x)]
    S=stresses(shell.Cm,[(i-k)/2 for i,k in zip(a,a0)])
    B=stresses(shell.Cb,[i-k for i,k in zip(b,b0)])
    _,p,q,r,s,t=y
    gn=B[0]*r+2*B[1]*s+B[2]*t
    gc=(gn-n*np.sum(gn*n,axis=-1)[...,None])/j[...,None]
    return np.stack((S[0]*p+S[1]*q+np.cross(q,gc),S[1]*p+S[2]*q+np.cross(gc,p),B[0]*n,2*B[1]*n,B[2]*n))


def polar_field(shell,x):
    def read(q,u,side):
        view=shell.sample('cap',q,u,side)
        return view.grid.y0,view.grid.y0+view.basis.apply(x),view.basis.adj
    return read


def compare_polar_fields(shell0,x0,shell1,x1,*,readers=None,rules=None,with_gradients=True,progress=None):
    """Return (small summary, physical coefficient-gradient arrays). Optional readers(q,u,side) return (ref,absolute_y,adjoint).
    
    A rule tuple is (name, radial_edges, Gauss_order, n_theta). Only those explicit intervals are integrated.
    Each gradient belongs to its own original chart. The older and newer coefficient spaces may differ.
    """
    from q151_ritz import NU
    if (shell0.h,shell0.Cm,shell0.Cb)!=(shell1.h,shell1.Cm,shell1.Cb):raise ValueError('Different thickness or material')
    if readers is None:readers=(polar_field(shell0,x0),polar_field(shell1,x1))
    if rules is None:
        from q151_geometry import INNER
        r=INNER/16.;d=INNER/3.;edges=np.array([0.,r,d-r,d,d+r,INNER])
        rules=[('coarse',edges,3,128),('fine',np.sort(np.r_[edges,(edges[1:]+edges[:-1])/2]),5,256)]
    summaries={};arrays={}
    for tag,edges,order,nt in rules:
        edges=np.asarray(edges,float);wq,nq=roots_legendre(order)[::-1]
        if tag in summaries or len(edges)<2 or np.any(np.diff(edges)<=0) or nt<4:raise ValueError('Invalid explicit polar rule')
        widths=np.diff(edges);rad=((edges[1:]+edges[:-1])[:,None]/2+widths[:,None]*nq/2).ravel()
        weights=(widths[:,None]*wq/2).ravel();ang=np.arange(nt)*2*np.pi/nt
        N=(shell0.size,shell1.size);grad=[np.zeros(n) for n in N] if with_gradients else None
        energies=np.zeros((2,2));peaks=np.tile([np.inf,-np.inf]*3,(2,1));mass=0.
        max_delta=np.zeros(6);max_ref=np.zeros(6);mean_delta=np.zeros(6);h0=np.zeros(2)
        for side in (1,-1):
            for i in range(0,len(rad),2):
                q=rad[i:i+2];w=weights[i:i+2,None]*2*np.pi/nt
                for j in range(0,nt,64):
                    u=ang[j:j+64];ref,y0,adj0=readers[0](q,u,side);ref1,y1,adj1=readers[1](q,u,side)
                    ref,y0,ref1,y1=map(np.asarray,(ref,y0,ref1,y1))
                    if not all(z.shape==(6,len(q),len(u),3) for z in (ref,y0,ref1,y1)):raise ValueError('Wrong six-jet shape')
                    max_ref=np.maximum(max_ref,np.max(abs(ref1-ref),axis=(1,2,3)))
                    delta=y1-y0;norm=np.linalg.norm(delta,axis=-1);j0=np.linalg.norm(np.cross(ref[1],ref[2]),axis=-1)
                    area=w*j0;mass+=float(np.sum(area));mean_delta+=np.sum(norm*norm*area,axis=(1,2));max_delta=np.maximum(max_delta,norm.max(axis=(1,2)))
                    h0+=np.asarray(natural_quadratics(ref,delta[None,...],w,shell0.Cm,shell0.Cb,NU)).ravel()
                    for k,(shell,y,adj) in enumerate(((shell0,y0,adj0),(shell1,y1,adj1))):
                        en,ex=nonlinear_tile(ref,y,w,side,shell)
                        energies[k]+=en;peaks[k,::2]=np.minimum(peaks[k,::2],ex[::2]);peaks[k,1::2]=np.maximum(peaks[k,1::2],ex[1::2])
                        if with_gradients:grad[k]+=adj(tile_forces(ref,y,w,shell))
                if progress is not None:progress(dict(polar_field_comparison=[tag,int(side),min(i+2,len(rad)),len(rad)]))
        summaries[tag]=dict(radial_edges=edges.tolist(),order=order,angular_nodes=nt,reference_area_mm2=mass,
            signed_middle_exterior_interior_strain=[p.tolist() for p in peaks],membrane_and_bending_Nmm=energies.tolist(),
            newer_minus_older_membrane_and_bending_Nmm=(energies[1]-energies[0]).tolist(),
            max_reference_sixjet_difference=max_ref.tolist(),physical_delta_max_euclidean_by_jet=max_delta.tolist(),
            physical_delta_material_rms_by_jet=np.sqrt(mean_delta/mass).tolist(),natural_delta_quadratics_membrane_bending_Nmm=h0.tolist())
        if with_gradients:
            arrays[tag+'_old']=grad[0];arrays[tag+'_new']=grad[1]
    return dict(levels=summaries,scope='Each pair uses the same material quadrature and the supplied older natural geometry. The reference six-jet discrepancy is reported separately. Gradients stay in their own coefficient frames.'),arrays
