"""One complete raised radial core, vertical curtain and two actual normal fans.
The radial core curvature bound is analytic; the same four physical patches
receive all finite ordered balls, original core upper bounds and diameter tests.
The fan interfaces are C1 only until a separate C2 construction is supplied.
"""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
import r940_build_the_complete_inward_core_as_a_true_graph_and_round_its_actual_saddle_rim_before_fitting_the_whole_ball_conditions as base
ORIGINAL_FLOOR=base.floor_values
ORIGINAL_CANAL=base.canal
CACHE={}
def constants(c):
    key=tuple(c[k] for k in ("hole","roll","ramp","offset_radius","g"))
    if key not in CACHE:
        a,rs,tau,R,g=key;end=np.pi*rs/2+tau
        w,d,ang,k,kp=base.quarter(np.array([tau,end-tau]),rs,tau)
        ae=a-(w[0]-rs*np.sin(ang[0]));ze=2*g-(d[0]-rs*(1-np.cos(ang[0])))-rs
        CACHE[key]=(ae,ze,rs+R,a-w[0]-R*np.sin(ang[0]),a-w[1]-R*np.sin(ang[1]))
    return CACHE[key]
def fast_original_floor(rho,c):
    rho=np.asarray(rho);shape=rho.shape;x=rho.ravel();out=np.zeros((4,len(x)))
    ae,ze,S,outer,inner=constants(c);flat=x>=c["hole"];mid=(x>=inner)&(x<=outer);rest=~(flat|mid)
    out[0,flat]=2*c["g"]+c["offset_radius"]
    y=(ae-x[mid])/S;cc=np.sqrt(1-y*y)
    out[:,mid]=np.array([ze+S*cc,y/cc,-1/(S*cc**3),3*y/(S*S*cc**5)])
    if np.any(rest):out[:,rest]=np.array(ORIGINAL_FLOOR(x[rest],c))
    return tuple(v.reshape(shape) for v in out)
def step(x):
    v=np.clip(x,0,1);return (35*v**4-84*v**5+70*v**6-20*v**7,
       140*v**3*(1-v)**3,420*v*v*(1-v)**2*(1-2*v))
def integrand(x,c):
    ae,ze,S,outer,inner=constants(c);xx=np.asarray(x);y=np.maximum(0,(ae-xx)/S)
    ramp=(xx>outer)&(xx<c["hole"])
    if np.any(ramp):
        fp=fast_original_floor(xx[ramp],c)[1];y=np.array(y);y[ramp]=fp/np.sqrt(1+fp*fp)
    ss=step((xx-c["raise_start"])/c["raise_width"])[0]
    yy=y+c["raise_amount"]*ss
    if not np.all(yy<1):raise ArithmeticError("Raised slope reaches its vertical limit away from neck")
    return yy/np.sqrt(1-yy*yy)-y/np.sqrt(1-y*y)
def height_integral(rho,c,order=None):
    x=np.asarray(rho);shape=x.shape;x=x.ravel();out=np.zeros_like(x);order=order or c["integral_order"]
    nodes,weights=np.polynomial.legendre.leggauss(order)
    ae,ze,S,outer,inner=constants(c);b=c["raise_start"]
    breaks=sorted(set([b,outer,c["hole"],b+c["raise_width"],2.]))
    breaks=[v for v in breaks if v>=b]
    if np.max(x)>breaks[-1]:raise ValueError("Core height integration range exceeded")
    for lo,hi in zip(breaks[:-1],breaks[1:]):
        full=x>=hi;part=(x>lo)&~full
        if np.any(full):
            y=(lo+hi)/2+(hi-lo)*nodes/2
            out[full]+=(hi-lo)*np.sum(weights*integrand(y,c))/2
        if np.any(part):
            length=x[part]-lo;y=lo+length[:,None]*(nodes+1)/2
            out[part]+=length*np.sum(weights*integrand(y,c),axis=1)/2
    return out.reshape(shape)
def raised_values(rho,c):
    f,fp,fpp,fppp=fast_original_floor(rho,c);w=np.sqrt(1+fp*fp)
    y0=fp/w;yp0=fpp/w**3;ypp0=fppp/w**3-3*fp*fpp*fpp/w**5
    s,sp,spp=step((rho-c["raise_start"])/c["raise_width"]);a=c["raise_amount"];d=c["raise_width"]
    y=y0+a*s;yp=yp0+a*sp/d;ypp=ypp0+a*spp/(d*d);cc=np.sqrt(1-y*y)
    if not np.all(np.isfinite(cc)) or not np.all(cc>0):raise ArithmeticError("Nonfinite complete radial floor")
    return f+height_integral(rho,c),y/cc,yp/cc**3,ypp/cc**3+3*y*yp*yp/cc**5
def raised_j(x,c):return base.compose(x,lambda _:raised_values(x.a[0],c))
class FloorModel(base.CoreModel):
    def __init__(self,c,p,u,exponent=0,do_inverse=True):
        self.c=c.copy();self.p=p;self.u=u;self.nr=len(p);self.nu=len(u);self.exponent=0
        pp,uu=np.meshgrid(p,u,indexing="ij");self.labels=np.column_stack((pp.ravel(),uu.ravel()))
        pj=base.J.var(pp.ravel(),1);uj=base.J.var(uu.ravel(),2)
        A,self.planar_scale=base.amplitude_j(pj,c);B=pj**3/3*base.smooth((pj-c["core_neck"])/c["planar_ramp"])
        X=(pj+A)*base.cos(uj)-B*base.cos(3*uj);Y=(pj-A)*base.sin(uj)+B*base.sin(3*uj)
        rho=base.sqrt(X*X+Y*Y);Z=raised_j(rho,c)
        self.base=base.true_derivatives([X,Y,Z]);self.floor=fast_original_floor(rho.a[0],c)[0];self.nvar=0
        if do_inverse:self.top,self.inverse_error=base.invert_hard_core(self.base[0,:,:2],dict(c,angular_shift=float(u[0])),len(p),len(u))
        else:self.top,self.inverse_error=np.zeros_like(pp.ravel()),0.
        self.rim_index=(len(p)-1)*len(u)+np.arange(len(u))
    def core(self,z):return self.base.copy()
def derivative_u_j(x):
    o=np.zeros_like(x.a);o[0]=x.a[2];o[2]=2*x.a[5];o[5]=3*x.a[9];return base.J(o)
def wall_normal(c,u):
    uj=base.J.var(u,2);P,N=base.rim_j(uj,c);dx,dy=derivative_u_j(P[0]),derivative_u_j(P[1])
    speed=base.sqrt(dx*dx+dy*dy)
    return base.true_derivatives([dy/speed,-dx/speed,base.J.const(np.zeros_like(u))])[:6]
def fan(P,Nj,End,v,c):
    C,Cu,Cuu,Cuuu=P[0],P[2],P[5],P[9];N,Nu,Nuu=Nj[0],Nj[2],Nj[5]
    speed=np.linalg.norm(Cu,axis=1);sp=base.dot(Cu,Cuu)/speed
    spp=(base.dot(Cuu,Cuu)+base.dot(Cu,Cuuu)-sp*sp)/speed
    t=Cu/speed[:,None];tu=Cu*0+Cuu/speed[:,None]-Cu*(sp/speed**2)[:,None]
    tuu=Cuuu/speed[:,None]-2*Cuu*(sp/speed**2)[:,None]-Cu*(spp/speed**2)[:,None]+2*Cu*(sp*sp/speed**3)[:,None]
    T=np.cross(t,N);Tu=np.cross(tu,N)+np.cross(t,Nu);Tuu=np.cross(tuu,N)+2*np.cross(tu,Nu)+np.cross(t,Nuu)
    end,endu,enduu=End[0],End[2],End[5];dot=base.dot
    a,b=dot(N,end),dot(T,end);ap=dot(Nu,end)+dot(N,endu);bp=dot(Tu,end)+dot(T,endu)
    app=dot(Nuu,end)+2*dot(Nu,endu)+dot(N,enduu);bpp=dot(Tuu,end)+2*dot(Tu,endu)+dot(T,enduu)
    den=a*a+b*b;psi=np.mod(np.arctan2(b,a),2*np.pi);psip=(a*bp-b*ap)/den
    psipp=(a*bpp-b*app)/den-2*psip*(a*ap+b*bp)/den
    theta=v[:,None]*psi;thp=v[:,None]*psip;thpp=v[:,None]*psipp
    co=np.cos(theta)[...,None];si=np.sin(theta)[...,None]
    Q=co*N+si*T;W=-si*N+co*T;U=co*Nu+si*Tu;V=-si*Nu+co*Tu
    Qu=U+thp[...,None]*W;Qv=psi[None,:,None]*W
    Quu=co*Nuu+si*Tuu+2*thp[...,None]*V+thpp[...,None]*W-thp[...,None]**2*Q
    Qvu=psi[None,:,None]*V+psip[None,:,None]*W-(psi[None,:]*thp)[...,None]*Q
    Qvv=-psi[None,:,None]**2*Q;R=c["offset_radius"]
    j=np.array([C[None]+R*Q,R*Qv,Cu[None]+R*Qu,R*Qvv,R*Qvu,Cuu[None]+R*Quu]).reshape(6,-1,3)
    normal,G,k,area=base.geometry(j,1);kn=np.sum(Q*Cuu[None],axis=-1)/(speed[None,:]**2)
    return dict(j=j,N=normal,G=G,k=k,area=area,normal_factor=(1-R*kn).ravel(),edge_core_k=kn.ravel(),psi=psi,
                normal_identity_error=float(np.max(np.linalg.norm(normal-Q.reshape(-1,3),axis=1))))
def side_parts(model,d,v):
    c=model.c;u=model.u;nu=len(u);uj=base.J.var(u,2)
    P,N=base.rim_j(uj,c);P=base.true_derivatives(P);N=base.true_derivatives(N)[:6]
    ids=model.rim_index;Bottom=d["core"][:,ids,:];Low=d["nj"][:,ids,:];Wall=wall_normal(c,u);R=c["offset_radius"]
    top=fan(P,N,Wall,v,c);bottom=fan(Bottom,Wall,Low,v,c)
    vv=v[:,None,None];zero=np.zeros((len(v),nu,3));delta=Bottom-P
    J=np.array([(1-vv)*P[0]+vv*Bottom[0]+R*Wall[0],
        np.broadcast_to(delta[0],zero.shape),
        (1-vv)*P[2]+vv*Bottom[2]+R*Wall[2],
        zero,np.broadcast_to(delta[2],zero.shape),
        (1-vv)*P[5]+vv*Bottom[5]+R*Wall[5]]).reshape(6,-1,3)
    normal,G,k,area=base.geometry(J,1);planar_speed=base.dot(P[2,:,:2],P[2,:,:2])
    ck=base.dot(Wall[0],P[5])/planar_speed;ck=np.broadcast_to(ck,(len(v),nu)).ravel()
    wall=dict(j=J,N=normal,G=G,k=k,area=area,normal_factor=1-R*ck,edge_core_k=ck,psi=np.zeros(nu),
       normal_identity_error=float(np.max(np.linalg.norm(normal-np.broadcast_to(Wall[0],zero.shape).reshape(-1,3),axis=1))))
    return top,wall,bottom
def all_sides(model,d,v):
    parts=side_parts(model,d,v);out={}
    for key in ("N","G","k","area","normal_factor","edge_core_k","psi"):out[key]=np.concatenate([p[key] for p in parts])
    out["j"]=np.concatenate([p["j"] for p in parts],axis=1)
    lab=np.array(np.meshgrid(v,model.u,indexing="ij")).reshape(2,-1).T
    out["labels"]=np.tile(lab,(3,1));out["patch_id"]=np.repeat(np.arange(1,4),len(lab))
    out["normal_identity_error"]=max(p["normal_identity_error"] for p in parts)
    return out
def save(out,tag,phys):
    z=np.empty(0);res,stat,d,e=phys.evaluate(z,True)
    if not np.all(np.isfinite(res)):raise ArithmeticError("Nonfinite complete physical constraints")
    data=dict(parameters=z,core_labels=phys.model.labels,side_labels=e["labels"],side_patch_id=e["patch_id"],
       patch_names=np.array(["raised radial floor","upper normal fan","vertical curtain","lower normal fan"]),
       source_config_json=json.dumps(phys.c),actual_core_third_jets=d["core"],core_normal_jets=d["nj"])
    for prefix,piece in (("radial_floor",d),("complete_sides",e)):
        for key in ("j","N","G","k","area","normal_factor"):data[prefix+"_"+key]=piece[key]
    for j,tab in phys.tables.items():data["true_lower_meridians_"+str(j)]=tab
    np.savez_compressed(out/(tag+".npz"),**data)
    stat["side_normal_identity_error"]=e["normal_identity_error"]
    stat["actual_core_height_gap_minimum"]=float(np.min(phys.model.top-d["core"][0,:,2]))
    stat["outer_vertical_height_minimum"]=float(np.min(phys.model.top[phys.model.rim_index]-d["core"][0,phys.model.rim_index,2]))
    return stat,d,e
def audit(c,model):
    rows=[]
    for t,u in ((.27,.27),(.53,1.11),(.81,2.09),(.63,4.39)):
        p=c["core_neck"]+(c["rho"]-c["core_neck"])*t
        def get(x,y):
            m=FloorModel(c,np.array([x]),np.array([y]),0,False)
            return m.field(np.empty(0))["j"][:,0]
        j=get(p,u)
        for h in (2e-5,1e-5):
            xp,xm,up,um=get(p+h,u)[0],get(p-h,u)[0],get(p,u+h)[0],get(p,u-h)[0]
            mix=(get(p+h,u+h)[0]-get(p+h,u-h)[0]-get(p-h,u+h)[0]+get(p-h,u-h)[0])/(4*h*h)
            fd=np.array([(xp-xm)/(2*h),(up-um)/(2*h),(xp-2*j[0]+xm)/(h*h),mix,(up-2*j[0]+um)/(h*h)])
            rows.append(dict(p=p,u=u,h=h,error=float(np.max(np.linalg.norm(fd-j[1:],axis=1)/(1+np.linalg.norm(j[1:],axis=1))))))
    d=model.field(np.empty(0));top,wall,bottom=side_parts(model,d,np.array([0.,1.]))
    nu=model.nu;ids=model.rim_index
    pairs=[(top["j"][:,nu:],wall["j"][:,:nu]),(wall["j"][:,nu:],bottom["j"][:,:nu]),
           (bottom["j"][:,nu:],d["j"][:,ids])]
    seam=max(float(np.max(abs(a[[0,2,5]]-b[[0,2,5]]))) for a,b in pairs)
    nr=np.r_[np.linspace(c["raise_start"],1.3,511),constants(c)[3],c["hole"],c["raise_start"]+c["raise_width"]]
    qerr=float(np.max(abs(height_integral(nr,c,64)-height_integral(nr,c,96))))
    mapped=d["core_k"]/(1-c["offset_radius"]*d["core_k"])
    identity=float(np.max(abs(mapped-d["k"])/(1+abs(mapped))))
    if seam>3e-8 or identity>2e-6 or qerr>2e-10:raise AssertionError("Actual whole-piece derivative or integration audit failed "+str((seam,identity,qerr)))
    return dict(position_six_jet=rows,seam_position_and_angular_jets=seam,offset_curvature_identity=identity,
                actual_height_quadrature_64_vs_96=qerr,only_C1_outer_seams=True)
def main(c,out):
    start=time.monotonic();out=Path(out);out.mkdir(parents=True,exist_ok=True);c=dict(c)
    end=np.pi*c["roll"]/2+c["ramp"];c["g"]=float(base.quarter(np.array([end]),c["roll"],c["ramp"])[0][0])
    c["core_neck"]=c["hole"]-c["g"]-c["offset_radius"]
    base.CoreModel=FloorModel;base.canal=all_sides
    (out/"actual-input.json").write_text(json.dumps(c,indent=2)+"\n")
    p,u=base.mesh(c,c["solve_radial"],c["solve_angles"],.173)
    phys=base.Physical(c,p,u,0)
    first,d,e=save(out,"complete-four-patch-physical-field",phys)
    print("ACTUAL_RAISED_CORE_FIRST",json.dumps(first,allow_nan=False),flush=True)
    checks=audit(c,phys.model);print("ACTUAL_RAISED_CORE_JETS",json.dumps(checks,allow_nan=False),flush=True)
    p,u=base.mesh(c,c["held_radial"],c["held_angles"],.271)
    held=base.Physical(c,p,u,0,True)
    independent,d,e=save(out,"independent-complete-four-patch-physical-field",held)
    result=dict(scientific_seconds=time.monotonic()-start,parameters=c,first=first,independent=independent,derivatives=checks,
       scope="One complete actual four-patch moving lobe and all finite signed balls. Analytic one-sided radial core curvature. C1 fan seams, exact common g, continuous global tube remain open.")
    (out/"complete-raised-core-result.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    result["files"]=[dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(out.iterdir()) if p.is_file()]
    print("ACTUAL_COMPLETE_RAISED_RADIAL_CORE",json.dumps(result,allow_nan=False),flush=True)
if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--config",required=True);ap.add_argument("--out",required=True);a=ap.parse_args()
    main(json.loads(Path(a.config).read_text()),a.out)
