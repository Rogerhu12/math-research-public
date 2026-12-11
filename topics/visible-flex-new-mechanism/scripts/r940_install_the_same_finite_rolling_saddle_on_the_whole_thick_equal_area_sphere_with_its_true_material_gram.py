"""A finite cylindrical graft of constant area, with the actual local pullback and a global two-distance tube bound."""
import json
import sys
from pathlib import Path

import numpy as np
from flint import arb, ctx
from r940_remove_the_known_first_position_before_interpolating_the_actual_fixed_saddle_between_phases import actual_first
from r940_carry_a_two_dimensional_compact_curvature_source_through_a_real_cylindrical_rolling_port_with_nonzero_outgoing_height_and_slope import moments
from r940_enclose_the_single_rotating_saddle_and_its_gated_connected_material_sector import ar, norm, load_single, Boundary, Directed
from r940_evaluate_the_explicit_convex_parallel_body_behind_two_separately_moving_planar_rim_arcs import ClosedCarrier
from r940_move_the_entire_free_material_sphere_by_a_positive_flow_and_carry_the_physical_offsets import coordinate, rotating


def directed(cfg, old, front, ws, pg):
    ctx.prec=192
    w=ar(old['source_radius']);b=ar(old['amplitude']);k=ar('.9995')
    c=list(map(ar,old['center']));rho=ar('.8848482082');diam=ar('8.840002421')
    edge=10;poly=[[ar(x)*ar('1.0001') for x in y] for y in front['convex_vertices']]
    tangent=[poly[edge+1][i]-poly[edge][i] for i in range(2)]
    n=[tangent[1]/norm(tangent),-tangent[0]/norm(tangent)]
    outside=sum(n[i]*(c[i]-poly[edge][i]) for i in range(2))-w
    assert outside>ar('.056') and n[0]>0 and n[1]>0
    lo,hi=map(ar,cfg['outgoing_taper'])
    d=Directed(Boundary(ws[pg['waist']],pg).waist)
    mn=arb(100);mx=arb(-100)
    for j in range(256):
        ph=ar('.86')*(arb(j)+arb('.5', '.5'))/256
        s=c[0]*ph.cos()-c[1]*ph.sin()
        mn=min(mn,(s-w).lower());mx=max(mx,(s+w).upper())
        assert n[0]*ph.sin()+n[1]*ph.cos()>ar('.58')
    assert mn> -d.l+8*d.w+ar('.00001') and mx< -d.l+17*d.w-ar('.00001')
    assert norm([w,hi])<ar('.16')
    left,right,bottom,top=map(ar,old['rectangle'])
    zmax=norm([max(abs(left-c[0]),abs(right-c[0])),top-c[1]])
    # Birth disk. All directional estimates are for the actual integrated source.
    A=arb(256)/315
    Ap=9*A/arb(8).sqrt()*(arb(7)/8)**(arb(7)/2)
    C=ar(8)*arb(32)/35+ar(48)*(arb(16)/15)*(arb(2)/7)*(arb(5)/7)**(arb(5)/2)
    lam=b/(2*k)
    displacement=lam*4*w*w
    slope=lam*norm([2*w*Ap,2*w])
    hessian=lam*(2*C+2*Ap+1)
    # For z >= w the first moment about the transverse center vanishes exactly.
    for j in range(1536):
        t=(arb(j)+arb('.5','.5'))/1536;z=lo+(hi-lo)*t
        h=1-t**3*(10+t*(-15+6*t))
        hp=-30*t*t*(1-t)**2/(hi-lo)
        hpp=-60*t*(1-t)*(1-2*t)/(hi-lo)**2
        zz=abs(z*h);z1=abs(h+z*hp);z2=abs(2*hp+z*hpp)
        displacement=max(displacement,(lam*w*A*zz).upper())
        slope=max(slope,(lam*norm([Ap*zz,w*A*z1])).upper())
        hessian=max(hessian,(lam*(9*A*zz/w+2*Ap*z1+w*A*z2)).upper())
    displacement=max(displacement,(lam*w*A*lo).upper())
    slope=max(slope,(lam*norm([Ap*lo,w*A])).upper())
    hessian=max(hessian,(lam*(9*A*lo/w+2*Ap)).upper())
    coeff=1+k*displacement
    kpatch=k*coeff+hessian+2*k*slope**2
    posbend=k-hessian-2*k*slope**2
    assert kpatch < 1/rho and posbend>ar('.85')
    cut=ar(cfg['old_chord_cut'])
    lip=(coeff**2+slope**2).sqrt()
    oldlen=2*rho*(cut/(2*rho)).asin()
    assert lip*oldlen<arb.pi()*rho/2
    far=((1-2*displacement/cut)**2/(1/rho+2*slope/cut+4*displacement/cut**2)).lower()
    newD=(diam+2*displacement).upper()
    margin=(far-newD/10).lower()
    assert far<rho and margin>ar('.0002')
    # The first-order material tangential repair is installed as a genuine change of coordinates.
    # Its cutoff is identically one on the tested rectangle. The old moving annulus is disjoint.
    rad=ar('.16');M=2*w*(rad+w);DU=M+arb.pi()*w*w/10;U=2*rad*DU
    delta=b*U
    assert zmax+delta<lo
    M2=2*w*(rad+delta+w)
    fg=norm([Ap*(rad+delta+w),2*w])/(2*k)
    f=M2/(2*k);J=1+b*DU
    error=b*b*(DU**2+2*k*fg*U+2*k*f*(2*DU+b*DU**2)+J**2*((k*f)**2+fg**2)+M**2/4)
    assert error<ar('.000001')
    # Detected separate support of original moving front; old front directions have slope <1.339e-9.
    original_annulus=2*ar('1.339e-9')+ar('1.339e-9')**2
    assert original_annulus<error
    # Six-millimeter transitions surround the rectangle and the center primitive stays in the disk.
    outer=ar('.20');DD=2*w*(outer+w)+arb.pi()*w*w/10;uu=2*outer*DD
    chartlip=b*(DD+uu*2*ar('1.875')/ar('.006'))
    assert chartlip<ar('.02')
    return {k:str(v) for k,v in dict(whole_reach_lower=far,initial_diameter_upper=newD,strict_margin=margin,
        local_gram_upper=error.upper(),incoming_front_gram_upper=original_annulus.upper(),slope=slope.upper(),
        displacement=displacement.upper(),graph_hessian=hessian.upper(),patch_principal_upper=kpatch.upper(),
        transverse_positive_numerator=posbend.lower(),near_path_length=(lip*oldlen).upper(),
        near_allowance=(arb.pi()*rho/2).lower(),chart_lip=chartlip.upper(),front_separation=outside.lower(),
        cylinder_coordinate_lo=mn,cylinder_coordinate_hi=mx).items()}


def graph(x,z,kernel,taper):
    w=kernel['w']; k=kernel['curvature']; a=kernel['beta']/(2*k)
    u=x/w;v=z/w;A,B=moments(u,v,4);_,L=moments(u,v,3)
    ht=a*w*w*B; hx=-8*a*w*u*L; hz=a*w*A
    low,high=taper;t=np.clip((z-low)/(high-low),0,1)
    c=1-t**3*(10+t*(-15+6*t));cp=-30*t*t*(1-t)**2/(high-low)
    return ht*c,hx*c,hz*c+ht*cp


def move_actual_shell(X,phi,base,kernel,taper):
    # Applicable to any supplied actual point, including both old concave graphs and the free shell.
    anchor=kernel['center'][None,:]@rotating(phi).T
    C,B,k=coordinate(base,anchor); T,E,N=B[0].T;k=float(k[0])
    delta=X-C
    h=k*(delta@T);v=1+k*(delta@N)
    x=np.arctan2(h,v)/k;z=delta@E
    offset=(np.hypot(h,v)-1)/k
    amt=graph(x,z,kernel,taper)[0]*np.maximum(1-(offset/.04)**2,0)**4
    axis=np.sin(k*x)[:,None]*T+np.cos(k*x)[:,None]*N
    return X+amt[:,None]*axis


def main():
    cfg,old,front,ww=[json.loads(Path(t).read_text()) for t in sys.argv[1:5]]
    pg=load_single(sys.argv[5]);ws=ww['waists'];out=Path(sys.argv[6]);out.mkdir(exist_ok=True,parents=True)
    bounds=directed(cfg,old,front,ws,pg)
    print('CLOSED',json.dumps(bounds),flush=True)
    (out/'continuous-closed-sphere-geometry-and-local-gram.json').write_text(json.dumps(bounds,indent=2))
    c=ClosedCarrier(ws[pg['waist']],pg)
    kernel=dict(w=old['source_radius'],curvature=.9995,beta=old['amplitude'],center=np.array(old['center']))
    taper=cfg['outgoing_taper'];l,r,b,t=old['rectangle']
    xg,yg=np.meshgrid(np.linspace(l,r,37),np.linspace(b,t,73));m=np.stack((xg.ravel(),yg.ravel()),axis=1)
    hull=1.0001*np.asarray(front['convex_vertices'],dtype=float)
    edges=np.roll(hull,-1,axis=0)-hull
    hn=np.stack((edges[:,1],-edges[:,0]),axis=-1)/np.linalg.norm(edges,axis=1)[:,None]
    offsets=np.einsum('ij,ij->i',hn,hull)
    res=[]
    for p in np.linspace(0,.86,17):
        Q=rotating(p);q=(m-kernel['center'])@Q.T
        V,Dx,Dz=actual_first(q[:,0],q[:,1],p,kernel,24)
        shift=V[:,:2];P=m@Q.T+shift
        F,fr,k=coordinate(c,P)
        assert np.max(abs(k-.9995))<1e-9
        h,hx,hz=graph(q[:,0]+shift[:,0],q[:,1]+shift[:,1],kernel,taper)
        material=P@Q
        a0=1.e4*(material@hn.T-offsets)
        large=a0.max(axis=1);probs=np.exp(a0-large[:,None]);tot=probs.sum(axis=1)
        eta=(large+np.log(tot))*1.e-4+1.e-5*(material**2).sum(axis=1)
        de=(probs/tot[:,None])@hn+2.e-5*material
        t0=np.clip((eta-.00060)/.00070,0,1);f0=4*t0*(1-t0)
        oldh=-(2.**-45)*f0**8
        oldgrad=(-(2.**-45)*32*f0**7*(1-2*t0)/.00070)[:,None]*(de@Q.T)
        F0=F+oldh[:,None]*fr[:,:,2]
        Y=F0+h[:,None]*fr[:,:,2]
        assert abs(Y-move_actual_shell(F0,p,c,kernel,taper)).max()<4e-12
        h=h+oldh;hx=hx+oldgrad[:,0];hz=hz+oldgrad[:,1]
        jac=np.stack((Dx[:,:2],Dz[:,:2]),axis=-1)+np.eye(2)
        G=np.zeros((len(m),3,2));G[:,0,0]=1+k*h;G[:,1,1]=1;G[:,2,0]=hx;G[:,2,1]=hz
        der=fr@G@jac@Q
        u,v=((m-kernel['center'])/kernel['w']).T
        _,h0=moments(u,v,4);s=1+kernel['beta']*kernel['w']**2*h0/2
        der0=der.copy();der0[:,:,0]/=s[:,None]
        err=abs(np.linalg.eigvalsh(der0.transpose(0,2,1)@der0-np.eye(2))).max()
        res.append((p,float(err),Y[::111],der[::111]))
    print('ACTUAL',len(m)*len(res),max(v[1] for v in res),flush=True)
    np.savez_compressed(out/'registered-physical-graft-and-spatial-derivatives.npz',phase=[a[0] for a in res],
        positions=[a[2] for a in res],derivatives=[a[3] for a in res],relative=[a[1] for a in res])
if __name__=='__main__':main()
