"""Change the physical support along the entire parabolic rim by its measured second meridional curvature trace."""
import json
import sys
import hashlib
from pathlib import Path
import numpy as np
from r940_fill_the_actual_chiral_gauss_domain_from_its_moving_spherical_contact_point_and_an_ordered_material_chart import (
    ContactSupport,TAU,PI,dot,lift,cutoff,sphere,geometry,collar,material,arclength_price,harmonic_price)

def boundary_trace(S,u):
    x,T,n,V,az,ev,kj,qj,C=S.curve(u)
    ns=n[1];speed=np.linalg.norm(ns,axis=1);tau=ns/speed[:,None];nu=np.cross(n[0],tau)
    curvature=2*dot(n[2],nu)/speed**2
    k=kj[0,:,0];q=qj[0,:,0];ka=kj[1,:,0]/speed;qa=qj[1,:,0]/speed
    M=1+q*q;r=1/(k*M);b=-q*r
    ra=-r*(ka/k+2*q*qa/M);ba=-qa*r-q*ra
    A=np.sqrt(k/(2*S.Kprime))*M**.75;Aa=A*(.5*ka/k+1.5*q*qa/M)
    Y,Yp,Ypp=S.centers(u);den=-dot(Ypp,n[0])
    d=S.r0+dot(Yp,nu)**2/den
    vn=dot(V[0],nu);vt=dot(V[0],tau);U=r*vn-b*vt
    v=U/(2*r*A);p=2*A*vt/U;H=1/(r*A);Ha=-H*(ra/r+Aa/A)
    r1=-2*A*curvature;b1=2*Aa;D0=r*d+r1*A-b*b
    s1=2*(D0+p*(ra*A+r*Aa))/U-2*r*A*(r1*vn-b1*vt+p*(ra*vn-ba*vt-curvature*(r*vt+b*vn)))/U**2
    K2=v*v*(p*Ha-D0*H*H)-H*v**3*s1/2
    gain=3*v*v/(r*A*A)
    ph=np.unwrap(np.arctan2(n[0,:,1],n[0,:,0]));slope=speed/(az[0,:,0]*np.sqrt(1-n[0,:,2]**2))
    return dict(phi=ph,gauss_speed=speed,physical_speed=np.linalg.norm(x[1],axis=1),slope=slope,
        second_curvature=K2,gain=gain,first_curvature=H*v,curvature=curvature,den=den,
        tangent_radius=r,conormal_radius=d,spherical_c3=4*A/3)

def physical_layer(S,b,y,plateau):
    C,Cp,Cpp=b["C"];bp=b["bp"];bpp=b["bpp"];ph=b["azimuth_for_clock"]
    z=(plateau/C)**2 if plateau else np.full_like(y,S.delta)
    P=np.full_like(y,plateau) if plateau else C*np.sqrt(z)
    u=np.sqrt(y/z);m=u/np.sqrt(1+u*u);H=u*np.sqrt(1+u*u)-np.arcsinh(u)
    D=m-np.arcsinh(u);tiny=u<.055;v2=u[tiny]**2
    H[tiny]=u[tiny]**3*(2/3+v2*(-1/5+v2*(3/28+v2*(-5/72+35*v2/704))))
    D[tiny]=u[tiny]**3*(-1/3+v2*(3/10+v2*(-15/56+v2*35/144)))
    f=1.5*P*z*H;fy=1.5*P*m;fyy=np.zeros_like(y);pos=y>0
    fyy[pos]=.75*P[pos]*z[pos]/(np.sqrt(y[pos])*(y[pos]+z[pos])**1.5)
    if plateau:
        zp=-2*z*Cp/C;zpp=z*(6*(Cp/C)**2-2*Cpp/C)
        fz=1.5*P*D;fz2=.75*P/z*m**3
        fp=fz*zp;fpp=fz*zpp+fz2*zp*zp;fpy=-.75*P*m/(y+z)*zp
    else:fp=f*Cp/C;fpp=f*Cpp/C;fpy=fy*Cp/C
    w,w1,w2=cutoff(y,S.width);h=w*f;hy=w1*f+w*fy;hyy=w2*f+2*w1*fy+w*fyy
    hu=w*fp-bp*hy;hyu=w1*fp+w*fpy-bp*hyy;huu=w*fpp-2*bp*(w1*fp+w*fpy)+bp*bp*hyy-bpp*hy
    lat=b["b"]+y;co=np.cos(lat);tv=np.tan(lat);n,ev,ep=sphere(ph,lat)
    return h[:,None]*n+hy[:,None]*ev+(hu/co)[:,None]*ep,np.stack((h+hyy,(hyu+tv*hu)/co,h+huu/co**2-tv*hy),axis=1)

class Corrected(ContactSupport):
    def set_variation(self,edge,target,width,fraction):
        self.width4=width;self.fraction=fraction
        self.coeff=lift(edge["phi"],(edge["second_curvature"]-target)/(edge["gain"]*edge["slope"]**2))
    def world(self,phi,y,bdy=None,regular=False):
        b=bdy if bdy is not None else self.boundary(phi)
        X,n,R,ev,ep=super().world(phi,y,b,regular=True)
        if not regular:
            dx,dR=physical_layer(self,b,y,self.plateau);X+=dx;R+=dR
        if not hasattr(self,"coeff") or self.fraction==0:return X,n,R,ev,ep
        C,Cp,Cpp=(self.fraction*self.coeff(phi,j) for j in range(3))
        h,hp,hpp=cutoff(y,self.width4);v=b["b"]+y;cv=np.cos(v);tv=np.tan(v);bp=b["bp"];bpp=b["bpp"]
        f=y*y*h;fp=2*y*h+y*y*hp;fpp=2*h+4*y*hp+y*y*hpp
        g=C*f;gy=C*fp;gu=Cp*f-bp*gy;guu=Cpp*f-2*bp*Cp*fp+bp**2*C*fpp-bpp*gy
        X+=g[:,None]*n+gy[:,None]*ev+(gu/cv)[:,None]*ep
        R[:,0]+=g+C*fpp;R[:,1]+=(Cp*fp-bp*C*fpp+tv*gu)/cv;R[:,2]+=g+guu/cv**2-tv*gy
        return X,n,R,ev,ep

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());p=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    src=[next(p.rglob(n)) for n in ("actual-chiral-parabolic-port-for-the-positive-disk.npz",
        "actual-complete-spherical-support-cap-and-parabolic-boundary.npz")]
    ids=[hashlib.sha256(f.read_bytes()).hexdigest() for f in src];assert ids[0].startswith("924e27")
    port,old=map(np.load,src);S=Corrected(port,old,cfg);S.plateau=0.;u=np.arange(cfg["clock_nodes"])*TAU/cfg["clock_nodes"]
    edge=boundary_trace(S,u);w=edge["physical_speed"];K2=edge["second_curvature"]
    target=float(np.average(K2,weights=w))
    entry={k:[float(np.min(v)),float(np.max(v))] for k,v in edge.items()};print(json.dumps(dict(edge=entry,target=target)),flush=True)
    # The radius cutoff has a finite angular trace at order t²; every fraction is a true support position.
    coarse=(np.arange(137)+.283)*TAU/137;ind=boundary_trace(S,coarse);b=S.boundary(coarse)
    ss=np.r_[0.,np.geomspace(1.e-18,.04,65),np.linspace(.041,.99,36)]
    # Cache the original complete support at each true normal; all candidates below change a linear physical support.
    baseline=[]
    for t in ss:
        y=(PI/2-b["b"])*t;X,n,R,ev,ep=ContactSupport.world(S,coarse,y,b,regular=True)
        baseline.append((y,X,n,R,ev,ep))
    trials=[];best=None
    for plateau in cfg["plateaux"]:
      bases=[]
      S.plateau=plateau
      for y,X,n,R,ev,ep in baseline:
        dx,dR=physical_layer(S,b,y,plateau);bases.append((y,X+dx,n,R+dR,ev,ep))
      for width in cfg["widths"]:
        for fct in cfg["fractions"]:
            S.set_variation(edge,target,width,fct);rmin=1e80;Dmax=0.;su=1e80
            for y,X,n,R,ev,ep in bases:
                C,Cp,Cpp=(fct*S.coeff(coarse,j) for j in range(3))
                a,ap,app=cutoff(y,width);v=b["b"]+y;cv=np.cos(v);tv=np.tan(v);bp=b["bp"]
                f=y*y*a;fp=2*y*a+y*y*ap;fpp=2*a+4*y*ap+y*y*app
                h=C*f;hy=C*fp;hu=Cp*f-bp*hy;huu=Cpp*f-2*bp*Cp*fp+bp**2*C*fpp-b["bpp"]*hy
                xx=X+h[:,None]*n+hy[:,None]*ev+(hu/cv)[:,None]*ep
                rr=R+np.stack((h+C*fpp,(Cp*fp-bp*C*fpp+tv*hu)/cv,h+huu/cv**2-tv*hy),axis=1)
                if y.max()>0:
                    rmin=min(rmin,np.linalg.eigvalsh(np.stack((rr[:,[0,1]],rr[:,[1,2]]),axis=1))[:,0].min())
                Dmax=max(Dmax,2*np.linalg.norm(xx,axis=1).max());su=min(su,np.sum(n*(xx-.284*n)*[1,1,.01],axis=1).min())
            predicted=ind["second_curvature"]-fct*ind["gain"]*S.coeff(ind["phi"])*ind["slope"]**2
            maximum=float(abs(predicted-target).max());geoDef=max(0.,.282701-rmin,Dmax-2.827005,-su)
            rec=dict(saturation=plateau,width=width,fraction=fct,rmin=float(rmin),D=float(Dmax),support=float(su),max_K2_deviation=maximum)
            trials.append(rec);key=(geoDef,maximum,-plateau,-width)
            if best is None or key<best[0]:best=key,rec
    chosen=best[1];S.plateau=chosen["saturation"];S.set_variation(edge,target,chosen["width"],chosen["fraction"])
    print(json.dumps(dict(chosen=chosen,original_error=float(abs(ind["second_curvature"]-target).max()),trials=trials)),flush=True)
    (out/"all-physical-second-curvature-variations.json").write_text(json.dumps(dict(inputs=ids,trace=entry,target=target,trials=trials,chosen=chosen),indent=2))
    nr,nn,shift=cfg["audit_grid"];au=(np.arange(nn)+shift)*TAU/nn
    independent=geometry(S,au,nr)
    from r940_register_the_same_positive_chiral_support_cap_by_spatial_rays_from_its_rolling_center import RayClock,evaluate
    if chosen["fraction"]==0 and chosen["saturation"]==0:
        print("No changed support selected. The existing spatial-clock price remains attached to the identical world.",flush=True)
        return
    price,mem=evaluate(S,RayClock(S,cfg),cfg)
    print(json.dumps(dict(independent=independent,material=price)),flush=True)
    (out/"complete-chosen-curvature-corrected-support-cap.json").write_text(json.dumps(dict(chosen=chosen,independent=independent,material=price),indent=2))
    np.savez_compressed(out/"true-chiral-parabolic-support-with-a-corrected-second-curvature-trace.npz",physical_u=u,normal_parameters=edge["phi"],
        coefficients=S.coeff.c,knots=S.coeff.t,target_second_coefficient=target,chosen=json.dumps(chosen),**mem)
if __name__=="__main__":main()
