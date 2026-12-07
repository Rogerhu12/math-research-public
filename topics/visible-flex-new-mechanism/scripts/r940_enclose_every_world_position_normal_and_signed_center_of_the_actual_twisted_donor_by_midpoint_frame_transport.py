"""Validated midpoint transport of all four signed native sectors and cellwise normal-center interpolation bounds."""
import json
import sys
import time
from pathlib import Path
import numpy as np
from flint import arb,acb,ctx
from r940_enclose_the_exact_nonreal_donor_radial_flow_and_its_sixty_four_physical_boundary_marks_against_all_spatial_rigid_motions import radial,kappa,hull,chull,csub,subset,rot
from r940_transport_the_large_mixed_type_disk_into_directed_world_coordinate_balls import frame,qmul,rounded,up

ctx.prec=144
one,zero=arb(1),arb(0)
R=arb(22)/25

def norm_upper(*v):
    # Exact upper endpoints avoid interval cancellation before taking a nonnegative square root.
    return sum((abs(x).upper()**2 for x in v),zero).sqrt().upper()

def tables(count,group):
    step=one/count;span=hull(zero,step);p0=group*step;t0=p0*p0;t=hull(zero,t0)
    zv=hull(arb(999)/1000,arb(1001)/1000)
    bv=acb(hull(arb(9999)/10000,arb(10001)/10000),hull(-arb(1)/10000,arb(1)/10000))
    for _ in range(5):
        w=1/(1-kappa*t).sqrt()
        dz=abs(bv)**2*w.real**2/abs(w)**2
        a=((1-kappa*t)*(1+t*zv)).sqrt()
        db=bv*(kappa-zv+kappa*t*zv)/(a*(1+a))
        nb=acb(1)+t*db
        if not subset(dz,zv) or not csub(nb,bv):break
        zv,bv=dz,nb
    w=1/(1-kappa*t).sqrt();dz=abs(bv)**2*w.real**2/abs(w)**2
    az=((1-kappa*t)*(1+t*zv)).sqrt()
    db=bv*(kappa-zv+kappa*t*zv)/(az*(1+az))
    if not subset(dz,zv) or not csub(acb(1)+t*db,bv):
        # Widen the locally iterated boxes before the last Picard inclusion.
        zv=hull(arb(999)/1000,arb(1001)/1000);bv=acb(hull(arb(9999)/10000,arb(10001)/10000),hull(-arb(1)/10000,arb(1)/10000))
        w=1/(1-kappa*t).sqrt();dz=abs(bv)**2*w.real**2/abs(w)**2
        az=((1-kappa*t)*(1+t*zv)).sqrt();db=bv*(kappa-zv+kappa*t*zv)/(az*(1+az))
        if not subset(dz,zv) or not csub(acb(1)+t*db,bv):raise ArithmeticError("polar enclosure")
    Z=1+t0*dz;b=acb(1)+t0*db
    v=1/(1+t*zv).sqrt()
    first=(v,bv*v,bv*w*v)
    pieces=[dict(start=0,end=group,first=first,vlo=one,vhi=1/Z.sqrt())]
    # Supremum bounds ordered as |AP|,|Au|,|APP|,|Auu|; they hold for both X ± R N.
    polP=hull(zero,p0);Bp=2*polP*abs(db);wp=abs(kappa)*p0*abs(w)**3
    HH=abs(bv)*abs(w-1/w)/2;B=HH+(HH*HH+dz).sqrt()
    A=lambda z:z.upper()
    lipP=A(v*(1+R*B));lipU=A(p0*(1+R*B))
    r1=A(v**3*p0*dz*(1+R*B)+v*R*norm_upper(Bp*abs(w)+abs(bv)*wp,Bp)+v*v*B*(1+R*B))
    r2=A(p0*((1+R*B)/v+2*R*norm_upper(bv,bv/w))+p0**2*B*(1+R*B))
    groups=[(lipP,lipU,r1,r2,B)]
    for i in range(group,4*count):
        p=arb(i)/count;P=hull(p,arb(i+1)/count);rr0=radial(p,Z,b)
        for pad in (2,4,8,16,32,64,128,256):
            zb=Z+hull(-pad*step,pad*step);bb=chull(b,pad*step)
            if not zb>0:continue
            rr=radial(P,zb,bb)
            if subset(Z+span*rr[0],zb) and csub(b+span*rr[1],bb):break
        else:raise ArithmeticError(("radial enclosure",i))
        for _ in range(2):
            zb=Z+span*rr[0];bb=b+span*rr[1];rr=radial(P,zb,bb)
        zp,bp,zpp,bpp,v,j1,j2,B,K=rr
        w=1/(1-kappa*P*P).sqrt();wp=kappa*P*w**3;wpp=kappa*w**3+3*kappa**2*P*P*w**5
        vp=-v**3*zp/2;vpp=3*v**5*zp**2/4-v**3*zpp/2
        a=bb*v;ap=bp*v+bb*vp;app=bpp*v+2*bp*vp+bb*vpp
        h=bb*w*v;hp=ap*w+a*wp;hpp=app*w+2*ap*wp+a*wpp
        om=norm_upper(a,h)
        om1=norm_upper(ap,hp)
        om2=norm_upper(app,hpp)
        vel2=abs(vpp)+2*abs(vp)*om+v*(om1+om*om)
        bp2=abs(bp*w+bb*wp)
        phys=(v*(1+R*B),P*(1+R*B),abs(vp)*(1+R*B)+v*R*norm_upper(bp2,bp)+v**2*B*(1+R*B),
              P*((1+R*B)/v+2*R*norm_upper(bb,bb/w))+P**2*B*(1+R*B),B)
        row=[A(q) for q in [om,om1,om2,vel2,*phys]]
        if i%group==0:
            start=i;vl=1/Z.sqrt();bounds=row
        else:bounds=[a.max(q) for a,q in zip(bounds,row)]
        if i%group==group//2:midpoint=(b/Z.sqrt(),b/((1-kappa*p*p).sqrt()*Z.sqrt()))
        Znew=Z+step*rr0[0]+step**2*zpp/2
        bnew=b+step*rr0[1]+step**2*bpp/2
        Z,b=Znew,bnew
        if (i+1)%group==0:
            pieces.append(dict(start=start,end=i+1,vlo=vl,vhi=1/Z.sqrt(),middle=midpoint,bounds=bounds[:4]))
            groups.append(tuple(bounds[4:]))
    return pieces,groups

def transport(pieces,count,idx,Nu,rad_n):
    u=2*arb(idx)*arb.pi()/Nu;sn=u.sin();cs=u.cos();si=(2*u).sin();co=(2*u).cos()
    q=(zero,zero,zero,one);x=(zero,zero,zero);ex=en=zero;rows=[]
    def ww(t):return (cs*t[0]-sn*t[1],sn*t[0]+cs*t[1],t[2])
    def emit():
        T,N=frame(q)
        rows.append([*[rounded(v) for a in (x,N,T) for v in ww(a)],up(ex)+2,up(en)+2])
    emit()
    for b in pieces:
        dt=arb(b["end"]-b["start"])/count
        if "first" in b:_,a,h=b["first"]
        else:a,h=b["middle"]
        gx=a.real*si+a.imag*co;gy=h.real*co-h.imag*si
        mx,my=gx.mid(),gy.mid();dg=(abs(gx-mx)+abs(gy-my)).upper()
        om=norm_upper(mx,my);cay=(dt*om)**3/48
        if "first" in b:
            de=dt*dg+cay
        else:
            B,B1,B2,V2=b["bounds"]
            de=dt*dg+dt**3*B2/24+dt**2*B.max(om)*(dg+dt*B1/2)+cay
        e1=en+de.upper()
        g1=dt*mx/4;g2=dt*my/4;ss=g1*g1+g2*g2
        q1=qmul(q,(2*g1/(1+ss),2*g2/(1+ss),zero,(1-ss)/(1+ss)))
        T,_=frame(q);T1,_=frame(q1)
        if "first" in b:
            v=b["first"][0];vm=v.mid()
            x=tuple(xx+dt*vm*tt for xx,tt in zip(x,T))
            ex+=dt*(abs(v-vm)+v*(en+dt*(om+dg))).upper()
        else:
            v0,v1=b["vlo"],b["vhi"];m0,m1=v0.mid(),v1.mid()
            x=tuple(xx+dt*(m0*t0+m1*t1)/2 for xx,t0,t1 in zip(x,T,T1))
            ex+=(dt*(abs(v0-m0)+abs(v1-m1)+v0*en+v1*e1)/2+dt**3*V2/12).upper()
        q=q1;en=e1
        if b["end"]%(4*count//(rad_n-1))==0:emit()
    return rows

def main(cfg,out):
    t0=time.perf_counter()
    count,group,nu,rad_n=[cfg[k] for k in ("count","group","nu","radial_n")]
    pieces,groups=tables(count,group)
    if 4*count%(rad_n-1) or nu%4 or group%2 or 4*count//(rad_n-1)%group:raise ValueError("nested grids")
    local=4*count//(rad_n-1)//group
    hp=arb(4)/(rad_n-1);hu=2*arb.pi()/nu
    bounds=[];maxe=maxv=zero
    for j in range(rad_n-1):
        rows=groups[j*local:(j+1)*local]
        sup=tuple(rows[0][k] for k in range(5))
        for row in rows[1:]:sup=tuple(x.max(y) for x,y in zip(sup,row))
        lp,lu,pp,uu,B=sup
        e=(hp*hp*pp+hu*hu*uu)/8;var=(hp*hp*lp*lp+hu*hu*lu*lu)/4
        if not all(np.isfinite(float(z.upper())) for z in (*sup,e,var)):
            raise ArithmeticError(("nonfinite interpolation cell",j,[str(z) for z in (*sup,e,var)]))
        bounds.append([up(z) for z in (*sup,e,var)])
        maxe=maxe.max(e);maxv=maxv.max(var)
    rows=np.asarray([transport(pieces,count,i,nu,rad_n) for i in range(nu//4)],dtype=np.int64)
    ux=np.arange(nu//4)
    X=rows[:,:,:3].transpose(1,0,2);N=rows[:,:,3:6].transpose(1,0,2);T=rows[:,:,6:9].transpose(1,0,2)
    def quarters(a,normal):
        result=[]
        for j in range(4):
            x,y,z=a[...,0],a[...,1],a[...,2]
            b=((x,y,z),(-y,x,-z),(-x,-y,z),(y,-x,-z))[j]
            result.append(np.stack(b,axis=-1)*((-1)**j if normal else 1))
        return np.concatenate(result,axis=1)
    ee=np.tile(rows[:,:,9:].transpose(1,0,2),(1,4,1))
    Aerr=ee[...,0]+(22*ee[...,1]+24)//25
    peak=[int(c) for c in ee.reshape(-1,2).max(axis=0)]
    result=dict(radial_n=rad_n,nu=nu,count=count,group=group,raw_position_normal_error=peak,
                center_error_1e8=int(Aerr.max()),interpolation_error_1e8=up(maxe),conditional_variance_1e8=up(maxv),
                maximum_curvature_1e8=max(r[4] for r in bounds),seconds=time.perf_counter()-t0,
                scope="Whole continuous native disk and its signed centers. This is separate from the nonradial shoulder and global zero-set reach.")
    np.savez_compressed(out/"directed-native-entire-disk-and-both-normal-centers.npz",X=quarters(X,False),N=quarters(N,True),T=quarters(T,False),
        eX_N=ee,cell_derivative_upper=np.asarray(bounds,dtype=np.int64),scale=10**8,nu=nu,radial_n=rad_n)
    (out/"summary.json").write_text(json.dumps(result,indent=2))
    print("DIRECTED_ALL_NATIVE_CENTER_CELLS",json.dumps(result),flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
