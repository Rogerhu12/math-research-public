"""Compute virtual work of explicit material-footprint displacements on a signed equilibrium."""
from copy import copy
from types import SimpleNamespace

import numpy as np


def shell_terms(shell,field,foot,rule,ng,direction):
    """Integrate only affected nodes. All omitted nodes have exactly zero trial displacement and derivatives."""
    from q151_ritz import forms
    from koiter_block_tangent_kernel_4f20805d import local_material_tangent
    size=foot.size
    g=np.zeros(size);H0=np.zeros((size,size));nused=0;tiles=0;deltas=np.zeros((2,2))
    u=np.arange(ng)*2*np.pi/ng
    for chart in ('shoulder','cap'):
        qs,ws=rule.axes[chart]
        for side in (1,-1):
            if not foot.support_rows(chart,qs,side):
                continue
            for start in range(0,len(qs),8):
                q=qs[start:start+8];w=ws[start:start+8]
                if not foot.support_rows(chart,q,side):
                    continue
                scalar=foot.scalar_jets(chart,q[:,None],u[None,:],side)
                used=np.flatnonzero(np.any(scalar[0]!=0.,axis=(0,2)))
                if not len(used):
                    continue
                us=u[used]
                sample=shell.sample(chart,q,us,side)
                J=foot.cartesian_columns(chart,q[:,None],us[None,:],side)
                y=sample.jets(field);y0=sample.grid.y0
                tile=copy(shell);tile.grid=sample.grid;tile.basis=sample.basis;tile.s=copy(shell.s)
                ref=tile.s
                ref.a,ref.b,_,j=forms(y0)
                if not np.isfinite(j).all() or j.min()<=0:
                    raise ValueError('Degenerate natural material footprint tile')
                ref.detai=1/j**2;ref.ai=(ref.a[2]*ref.detai,-ref.a[1]*ref.detai,ref.a[0]*ref.detai)
                ref.weights=j*w[:,None]*(2*np.pi/ng)
                # The constitutive forces already contain the original signed material quadrature.
                natural=copy(tile);natural.jets=lambda _:y0
                L=local_material_tangent(natural,np.zeros_like(field))
                columns=J[1:].transpose(1,2,0,3,4).reshape(len(q),len(us),15,size)
                LC=L@columns
                H0+=columns.reshape(-1,size).T@LC.reshape(-1,size)
                tile.jets=lambda _:y
                tile.basis=SimpleNamespace(adj=lambda forces:np.einsum('dquc,dquck->k',forces,J[1:],optimize=True))
                energy,tg=tile.energy_gradient(field);g+=tg
                path=J@direction
                for k,eps in enumerate((1.e-5,5.e-6)):
                    for h,sgn in enumerate((-1,1)):
                        tile.jets=lambda _,ys=y+sgn*eps*path:ys
                        e,_=tile.energy_gradient(field)
                        deltas[k,h]+=e-energy
                nused+=int(np.sum(np.any(scalar[0][:,used]!=0,axis=-1)));tiles+=1
    if not tiles:raise ValueError('No source nodes in the measured footprint')
    lam,V=np.linalg.eigh((H0+H0.T)/2)
    if not np.isfinite(lam).all() or lam[0]<=np.finfo(float).eps*len(lam)*lam[-1]:
        raise ValueError('The footprint natural Koiter matrix did not resolve all trial fields')
    W=V/np.sqrt(lam)
    actual=float(g@direction)
    fd=[(r[1]-r[0])/(2*eps) for r,eps in zip(deltas,(1.e-5,5.e-6))]
    report=dict(active_source_nodes=nused,active_tiles=tiles,natural_eigenvalue_range=[float(lam[0]),float(lam[-1])],
                source_action_Nmm=actual,central_shell_action_Nmm=list(map(float,fd)),
                centered_difference_between_steps_Nmm=float(abs(fd[1]-fd[0])),
                directional_energy_changes_Nmm=deltas.tolist())
    return g,H0,W,report


def contact_terms(cp,x,theta,d,p,foot):
    """Use the exact loaded contact matrix's original weighted, unilateral first variation at active nodes."""
    from contact_loaded_tangent_4f20805d import local_tangent,visit
    gradient=np.zeros(foot.size);represented=0
    def collect(band,r,u,factor,take,finger,pu,pv,n,j,offset,direction,dist,gap,kw,axis,near):
        nonlocal represented
        ri,ui=r[take],u[take]
        for side in (1,-1):
            select=np.flatnonzero((band.dq[ri]<0)&(band.side[ri]==side)&(gap>0))
            if not len(select):continue
            rows=ri[select];cols=ui[select]
            J=foot.cartesian_columns('shoulder',band.q[rows],band.u[cols],side)
            represented+=int(np.count_nonzero(np.any(J[0]!=0,axis=(1,2))))
            f,_=local_tangent(pu[select],pv[select],n[select],j[select],offset[select],
                              direction[select],dist[select],gap[select],kw[select],axis)
            jet=J[:3].transpose(1,0,2,3).reshape(len(select),9,foot.size)
            gradient[:]+=np.einsum('nc,nck->k',f[:,:9],jet,optimize=True)
    _,status=visit(cp,x,theta,d,p.penalty,0.,collect)
    return gradient,dict(loaded_nodes_whose_center_displacement_has_support=represented,
                         material_nodes=status['active_material_nodes'],material_set_sha256=status['active_set_sha256'])
