"""An exact moulding-surface continuation of eight finite lower mouth bends."""
from fractions import Fraction as Q
from pathlib import Path
import argparse
import hashlib
import json
import time

import numpy as np
from r940_move_eight_independent_rectangular_bends_at_a_nonconvex_inner_edge_of_the_actual_thin_planar_lid import Tongues


def smooth(t):
    v=np.clip(t,0.,1.)
    return v**3*(10-15*v+6*v**2), 30*v**2*(1-v)**2, 60*v*(1-v)*(1-2*v)


def bump(t):
    v,d,dd=np.zeros_like(t),np.zeros_like(t),np.zeros_like(t)
    inside=np.abs(t)<1.
    t=t[inside]
    g=1.-t*t
    h=np.exp(-t*t/g)
    p=-2*t/g**2
    v[inside]=h;d[inside]=h*p;dd[inside]=h*(p*p-2/g**2-8*t*t/g**3)
    return v,d,dd


def window(x,start,rise,fall,stop):
    a,ap,app=smooth((x-start)/rise)
    b,bp,bpp=smooth((stop-x)/fall)
    return (a*b,ap*b/rise-a*bp/fall,
            app*b/rise**2-2*ap*bp/(rise*fall)+a*bpp/fall**2)


def compose(values,first,second,j):
    del values
    x,xs,xu,xss,xsu,xuu=j
    return np.array([first*xs,first*xu,first*xss+second*xs**2,
                     first*xsu+second*xs*xu,first*xuu+second*xu**2])


def mult(a,b):
    x,s,u,ss,su,uu=a;y,t,v,tt,tv,vv=b
    return np.array([x*y,s*y+x*t,u*y+x*v,ss*y+2*s*t+x*tt,
                     su*y+s*v+u*t+x*tv,uu*y+2*u*v+x*vv])


class ReceivingBands:
    def __init__(self,config):
        self.c=config
        self.old=Tongues(config)
        self.nodes,self.weights=np.polynomial.legendre.leggauss(config["gauss_order"])

    def profile(self,t,sigma,u):
        c=self.c
        shape=np.broadcast_shapes(np.shape(sigma),np.shape(u))
        sigma,u=np.broadcast_arrays(sigma,u)
        sigma=np.asarray(sigma,dtype=float).reshape(-1)
        u=np.asarray(u,dtype=float).reshape(-1)
        rho,rp,rpp,j,d=self.old.edge(u)
        r=rho+sigma
        if np.any(sigma< -1e-13) or np.any(r>c["aperture"]+1e-13):
            raise ValueError("Outside the specified original material labels")
        co,si=np.cos(d),np.sin(d)
        z=np.zeros_like(r)
        x=np.array([r*co,co,rp*co-r*si,z,-si,(rpp-r)*co-2*rp*si])
        y=np.array([r*si,si,rp*si+r*co,z,co,(rpp-r)*si+2*rp*co])
        bay=(np.abs(d)<c["half_angle"]) & (x[0]<c["root"])
        t1=(x[0]-c["wing_center"])/c["wing_half"]
        bv,bd,bdd=bump(t1)
        bd=bd/c["wing_half"];bdd=bdd/c["wing_half"]**2
        wx=np.vstack([bv,compose(bv,bd,bdd,x)])
        h,dh,ddh=smooth((y[0]-c["material_shift_start"])/c["material_shift_width"])
        sh=c["material_shift_width"]
        wy=np.vstack([h,compose(h,dh/sh,ddh/sh**2,y)])
        yn=y+c["append_length"]*mult(wx,wy)*bay[None,:]
        direction=2*np.pi*j/c["count"]
        ex=np.column_stack([np.cos(direction),np.sin(direction),z])
        ey=np.column_stack([-np.sin(direction),np.cos(direction),z])
        ez=np.zeros_like(ex);ez[:,2]=1.
        alpha=c["control_min"]+(c["control_max"]-c["control_min"])*np.sin(
            .5*np.pi*t*(j+1)/c["count"])
        return shape,x,yn,ex,ey,ez,alpha,bay

    def field(self,t,sigma,u,include_material_frame=False):
        c=self.c
        shape,x,y,ex,ey,ez,alpha,bay=self.profile(t,sigma,u)
        l=c["root"]-x[0]
        s,ds,dds=window(l,0.,c["angle_rise"],
                         c["angle_stop"]-c["angle_fall_start"],c["angle_stop"])
        s=s*bay;ds=ds*bay;dds=dds*bay
        theta=alpha*s
        tx=np.cos(theta)[:,None]*ex-np.sin(theta)[:,None]*ez
        normal=np.sin(theta)[:,None]*ex+np.cos(theta)[:,None]*ez
        xc=x[0].copy();zc=np.zeros_like(xc)
        controls=[0.,c["angle_rise"],c["angle_fall_start"],c["angle_stop"]]
        for lo,hi in zip(controls[:-1],controls[1:]):
            use=bay & (l>lo)
            ext=(np.minimum(hi,l[use])-lo)/2
            v=lo+ext[:,None]*(1+self.nodes)
            win=window(v,0.,controls[1],controls[3]-controls[2],controls[3])[0]
            a=alpha[use,None]*win
            xc[use]+=ext*((2*np.sin(a/2)**2)@self.weights)
            zc[use]+=ext*(np.sin(a)@self.weights)
        start,width,stop=c["normal_start"],c["normal_width"],c["normal_stop"]
        amp=c["control_min"]*c["normal_height"]
        q,qp,qpp=window(y[0],start,width,width,stop)
        q*=amp*bay;qp*=amp*bay;qpp*=amp*bay
        py=y[0].copy()
        for lo,hi in zip([start,start+width,stop-width],[start+width,stop-width,stop]):
            use=bay & (y[0]>lo)
            ext=(np.minimum(hi,y[0,use])-lo)/2
            v=lo+ext[:,None]*(1+self.nodes)
            slope=amp*window(v,start,width,width,stop)[1]/alpha[use,None]
            py[use]-=ext*((slope**2/(1+np.sqrt(1-slope**2)))@self.weights)
        ratio=qp/alpha
        v=np.sqrt(1-ratio**2)
        A=1-ds*q
        if np.any(A<=0) or np.any(v<=0):
            raise ValueError("Lost positive metric coefficient")
        pos=xc[:,None]*ex+zc[:,None]*ez+py[:,None]*ey+(q/alpha)[:,None]*normal
        px=A[:,None]*tx;pycol=v[:,None]*ey+ratio[:,None]*normal
        pxx=(q*dds)[:,None]*tx+(A*alpha*ds)[:,None]*normal
        pxy=-(ds*qp)[:,None]*tx
        pyy=(-(ratio/v)*(qpp/alpha))[:,None]*ey+(qpp/alpha)[:,None]*normal
        def first(i):
            return px*x[i,:,None]+pycol*y[i,:,None]
        def second(i,j,k):
            return (first(k)+pxx*(x[i]*x[j])[:,None]+
                    pxy*(x[i]*y[j]+x[j]*y[i])[:,None]+pyy*(y[i]*y[j])[:,None])
        j=np.stack([pos,first(1),first(2),second(1,1,3),second(1,2,4),second(2,2,5)],axis=1)
        N=v[:,None]*normal-ratio[:,None]*ey
        k=np.column_stack((alpha*ds*v/A,qpp/(alpha*v)))
        K=ds*qpp/A
        material=np.stack((A[None,:]*x[1:3],y[1:3]),axis=1)
        g=np.einsum("ian,jan->nij",material,material)
        result=(j.reshape(shape+(6,3)),N.reshape(shape+(3,)),g.reshape(shape+(2,2)),
                k.reshape(shape+(2,)),K.reshape(shape))
        if include_material_frame:
            return result+(np.moveaxis(material,2,0).reshape(shape+(2,2)),)
        return result


def directed(c):
    get=lambda key:Q(str(c[key]))
    r,rs,ell=get("r"),get("roll"),get("top_radius")
    a,amax,h,w=get("control_min"),get("control_max"),get("normal_height"),get("normal_width")
    theta,ct=amax,1-amax**2/2
    k0=amax*Q(15,8)/get("angle_rise");kder=amax*6/get("angle_rise")**2
    sl=h*Q(15,8)/w;d2=h*6/w**2;vv=1-sl**2
    A=1-k0*h
    dx=h*theta/ct
    f1x=k0*dx/ct**2;f1y=sl/(vv*ct)
    mxx=(kder*dx+k0*(1-A)/A+3*k0**2*dx*theta/ct)/ct**3
    mxy=k0*sl*theta/(vv*A*ct**3)
    myy=d2/(vv**4*ct)+sl*theta*mxy/(vv*ct)
    assert mxx+2*mxy+myy<Q(".095")
    dh=h/ct
    cutoff=Q(15,8)/Q(".0033")
    fgrad=f1x+f1y+dh*cutoff
    fhess=mxx+2*mxy+myy+2*cutoff*(f1x+f1y)+dh*6/Q(".0033")**2
    # The new wing reaches Y=.074. Its cylindrical baseline must be uncut
    # throughout |Y|<=.075. The wider invisible fill ends by |Y|=.097.
    g0=Q(".00004")
    dx0=amax/ct
    cx=Q(15,8)/Q(".15")
    cy=Q(15,8)/Q(".022")
    base_xx=k0/ct**3+2*cx*dx0+g0*6/Q(".15")**2
    base_xy=(dx0+cx*g0)*cy
    base_yy=g0*6/Q(".022")**2
    bnorm=max(base_xx,base_yy)+base_xy
    assert bnorm<Q("1.22")
    totalheight=g0+dh
    totalgradient=dx0+g0*(cx+cy)+fgrad
    totalhessian=bnorm+fhess
    assert totalgradient<Q(".0063") and totalhessian<Q("1.61")<1/r
    support=Q("1.0197")
    assert Q("1.015")**2+Q(".097")**2<support**2<Q("1.020")**2
    assert Q("1.0175")**2+Q(".057")**2<support**2
    cut=ell-support-r*totalgradient
    core=totalheight+r*totalgradient**2/2
    assert cut>Q(".018") and cut**2>2*rs*core+core**2
    assert cut**2>2*r*totalheight+r**2*totalgradient**2
    assert (ell-support)**2>totalheight**2+2*r*totalheight
    # All actual lower normals are much closer to the upward normal than the
    # auxiliary cutoff graph. Their in-plane shift is absorbed by the old flat lid.
    eta=Q(".000041")+r*(theta+sl)**2/2
    diameter=get("old_diameter")+2*eta
    gap=get("old_cross_lower")-Q(".030041")-r*(theta+sl)
    assert diameter<Q("4.9930") and gap>Q(".0090")
    kval=Q(15,8)/get("angle_rise")
    qsecond=a*h*Q(45,8)/w**2
    minK=kval*qsecond/(1+kval*a*h)
    assert minK>Q(".041")
    return {k:str(v) for k,v in dict(max_graph_increment_hess=fhess,
            max_filled_hessian=totalhessian,minimum_clear_horizontal_displacement=cut,
            certified_opposite_Gauss_curvature=minK,diameter_upper=diameter,
            six_cross_lower=gap,initial_interior_vertical_cost=eta).items()}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("config",type=Path);parser.add_argument("out",type=Path)
    p=parser.parse_args();c=json.loads(p.config.read_text())
    p.out.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter(); obj=ReceivingBands(c); proof=directed(c)
    centers=2*np.pi*np.arange(8)/8
    u=np.unique(np.mod(np.r_[2*np.pi*np.arange(960)/960,
                    (centers[:,None]+np.linspace(-.041,.041,351)).ravel()],2*np.pi))
    rho=obj.old.edge(u)[0];fractions=np.array([0,.016,.034,.052,.07,.10,.2,.45,.80,1.])
    sig=fractions[:,None]*(c["aperture"]-rho)
    rows=[]
    for ii,t in enumerate(np.linspace(0.,1.,9)):
        j,N,g,k,K,M=obj.field(t,sig,u[None,:],include_material_frame=True)
        f=p.out/f"eight-signed-curvature-free-edges-and-interiors-{ii:02d}.npz"
        np.savez_compressed(f,u=u,sigma=sig,jets=j,normals=N,common_metric=g,
                            material_coframe=M,curvatures=k,Gauss=K,time=t)
        # Native labels at a thin bay can have a large shear. Undo the true
        # material coframe before squaring the singular values.
        tangent=np.linalg.solve(M,j[:,:,1:3,:])
        E=tangent@np.swapaxes(tangent,-1,-2)
        error=float(np.max(np.abs(np.linalg.eigvalsh(E)-1.)))
        if error>3e-10 or not np.all(np.isfinite(j)):
            raise AssertionError(("Gram and finite field coverage",error))
        row=dict(t=t,points=int(K.size),gram=error,Kmin=float(K.min()),
                 Kmax=float(K.max()),kmax=float(np.max(np.abs(k))),
                 sha256=hashlib.sha256(f.read_bytes()).hexdigest(),field=f.name)
        rows.append(row);print("CURVED_WINGS",json.dumps(row),flush=True)
    out=dict(bounds=proof,rows=rows,elapsed=time.perf_counter()-start,configuration=c)
    (p.out/"summary.json").write_text(json.dumps(out,indent=2))
    print("DIRECTED_WINGS",json.dumps(proof),flush=True)


if __name__=="__main__":
    main()
