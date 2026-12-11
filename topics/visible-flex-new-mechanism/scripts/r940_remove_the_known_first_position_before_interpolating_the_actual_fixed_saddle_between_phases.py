"""Recover the preserved nonlinear saddle and interpolate only its finite-amplitude remainder."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import make_interp_spline

from r940_carry_a_two_dimensional_compact_curvature_source_through_a_real_cylindrical_rolling_port_with_nonzero_outgoing_height_and_slope import moments
from r940_continue_one_actual_rolling_saddle_metric_by_the_cartesian_gauss_equation_at_a_fixed_finite_amplitude import (ClosedCarrier, coordinate, derivative_in_frame, evaluate, load_single, rotating)


def acceleration(x,z,phi,kernel,derivative=False):
    co,si=np.cos(phi),np.sin(phi)
    w=kernel['w']; half=kernel['beta']/2; k=kernel['curvature']
    u=(co*x+si*z)/w; v=(-si*x+co*z)/w
    A4,_=moments(u,v,4); A3,B3=moments(u,v,3)
    H=np.maximum(1-u*u-v*v,0.)
    hx=-8*w*u*B3; hy=w*A4
    gx=half*(hx*si**2+2*hy*si*co); gy=-half*hy*si**2
    values=np.stack((co*gx-si*gy,si*gx+co*gy,half*H**4/k),axis=-1)
    if not derivative:
        return values
    _,B2=moments(u,v,2)
    hxx=-8*B3+48*u*u*B2; hxy=-8*u*A3; hyy=H**4
    vx=half*((co*hxx-si*hxy)*si**2+2*(co*hxy-si*hyy)*si*co)
    vy=-half*(co*hxy-si*hyy)*si**2
    dxH=-8*x*H**3/w**2
    return values,np.stack((co*vx-si*vy,si*vx+co*vy,half*dxH/k),axis=-1)


def stored_first(x,z,phi,kernel):
    # Same four-stage integration on the old grid, differentiated only at amplitude zero.
    nc=2*(len(z)-1); hh=(z[-1]-z[0])/nc
    zh=np.linspace(z[0],z[-1],2*nc+1)
    a=acceleration(x[None,:],zh[:,None],phi,kernel)
    dv=np.zeros((len(x),3));v=dv.copy(); seq=[v.copy()]
    for j in range(nc):
        v+=hh*dv+hh*hh*(a[2*j]+2*a[2*j+1])/6
        dv+=hh*(a[2*j]+4*a[2*j+1]+a[2*j+2])/6
        if j%2:seq.append(v.copy())
    return np.stack(seq,axis=1)


def actual_first(x,z,phi,kernel,order):
    # The source circle and the inherited outgoing vertical rays provide all branch crossings.
    co,si=np.cos(phi),np.sin(phi); w=kernel['w']; hi=np.maximum(z,-.03)
    root=np.sqrt(np.maximum(w*w-x*x,0))
    cuts=[np.full_like(z,-.03),hi,-root,root]
    if si>1.e-13:
        cuts.extend([(-w-co*x)/si,(w-co*x)/si])
    cuts=np.sort(np.clip(cuts,-.03,hi),axis=0)
    g,gw=np.polynomial.legendre.leggauss(order)
    res=[np.zeros((len(x),3)) for _ in range(3)]
    for low,high in zip(cuts[:-1],cuts[1:]):
        keep=high>low+1e-17
        if not np.any(keep):continue
        width=(high[keep]-low[keep])/2
        vv=low[keep,None]+width[:,None]*(1+g)
        A,D=acceleration(x[keep,None],vv,phi,kernel,True)
        wt=width[:,None]*gw; first=(hi[keep,None]-vv)*wt
        res[0][keep]+=np.einsum('ij,ijk->ik',first,A)
        res[1][keep]+=np.einsum('ij,ijk->ik',first,D)
        res[2][keep]+=np.einsum('ij,ijk->ik',wt,A)
    return res


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());prev=json.loads(Path(sys.argv[2]).read_text())
    weights=json.loads(Path(sys.argv[3]).read_text())['waists'];pg=load_single(sys.argv[4])
    data=np.load(Path(sys.argv[5])/'actual-open-port-world-in-the-rolling-frame.npz')
    x,z,ang=data['x'],data['z'],data['phi'];rest=data['field']
    assert (len(x),len(z),len(ang))==(960,161,33)
    kernel=dict(w=prev['source_radius'],beta=prev['amplitude'],center=np.array(prev['center']),curvature=.9995)
    for j,p in enumerate(ang):
        rest[j]-=stored_first(x,z,p,kernel)
    c=ClosedCarrier(weights[pg['waist']],pg)
    poly=np.array(pg['material_vertices_ccw']);j=pg['bour_side_index'];edge=poly[(j+1)%len(poly)]-poly[j]
    hn=np.array([edge[1],-edge[0]])/np.linalg.norm(edge)
    l,r,b,t=prev['rectangle'];X,Y=np.meshgrid(np.linspace(l,r,39),np.linspace(b,t,83))
    rng=np.random.default_rng(197705);fixed=np.vstack((np.column_stack((X.ravel(),Y.ravel())),rng.uniform((l,b),(r,t),(1600,2))))
    tested=np.unique(np.r_[ang,.5*(ang[:-1]+ang[1:]),.86*np.array([.0713,.3471,.6343,.9864])])
    rows=[];samples=[]
    for stride,degree in cfg['phase_rules']:
        indices=np.arange(0,len(ang),stride)
        wts=make_interp_spline(ang[indices],np.eye(len(indices)),k=degree)(tested)
        record=dict(phase_nodes=len(indices),degree=degree,maximum=0.,node_max=0.,quadrature=0.,outlets=[])
        for p,basisw in zip(tested,wts):
            basis=rotating(p)
            m=np.vstack((fixed,kernel['center']+.045*basis[1]))
            q=(m-kernel['center'])@basis.T
            rel=np.tensordot(basisw,rest[indices],axes=1)
            pos,der,_=evaluate(m,p,x,z,rel,kernel,c,hn)
            world,fr,_=coordinate(c,m@basis.T)
            orders=[cfg['main_order']]
            if len(rows)==len(cfg['phase_rules'])-1:orders.append(cfg['check_order'])
            prior=None
            for order in orders:
                V,Vx,Vz=actual_first(q[:,0],q[:,1],p,kernel,order)
                dV=fr@np.stack((derivative_in_frame(V,Vx,kernel['curvature']),Vz),axis=-1)@basis
                if prior is not None:record['quadrature']=max(record['quadrature'],float(abs(dV-prior).max()))
                prior=dV
            pos=pos+(fr@V[:,:,None])[:,:,0]
            der=der+dV
            mat=(m-kernel['center'])/kernel['w'];_,mom=moments(mat[:,0],mat[:,1],4)
            a=1+(kernel['beta']*kernel['w']**2/2)*mom
            normalised=der.copy();normalised[:,:,0]/=a[:,None]
            err=abs(np.linalg.eigvalsh(normalised.transpose(0,2,1)@normalised-np.eye(2))).max(axis=1)
            i=int(err.argmax());val=float(err[i])
            if val>record['maximum']:record.update(maximum=val,worst=[float(p)]+m[i].tolist())
            if min(abs(ang[indices]-p))<1e-12:record['node_max']=max(val,record['node_max'])
            record['outlets'].append([float(p),pos[-1].tolist(),der[-1].tolist()])
            if len(rows)==len(cfg['phase_rules'])-1:
                samples.append((p,m[::233],pos[::233],der[::233],err[::233]))
        rows.append(record)
        print('REMAINDER',json.dumps({k:v for k,v in record.items() if k!='outlets'}),flush=True)
    out=Path(sys.argv[6]);out.mkdir(exist_ok=True,parents=True)
    (out/'fixed-data-nonlinear-residual-phase-interpolation.json').write_text(json.dumps(rows))
    np.savez_compressed(out/'actual-off-node-open-port-world-and-derivatives.npz',phi=[v[0] for v in samples],
        material=[v[1] for v in samples],position=[v[2] for v in samples],derivatives=[v[3] for v in samples],error=[v[4] for v in samples])
if __name__=='__main__':main()
