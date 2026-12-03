"""Resolve the material-fixed polar markings and the inherited phase fields on the actual small disk."""
import numpy as np
from scipy.special import roots_legendre
from contact_F15_30deg_fine_4f20805d import raw,save,check


def ortho(a,b,c,cov):
    a00,a01,jac=cov
    r=a01/a00
    return np.stack((a/a00,(b-r*a)/jac,(c-2*r*b+r*r*a)*a00/(jac*jac)))


def invariant(s,nu):
    a,b,c=s
    return nu*(a+c)**2+(1.-nu)*(a*a+2*b*b+c*c)


def natural_quadratics(ref,delta,weight,cm,cb,nu):
    """Apply the zero-strain Koiter second variation to each field on this one tensor tile."""
    p,q,rr,rs,ss=ref[1:];n0=np.cross(p,q);jac=np.linalg.norm(n0,axis=-1)
    check(np.min(jac)>0.,'Singular open material polar point')
    n=n0/jac[...,None];cov=(np.sum(p*p,axis=-1),np.sum(p*q,axis=-1),jac)
    dq,du,dqq,dqu,duu=(delta[:,i] for i in range(1,6))
    dot=lambda x,y:np.sum(x*y,axis=-1)
    dc=np.cross(dq,q)+np.cross(p,du)
    dn=(dc-n*dot(dc,n)[...,None])/jac[...,None]
    dE=ortho(dot(p,dq),.5*(dot(q,dq)+dot(p,du)),dot(q,du),cov)
    dB=ortho(dot(dn,rr)+dot(n,dqq),dot(dn,rs)+dot(n,dqu),dot(dn,ss)+dot(n,duu),cov)
    w=weight*jac
    return 2*cm*np.sum(invariant(dE,nu)*w,axis=(1,2)),2*cb*np.sum(invariant(dB,nu)*w,axis=(1,2))


def nonlinear_tile(ref,y,weight,side,shell):
    from q151_ritz import forms,NU
    a,b,_,jac=forms(ref);g,k,_,j=forms(y)
    check(np.min(jac)>0 and np.min(j)>0,'Degenerate local material surface')
    cov=a[0],a[1],jac
    e=ortho(*[(u-v)/2 for u,v in zip(g,a)],cov)
    kap=ortho(*[u-v for u,v in zip(k,b)],cov)
    factors=[e,e-side*shell.h/2*kap,e+side*shell.h/2*kap]
    ext=[]
    for a,b,c in factors:
        mid=(a+c)/2;rad=np.hypot((a-c)/2,b)
        ext.extend([float(np.min(mid-rad)),float(np.max(mid+rad))])
    w=weight*jac
    return np.array([shell.Cm*np.sum(invariant(e,NU)*w),shell.Cb*np.sum(invariant(kap,NU)*w)]),np.array(ext)


def raw_expansion(shell):
    n=len(shell.enrichment);T=np.zeros((n,n))
    is_phase=np.zeros(n,dtype=bool)
    for j,label in enumerate(shell.enrichment):
        c=shell.enrichment_coeff[label]
        check(len(c)==j+1,'Different retained triangular phase register')
        T[:j+1,j]=c;is_phase[j]=label.startswith('phase_')
    return T,is_phase


def marker_disk(old,fine,geom,angles,co,actual_old,out,progress):
    from q151_geometry import INNER
    from q151_ritz import NU,R
    from amplitude_radial_equilibrium_4f20805d import RadialRule
    from contact_F15_30deg_fine_4f20805d import digest
    angles=np.asarray(angles)
    phase_index={float(a):i for i,a in enumerate(angles)}
    T,mask=raw_expansion(fine)
    registered={float(label.split('_')[-1]):T[:,j] for j,label in enumerate(fine.enrichment) if mask[j]}
    allco=np.column_stack([np.pad(co[0],((0,len(fine.enrichment)-len(old.enrichment)),(0,0))),co[1],
                          *[v for v in registered.values()]])
    actual=np.r_[actual_old,np.zeros(fine.size-old.size)]
    physical_raw=np.linalg.solve(T,actual[fine.basis.size:])
    active_phase=T[:,mask]@physical_raw[mask]
    ords=['position','q','u','qq','qu','uu']
    # Use points both inside the eccentric marker supports and within the pole-centered lower marker.
    radius=INNER/16.;center=INNER/3.
    rs=INNER*np.r_[1/64,1/32,1/21,1/3-1/32,1/3-1/65,1/3,1/3+1/64,1/3+1/32,.97]
    u=np.unique(np.mod(np.r_[np.arange(72)*2*np.pi/72,np.array([0.,.037,.091,np.pi/2+.037,np.pi+.091])],2*np.pi))
    srczero=np.zeros((len(angles),6));matched=np.zeros((len(angles),6))
    scale=fine.scale*150/geom.height
    for side in (1,-1):
        base=np.asarray(geom.jets('cap',rs,u,side=side,alpha=0.,markers=True))*scale
        unmarked=np.asarray(geom.jets('cap',rs,u,side=side,alpha=0.,markers=False))*scale
        for i,a in enumerate(angles):
            current=np.asarray(geom.jets('cap',rs,u,side=side,alpha=np.deg2rad(a),markers=True))*scale-base
            plain=np.asarray(geom.jets('cap',rs,u,side=side,alpha=np.deg2rad(a),markers=False))*scale-unmarked
            srczero[i]=np.maximum(srczero[i],np.max(abs(current),axis=(1,2,3)))
            matched[i]=np.maximum(matched[i],np.max(abs(current-plain),axis=(1,2,3)))
    check(np.max(srczero)==0. and np.max(matched)==0.,
          'The prescribed fixed-material polar source differs from its analytic zero increment')
    rings=np.array([0.,radius,center-radius,center,center+radius,INNER])
    metrics={};readings={}
    for lab,order,nt in [('coarse',3,128),('fine',5,256)]:
        nodes,w=roots_legendre(order)
        boundaries=rings if lab=='coarse' else np.sort(np.r_[rings,(rings[1:]+rings[:-1])/2])
        step=np.diff(boundaries)
        q=((boundaries[1:,None]+boundaries[:-1,None])/2+step[:,None]*nodes/2).ravel()
        qw=(step[:,None]*w/2).ravel();all_u=2*np.pi*np.arange(nt)/nt
        local_max=np.zeros((allco.shape[1],6));energy=np.zeros((allco.shape[1],2))
        energies=np.zeros((2,2));peaks=np.tile(np.array([np.inf,-np.inf]*3),(2,1))
        for side in (1,-1):
            for first in range(0,len(q),2):
                qr=q[first:first+2];weight=qw[first:first+2,None]*(2*np.pi/nt)
                for j in range(0,nt,64):
                    uu=all_u[j:j+64];view=fine.sample('cap',qr,uu,side)
                    basis=np.asarray(view.basis.extra);ref=view.grid.y0
                    for start in range(0,allco.shape[1],16):
                        stop=min(start+16,allco.shape[1])
                        fields=np.einsum('cjrut,ca->ajrut',basis,allco[:,start:stop],optimize=True)
                        local_max[start:stop]=np.maximum(local_max[start:stop],np.max(abs(fields),axis=(2,3,4)))
                        wm,wb=natural_quadratics(ref,fields,weight,fine.Cm,fine.Cb,NU)
                        energy[start:stop,0]+=wm;energy[start:stop,1]+=wb
                    real=ref+view.basis.apply(actual)
                    removed=np.einsum('cjrut,c->jrut',basis,active_phase,optimize=True)
                    for k,field in enumerate((real,real-removed)):
                        eng,ex=nonlinear_tile(ref,field,weight,side,fine)
                        energies[k]+=eng;peaks[k,::2]=np.minimum(peaks[k,::2],ex[::2]);peaks[k,1::2]=np.maximum(peaks[k,1::2],ex[1::2])
                progress(dict(marker_disk=[lab,int(side),min(first+2,len(q)),len(q)]))
        metrics[lab]=(local_max,energy)
        readings[lab]=dict(radial_nodes=len(q),angular_nodes=nt,radial_edges=boundaries.tolist(),
            actual_shape=dict(membrane_and_bending_Nmm=energies[0].tolist(),signed_middle_exterior_interior_strains=peaks[0].tolist()),
            same_local_jets_with_inherited_phase_contribution_removed=dict(membrane_and_bending_Nmm=energies[1].tolist(),
                  signed_middle_exterior_interior_strains=peaks[1].tolist()),
            absolute_energy_difference_Nmm=abs(energies[0]-energies[1]).tolist(),signed_peak_difference=(peaks[0]-peaks[1]).tolist())
    banks=[];n=len(angles);names=list(registered)
    for first in range(0,n,12):
        rec=[]
        for i in range(first,min(first+12,n)):
            a=float(angles[i]);row=dict(degrees=a,fixed_marker_direct_sixjet_max=srczero[i].tolist(),
                       marked_minus_unmarked_source_increment_sixjet_max=matched[i].tolist())
            for tag,k in [('F15_projection',i),('F7p5_projection',n+i)]+(
                    [('literal_registered_phase',2*n+names.index(a))] if a in registered else []):
                row[tag]={lab:dict(sixjet_max_abs=metrics[lab][0][k].tolist(),
                      integrated_membrane_bending_natural_quadratics_Nmm=metrics[lab][1][k].tolist()) for lab in ('coarse','fine')}
            rec.append(row)
        dest=out/f'material_marker_disk_angles_{first:02d}.json';save(dest,dict(jet_order=ords,angles=rec))
        banks.append(dict(path=dest.name,sha256=digest(dest),first=first,count=len(rec)))
    g=fine.grid;source_geom=getattr(geom,'source',geom)
    prod={}
    for name,order,nt,pc in [('G3t256',3,256,16),('G5t512',5,512,32)]:
        rr=RadialRule(source_geom,order,nt,pc).axes['cap'][0]
        prod[name]=dict(minimum_radius=float(np.min(rr)),radial_nodes_in_marker_disk=int(np.count_nonzero(rr<=INNER)))
    return dict(marker_radius=radius,flat_disk_radius=INNER,retained_radial_nodes_in_disk=int(np.count_nonzero((g.dq>=0)&(g.q<=INNER))),
          source_rules=prod,actual_old_x_sha256=raw(actual_old),fixed_chart_raw_phase_coefficient_max=float(np.max(abs(physical_raw[mask]))),
          natural_zero_verified_for_every_angle=True,polar_phase_banks=banks,actual_parent_nonlinear_marker_disk=readings,
          labels_with_legacy_marker_motion=[name for k,name in enumerate(names) if name in old.angles and np.max(metrics['fine'][0][2*n+k])>1.e-7],
          scope='Both finite local quadratures cover the marked material disk. The true phase increment vanishes there. The last comparison removes the raw phase contribution from the actual parent only on the disk to measure sensitivity, without creating a displacement coordinate or substituting a new equilibrium.')
