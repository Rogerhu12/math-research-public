"""Ordered spatial tangent balls and both principal curvatures on the represented first connector."""
import numpy as np
from r851_native_paid_book import aid
from r859_material_two_jets_with_variations import variable
from r931_alternating_two_mode_spatial_bridge_and_positive_clock import EPS,L,SHAPES,chain,field,read_table


def measure(book,values,n,widths,tau):
    values=np.asarray(values,float)
    if values.shape!=(len(SHAPES),) or np.any(~np.isfinite(values)):
        raise ValueError('invalid actual first-connector coefficient vector')
    wl,wr=widths
    edges=np.arange(4)*(np.pi/2)
    angles=np.unique(np.r_[np.arange(32)*(2*np.pi/32),np.mod(edges-.25,2*np.pi),edges+.25,
                           np.pi/2-np.arcsin(.110),np.pi/2+np.arcsin(.110)])
    xc=np.unique(np.r_[0.,EPS,2*EPS,EPS+wl*np.arange(1,13)/12,
                      np.linspace(EPS+wl,L-EPS-wr,13),L-EPS-wr*np.arange(1,13)/12,L-2*EPS,L-EPS,L])
    key=['R931-signed-angular-arch-including-both-source-orders',list(widths),aid(values),n,aid(xc),aid(angles),float(tau)]
    direction=np.zeros_like(values)
    tab=read_table(book,angles,values,direction,n,widths)
    def calculate():
        x=variable(xc[:,None],(1,0,0))
        phi=variable(angles[None,:],(0,1,0))
        field0,bump=field(x,phi,values,direction,widths)
        field0[2]+=bump*chain(tab['b'])
        shape=(len(xc),len(angles))
        def component(i,j):
            return np.stack([np.broadcast_to(z.at(i,j,0),shape) for z in field0],axis=-1)
        p,ps,pa,pss,psa,paa=[component(i,j) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
        cross=np.cross(ps,pa);area=np.linalg.norm(cross,axis=-1)
        if np.any(~np.isfinite(area)) or np.any(area<=0):raise ValueError('degenerate sampled physical connector')
        nu=cross/area[...,None]
        dot=lambda a,b:np.einsum('...j,...j->...',a,b)
        E,F,G=dot(ps,ps),dot(ps,pa),dot(pa,pa)
        e,f,g=dot(nu,pss),dot(nu,psa),dot(nu,paa)
        hh=(G*e+E*g-2*F*f)/(2*area**2);kk=(e*g-f*f)/area**2
        disk=np.sqrt(np.maximum(0.,hh**2-kk))
        principal=np.stack((hh-disk,hh+disk),axis=-1)
        pts=p.reshape((-1,3));normals=nu.reshape((-1,3))
        witness=[None,None];counts=[0,0]
        for i in range(len(pts)):
            d=pts-pts[i];rr=dot(d,d)
            if np.any(np.r_[rr[:i],rr[i+1:]]<=0):raise ValueError('distinct sampled material points coincide')
            rr[i]=np.inf
            z=2*tau*(d@normals[i])/rr
            for k,sign in enumerate((1,-1)):
                v=sign*z;v[i]=-np.inf
                idx=int(np.argmax(v));row=(float(v[idx]),i,idx)
                counts[k]+=int(np.count_nonzero(v>1))
                if witness[k] is None or row[0]>witness[k][0]:witness[k]=row
        i,j=np.searchsorted(xc,[EPS,2*EPS]);angle=int(np.flatnonzero(angles==np.pi/2)[0])
        d=p[j,angle]-p[i,angle];rsq=float(d@d)
        probes=[[rsq-2*sign*tau*float(normal@delta) for sign in (1,-1)]
                for normal,delta in ((nu[i,angle],d),(nu[j,angle],-d))]
        source=int(i)*len(angles)+angle
        delta=pts-pts[source];den=dot(delta,delta);den[source]=np.inf
        forward=2*tau*(delta@normals[source])/den
        reverse=-2*tau*dot(normals,delta)/den
        ordered={}
        for label,ratios in [('from_fixed_source',forward),('to_fixed_target',reverse)]:
            rec=[]
            for sign in (1,-1):
                signed=sign*ratios;signed[source]=-np.inf
                at=int(np.argmax(signed))
                rec.append(dict(sign=sign,other_grid_label=at,worst=float(signed[at]),
                                violating_labels=int(np.count_nonzero(signed>1.))))
            ordered[label]=rec
        return dict(fixed_source_label=source,marked_pair_diagnostics=ordered,raw_parameter=xc,material_angle=angles,position=p,normal=nu,
                    gaussian=kk,principal_curvatures=principal,area_density=area,
                    maximum_absolute_principal=float(np.max(np.abs(principal))),
                    ordered_ball_worst=witness,violations_by_sign=counts,
                    former_R924_pair_indices=[int(i),int(j),angle],former_pair_reserves=probes,
                    analytic_root_for_all_angles=False,complete_continuous_geometry=False)
    return book.unit('R931_ordered_normal_chords_and_curvatures_in_the_actual_transition',key,calculate)
