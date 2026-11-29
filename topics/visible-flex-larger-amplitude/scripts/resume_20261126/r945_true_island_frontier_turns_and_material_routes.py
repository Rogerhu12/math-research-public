"""The R945 physical endpoint and all marked angular/radial route costs."""
import numpy as np
from numpy.polynomial.legendre import leggauss

import r945_signed_return_and_moving_island_geometry as src
from r945_true_cartesian_island_and_free_shoulders import scalar
from r945_complete_closed_sphere_mesh_and_normal_pairs import norm,unit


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
    paid=positive_stations(sf,grid.s)
    at=int(np.argmin(abs(grid.u-src.U1)))
    if abs(grid.u[at]-src.U1)>2e-10:raise ValueError("missing real inner island frontier")
    pos=F[:,:,at,0]
    fin=F[:,:,-1,0]
    start_t=unit(F[:,:,at,2])
    end_t=unit(F[:,:,-1,2])
    nlat=max(8,int(np.ceil(np.sqrt(3*kraw))))
    directions=[[np.sin(th)*np.cos(ph),np.sin(th)*np.sin(ph),np.cos(th)]
                for th in np.linspace(0,np.pi,nlat+1)
                for ph in np.arange(2*nlat)*(np.pi/nlat)]
    dpos=(fin-pos)[:,paid]
    st=start_t[:,paid];en=end_t[:,paid]
    remaining=src.L-src.U1
    actual=np.full(dpos.shape[:2],-np.inf)
    winning=np.zeros_like(dpos)
    for v in [*directions,unit(dpos),unit(st+en)]:
        v=np.broadcast_to(v,dpos.shape)
        a=np.arccos(np.clip(np.sum(v*st,axis=-1),-1.,1.))
        b=np.arccos(np.clip(np.sum(v*en,axis=-1),-1.,1.))
        # Whole meridian and here remaining exact length both exceed 2*pi.
        value=np.sum(v*dpos,axis=-1)-remaining+a-np.sin(a)+b-np.sin(b)
        use=value>actual
        winning[use]=v[use];actual=np.maximum(actual,value)
    i,j=np.unravel_index(np.argmax(actual),actual.shape)
    info["island_frontier_turn"]=dict(value=float(actual[i,j]),
           axial_sign=2*int(i)-1,s=float(grid.s[paid[j]]),u=src.U1,
           world_direction=winning[i,j].tolist(),actual_spatial_chord=dpos[i,j].tolist(),
           start_tangent=st[i,j].tolist(),end_tangent=en[i,j].tolist(),
           remaining_length=remaining,minimum_angular_budget=remaining-2*np.pi,
           all_material_marks=int(len(paid)),direction_samples=len(directions)+2,
           all_direction_upper=float(np.max(actual+(norm(dpos)+4)*np.pi/nlat)))
    return info


def positive_stations(sf,ss):
    take=[]
    for i,s in enumerate(ss):
        block,k=sf.addr(s)
        if block not in (0,4):continue
        x=abs(k-src.SE)
        if ((block==0 and src.SCUT[1]-1e-10<=x<=src.SCUT[2]+1e-10) or
            (block==4 and (src.SCUT[0]-1e-10<=x<=src.SCUT[1]+1e-10 or
                             src.SCUT[2]-1e-10<=x<=src.SCUT[3]+1e-10))):take.append(i)
    return np.array(take,int)


_route_cache={}


def route_band(sf,grid,F,nquad,first):
    s=grid.s;start_id=int(np.argmin(abs(grid.u-first)))
    px=F[:,:,start_id,0];pe=F[:,:,-1,0]
    origins=np.arange(len(s)) if first==0 else positive_stations(sf,s)
    # Integrate the finite reference derivative of every straight route
    # between every angular start/end pair, in both periodic directions.
    v,w=leggauss(nquad)
    ua=sf.rad.x[sf.rad.x>=first-2e-11]
    uu=(ua[:-1,None]+(ua[1:,None]-ua[:-1,None])*(v+1)/2).ravel()
    ww=((ua[1:,None]-ua[:-1,None])*np.broadcast_to(w,(len(ua)-1,len(w)))/2).ravel()
    ds=sf.rad(uu)[:,0];dsp=sf.rad(uu,1)[:,0];dyp=sf.rad(uu,1)[:,1]
    # Composite GL over native radial components, with independent block
    # size to retain full pairs without forming a three-dimensional mesh.
    key=(nquad,sf.nz,grid.s.tobytes(),ua.tobytes(),float(first))
    cached=_route_cache.get(key)
    if cached is None:cached=np.empty((2,len(s),len(s)))
    ready=key in _route_cache
    best=-np.inf;site={};tested=0
    for i in origins:
        x=s[i]
        for shift in (0,1):
            forward=(s-x)%sf.period
            h=forward if shift==0 else np.where(forward==0,0.,forward-sf.period)
            shortest=cached[shift,i]
            for start in (() if ready else range(0,len(s),16)):
                step=h[start:start+16,None]/(src.L-first)
                phase=(x+step*(uu[None,:]-first))%sf.period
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

def routes(sf,grid,F,nquad):
    out=route_band(sf,grid,F,nquad,0.)
    out["paid_frontier_to_any_rim"]=route_band(sf,grid,F,nquad,src.U1)
    return out
