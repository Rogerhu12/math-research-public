"""The R936 physical endpoint and all marked angular/radial route costs."""
import numpy as np
from numpy.polynomial.legendre import leggauss

import r931_four_lens_caps_and_signed_radial_profile as src
from r936_true_cartesian_sphere_atlas import scalar
from r936_complete_mesh_periods_and_normal_pairs import norm,unit


def worst(v,names,material,extra=None,minimum=False):
    k=np.unravel_index((np.argmin if minimum else np.argmax)(v),v.shape)
    out={"value":float(v[k]),"index":[int(x) for x in k],"labels":names,"s":float(material[k[1]])}
    if extra is not None:out.update(extra(k))
    return out


def ports(sf,grid,F,kraw):
    p=F[:,:,-1,0]-F[:,:,0,0]
    T0=unit(F[:,:,0,2]);T1=unit(F[:,:,-1,2])
    L0=np.trapezoid(norm(grid.reference[:,:,:,2]),grid.u,axis=2)
    curr=np.trapezoid(norm(F[:,:,:,2]),grid.u,axis=2)
    dirs=[];n=max(72,3*kraw)
    for k in range(n):
        z=(2*k+1)/n-1;a=k*np.pi*(3-np.sqrt(5.))
        dirs.append([np.sqrt(1-z*z)*np.cos(a),np.sqrt(1-z*z)*np.sin(a),z])
    dirs+=[[0,np.cos(a),sign*np.sin(a)] for a in np.linspace(0.,np.pi/2,65) for sign in (-1,1)]
    def address(k):
        i,j=k[:2];return dict(axial_sign=2*i-1,section_block=int(sf.addr(grid.s[j])[0]),
                              abscissa=float(grid.reference[i,j,0,0,0]))
    info={"actual_physical_chord_minus_original_length":worst(norm(p)-L0,["side","station"],grid.s,address),
          "maximum_absolute_meridian_arclength_error":worst(abs(curr-L0),["side","station"],grid.s,address)}
    for r in (.899,.987,1.):
        cost=np.full(p.shape[:2],-np.inf);arg=np.zeros_like(p)
        for d in [*dirs,unit(p),unit(T0+T1)]:
            v=np.broadcast_to(d,p.shape)
            a=np.arccos(np.clip(np.sum(v*T0,axis=-1),-1.,1.))
            b=np.arccos(np.clip(np.sum(v*T1,axis=-1),-1.,1.))
            # Integrate the two endpoint tangent cones. L0 >= 2*pi*r on
            # this original signed profile, and record that condition too.
            val=np.sum(v*p,axis=-1)-L0+r*(a-np.sin(a)+b-np.sin(b))
            mask=val>cost;arg[mask]=v[mask];cost=np.maximum(cost,val)
        row=worst(cost,["side","station"],grid.s,address)
        i,j=row["index"];row["world_direction"]=arg[i,j].tolist()
        row["actual_spatial_chord"]=p[i,j].tolist()
        row["original_length_at_witness"]=float(L0[i,j]);row["min_L_minus_2pi_r"]=float(np.min(L0)-2*np.pi*r)
        # In the paid flat waist verify the actual two individual axes,
        # in addition to the signed projection for all material marks.
        row["waist"]=cost[:,np.asarray([np.argmin(abs(grid.s-(src.SE))),
                        np.argmin(abs(grid.s-(sf.cuts[4]+src.SE)))])].tolist()
        info[str(r)]=row
    return info


_route_cache={}


def routes(sf,grid,F,nquad):
    s=grid.s;px=F[:,:,0,0];pe=F[:,:,-1,0]
    # Integrate the finite reference derivative of every straight route
    # between every angular start/end pair, in both periodic directions.
    v,w=leggauss(nquad)
    ua=sf.rad.x
    uu=(ua[:-1,None]+(ua[1:,None]-ua[:-1,None])*(v+1)/2).ravel()
    ww=((ua[1:,None]-ua[:-1,None])*np.broadcast_to(w,(len(ua)-1,len(w)))/2).ravel()
    ds=sf.rad(uu)[:,0];dsp=sf.rad(uu,1)[:,0];dyp=sf.rad(uu,1)[:,1]
    # Composite GL over native radial components, with independent block
    # size to retain full pairs without forming a three-dimensional mesh.
    key=(nquad,sf.nz,grid.s.tobytes(),ua.tobytes())
    cached=_route_cache.get(key)
    if cached is None:cached=np.empty((2,len(s),len(s)))
    ready=key in _route_cache
    best=-np.inf;site={};tested=0
    for i,x in enumerate(s):
        for shift in (0,1):
            forward=(s-x)%sf.period
            h=forward if shift==0 else np.where(forward==0,0.,forward-sf.period)
            shortest=cached[shift,i]
            for start in (() if ready else range(0,len(s),16)):
                step=h[start:start+16,None]/src.L
                phase=(x+step*uu[None,:])%sf.period
                a=sf.sec(phase);ap=sf.sec(phase,1)
                vx=(ap[...,0]+ds*ap[...,2])*step+dsp*a[...,2]
                vz=(ap[...,1]+ds*ap[...,3])*step+dsp*a[...,3]
                shortest[start:start+16]=np.sum(ww*np.sqrt(vx*vx+vz*vz+dyp*dyp),axis=1)
            excess=norm(pe-px[:,i,None])-shortest[None,:]
            k=np.unravel_index(np.argmax(excess),excess.shape)
            if excess[k]>best:
                j,l=k;best=float(excess[k]);site=dict(axial_sign=2*j-1,from_s=float(x),to_s=float(s[l]),
                        angular_direction=shift,material_path=float(shortest[l]),
                        physical_chord=float(norm(pe[j,l]-px[j,i])))
            tested+=excess.size
    _route_cache[key]=cached
    return {"maximum_diagonal_chord_excess":best,"worst_actual_pair":site,
            "all_directed_angular_cap_pairs":tested,"radial_quadrature_evaluations":len(uu)}
