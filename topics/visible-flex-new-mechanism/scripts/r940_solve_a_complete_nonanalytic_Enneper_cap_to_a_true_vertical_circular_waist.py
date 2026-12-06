"""A complete nonanalytic spatial bridge from a genuine Enneper rim to a vertical circular waist.

The entire radial metric is unknown. All three metric components are fitted on
actual two-dimensional fields. The hard Enneper disk and the cylindrical or
circular waist retain their exact position, tangent and second derivative jets.
This is a construction attempt, not a claimed closed isometric family.
"""
import argparse
import hashlib
import json
import math
import time
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import least_squares

JETS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def write_json(path,value):
    path.write_text(json.dumps(value,indent=2,allow_nan=False)+"\n")


def rotation(q):
    q=np.asarray(q,dtype=float)
    a=np.array([q[2,1]-q[1,2],q[0,2]-q[2,0],q[1,0]-q[0,1]])/(1+np.trace(q))
    x,y,z=a
    den=1+np.dot(a,a)
    Q=np.array([[1-2*(y*y+z*z)/den,2*(x*y-z)/den,2*(x*z+y)/den],
                [2*(x*y+z)/den,1-2*(x*x+z*z)/den,2*(y*z-x)/den],
                [2*(x*z-y)/den,2*(y*z+x)/den,1-2*(x*x+y*y)/den]])
    return Q,a


def flat_blend(x,scale):
    x=np.asarray(x);w=np.zeros_like(x);dw=w.copy();ddw=w.copy()
    w[x>=1]=1
    good=(x>0)&(x<1);t=x[good]
    z=scale*(1/(1-t)-1/t)
    w0=np.empty_like(z)
    pos=z>=0
    w0[pos]=1/(1+np.exp(-z[pos]))
    ez=np.exp(z[~pos]);w0[~pos]=ez/(1+ez)
    z1=scale*(1/t**2+1/(1-t)**2)
    z2=2*scale*(1/(1-t)**3-1/t**3)
    w[good]=w0;dw[good]=w0*(1-w0)*z1
    ddw[good]=w0*(1-w0)*(z2+(1-2*w0)*z1*z1)
    return w,dw,ddw


def flat_bubble(x,scale):
    x=np.asarray(x);v=np.zeros_like(x);d=v.copy();dd=v.copy()
    good=(x>0)&(x<1);t=x[good]
    v0=np.exp(-scale*(1/t+1/(1-t)-4))
    h1=scale*(1/t**2-1/(1-t)**2)
    h2=-2*scale*(1/t**3+1/(1-t)**3)
    v[good]=v0;d[good]=v0*h1;dd[good]=v0*(h1*h1+h2)
    return v,d,dd


def sat(x,width):
    z=np.tanh(x/width);p=1-z*z
    return width*z,p,-2*z*p/width


def mix(left,right,w):
    w0,w1,w2=(a[:,None,None] for a in w)
    dl=[b-a for a,b in zip(left,right)]
    return [left[0]+w0*dl[0],
            left[1]+w0*dl[1]+w1*dl[0],
            left[2]+w0*dl[2],
            left[3]+w0*dl[3]+2*w1*dl[1]+w2*dl[0],
            left[4]+w0*dl[4]+w1*dl[2],
            left[5]+w0*dl[5]]


def waist(x,u,alpha,cfg,phase_derivative=False):
    h,h1,h2=sat(x-1,cfg["extension_width"])
    ell=cfg["waist_seam_speed"]*h
    ell1=cfg["waist_seam_speed"]*h1
    ell2=cfg["waist_seam_speed"]*h2
    k=float(cfg["waist_meridional_curvature"])
    if k==0:
        rr=np.full_like(x,cfg["b"]);rl=np.zeros_like(x);rll=rl.copy()
        zz=-ell;zl=-np.ones_like(x);zll=np.zeros_like(x)
    else:
        angle=k*ell
        rr=cfg["b"]-2*np.sin(angle/2)**2/k
        rl=-np.sin(angle);rll=-k*np.cos(angle)
        zz=-np.sin(angle)/k;zl=-np.cos(angle);zll=k*np.sin(angle)
    r1=rl*ell1;r2=rll*ell1**2+rl*ell2
    z1=zl*ell1;z2=zll*ell1**2+zl*ell2
    t=u+alpha+(math.pi/2 if phase_derivative else 0.)
    e=np.column_stack((np.cos(t),np.sin(t),np.zeros_like(t)))
    eu=np.column_stack((-np.sin(t),np.cos(t),np.zeros_like(t)))
    jet=[rr[:,None,None]*e[None],r1[:,None,None]*e[None],
         rr[:,None,None]*eu[None],r2[:,None,None]*e[None],
         r1[:,None,None]*eu[None],-rr[:,None,None]*e[None]]
    if not phase_derivative:
        jet[0][:,:,2]+=zz[:,None];jet[1][:,:,2]+=z1[:,None];jet[3][:,:,2]+=z2[:,None]
    return jet


def enneper_rim(x,u,cfg,Q):
    h,h1,h2=sat(x,cfg["extension_width"])
    speed=cfg["enneper_seam_speed"]/(cfg["C"]*(1+cfg["rho"]**2))
    rr=cfg["rho"]+speed*h;r1=speed*h1;r2=speed*h2
    if np.min(rr)<=0:raise AssertionError("Enneper collar continuation crossed its true pole")
    linear=(rr,np.ones_like(rr),np.zeros_like(rr))
    cubic=(rr**3,3*rr**2,6*rr)
    square=(rr**2,2*rr,2*np.ones_like(rr))
    raw={}
    for j,k in JETS:
        hh=cfg["C"]*(linear[j][:,None]*(1j)**k*np.exp(1j*u[None])
                       -cubic[j][:,None]*(-3j)**k*np.exp(-3j*u[None])/3)
        zz=cfg["C"]*square[j][:,None]*2**k*np.cos(2*u[None]+k*math.pi/2)
        raw[j,k]=np.stack((hh.real,hh.imag,zz),axis=-1)@Q.T
    return [raw[0,0]+np.asarray(cfg["center"]),r1[:,None,None]*raw[1,0],
            raw[0,1],r1[:,None,None]**2*raw[2,0]+r2[:,None,None]*raw[1,0],
            r1[:,None,None]*raw[1,1],raw[0,2]]


def geometry(j):
    X,U,V,A,B,C=j
    E=np.sum(U*U,axis=1);F=np.sum(U*V,axis=1);G=np.sum(V*V,axis=1)
    cross=np.cross(U,V);area=np.linalg.norm(cross,axis=1)
    safe=np.maximum(area,1e-100);N=cross/safe[:,None]
    II=np.stack((np.sum(A*N,axis=1),np.sum(B*N,axis=1),np.sum(C*N,axis=1)),axis=1)
    rtE=np.sqrt(np.maximum(E,1e-100))
    T=np.zeros((len(E),2,2))
    T[:,0,0]=1/rtE;T[:,0,1]=-F/(rtE*safe);T[:,1,1]=rtE/safe
    form=np.stack((II[:,0],II[:,1],II[:,1],II[:,2]),axis=1).reshape(-1,2,2)
    S=np.einsum("nji,njk,nkl->nil",T,form,T)
    kval,ev=np.linalg.eigh(S);vv=np.einsum("nij,njk->nik",T,ev)
    return E,F,G,area,N,II,kval,vv


class Model:
    def __init__(self,cfg,kind,x,u,weights):
        self.cfg=cfg;self.kind=kind;self.x=x;self.u=u
        self.nr=len(x);self.na=len(u);self.rows=self.nr*self.na
        self.weight=np.repeat(np.sqrt(weights/self.na),self.na)
        self.Q,self.cayley=rotation(cfg["Q"])
        self.a=cfg["rho"];self.unit_B=0.
        self.w=flat_blend(x,cfg["blend_scale"])
        self.mini=enneper_rim(x,u,cfg,self.Q)
        self.knots=np.r_[np.zeros(6),np.linspace(0,1,cfg["panels"]+1)[1:-1],np.ones(6)]
        self.ns=len(self.knots)-6
        raw=BSpline(self.knots,np.eye(self.ns),5)
        b0,b1,b2=flat_bubble(x,cfg["bubble_scale"])
        R0=raw(x)*b0[:,None]
        R1=raw(x,1)*b0[:,None]+raw(x)*b1[:,None]
        R2=raw(x,2)*b0[:,None]+2*raw(x,1)*b1[:,None]+raw(x)*b2[:,None]
        self.harmonics=[0]+[k for k in range(1,cfg["modes"]+1) for _ in (0,1)]
        A=[]
        for der in range(3):
            cols=[np.ones_like(u) if der==0 else np.zeros_like(u)]
            for k in range(1,cfg["modes"]+1):
                cols.extend((k**der*np.cos(k*u+der*math.pi/2),
                             k**der*np.sin(k*u+der*math.pi/2)))
            A.append(np.column_stack(cols))
        self.nc=self.ns*len(self.harmonics)
        rad=[R0,R1,R2]
        self.B=[np.einsum("ri,aj->raij",rad[r],A[d]).reshape(self.rows,self.nc) for r,d in JETS]
        self.last=None;self.calls=0;self.iterations=0
        self.curvature_weight=cfg["curvature_weight"]

    def fields(self,z):
        c=z[:-1].reshape(3,self.nc).T;alpha=z[-1]
        p=waist(self.x,self.u,alpha,self.cfg)
        dp=waist(self.x,self.u,alpha,self.cfg,True)
        zeros=[np.zeros_like(v) for v in dp]
        base=mix(self.mini,p,self.w);phase=mix(zeros,dp,self.w)
        return ([v.reshape(-1,3)+b@c for v,b in zip(base,self.B)],
                [v.reshape(-1,3) for v in phase])

    def evaluate(self,z):
        if self.last is not None and np.array_equal(z,self.last["z"]):return self.last
        j,phase=self.fields(z)
        E,F,G,area,N,II,kval,vv=geometry(j)
        me=E.reshape(self.nr,self.na).mean(axis=1).repeat(self.na)
        mg=G.reshape(self.nr,self.na).mean(axis=1).repeat(self.na)
        me=np.maximum(me,1e-100);mg=np.maximum(mg,1e-100);root=np.sqrt(me*mg)
        mf=F.reshape(self.nr,self.na).mean(axis=1).repeat(self.na)
        skew=mf/root;den=np.maximum(1-skew*skew,1e-100);cd=np.sqrt(den)
        ee=E/me-1;gg=G/mg-1;ff=(F-mf)/root
        er=ee;fr=(ff-skew*ee)/cd
        gr=(gg-2*skew*ff+skew*skew*ee)/den
        cp=np.column_stack((np.maximum(0,-kval[:,0]-self.cfg["curvature_target"]),
                            np.maximum(0,kval[:,1]-self.cfg["curvature_target"])))
        ar=np.maximum(0,self.cfg["area_floor"]-area)
        chunks=[er,fr,gr,self.curvature_weight*cp[:,0],self.curvature_weight*cp[:,1],
                self.cfg["area_weight"]*ar/self.cfg["area_floor"]]
        res=np.r_[np.concatenate([self.weight*v for v in chunks]),self.cfg["regularization"]*z[:-1]]
        spectral=np.abs((er+gr)/2)+np.sqrt(((er-gr)/2)**2+fr**2)
        tensor=np.stack((er,fr,gr)).reshape(3,self.nr,self.na)
        fourier=np.fft.rfft(tensor,axis=-1)/self.na
        absolute=np.abs(fourier[:,:,0])+2*np.abs(fourier[:,:,1:]).sum(axis=-1)
        angular_bound=np.maximum(absolute[0]+absolute[1],absolute[1]+absolute[2])
        report=dict(weighted_cost=float(np.dot(res,res)/2),
                    radial_metric_error=float(spectral.max()),
                    angular_fourier_l1_estimate=float(angular_bound.max()),
                    curvature_low=float(kval[:,0].min()),curvature_high=float(kval[:,1].max()),
                    area_min=float(area.min()),phase=float(z[-1]),
                     world_norm_max=float(np.linalg.norm(j[0],axis=1).max()),
                     intrinsic_radial_length_estimate=float(np.dot(self.weight**2,np.sqrt(np.maximum(me-mf*mf/mg,0.)))),
                     world_z_min=float(j[0][:,2].min()),world_z_max=float(j[0][:,2].max()),
                    variable_count=len(z),point_count=len(E))
        self.last=dict(z=z.copy(),j=j,phase=phase,E=E,F=F,G=G,area=area,N=N,II=II,kval=kval,vv=vv,
                       me=me,mg=mg,mf=mf,root=root,skew=skew,den=den,cd=cd,ee=ee,ff=ff,gg=gg,er=er,gr=gr,fr=fr,res=res,report=report)
        self.calls+=1
        return self.last

    def fun(self,z):return self.evaluate(z)["res"]

    def jac(self,z):
        d=self.evaluate(z);j=d["j"];X,U,V,A,B,C=j
        n=self.rows;wt=self.weight[:,None]
        def column(c,ops):
            B0,Bx,Bu,Bxx,Bxu,Buu=ops
            ne=2*U[:,c,None]*Bx;ng=2*V[:,c,None]*Bu
            nf=V[:,c,None]*Bx+U[:,c,None]*Bu
            nme=ne.reshape(self.nr,self.na,-1).mean(axis=1).repeat(self.na,axis=0)
            nmg=ng.reshape(self.nr,self.na,-1).mean(axis=1).repeat(self.na,axis=0)
            nmf=nf.reshape(self.nr,self.na,-1).mean(axis=1).repeat(self.na,axis=0)
            je=ne/d["me"][:,None]-(d["E"]/d["me"]**2)[:,None]*nme
            jg0=ng/d["mg"][:,None]-(d["G"]/d["mg"]**2)[:,None]*nmg
            logden=nme/d["me"][:,None]+nmg/d["mg"][:,None]
            jf0=(nf-nmf)/d["root"][:,None]-.5*d["ff"][:,None]*logden
            jh=nmf/d["root"][:,None]-.5*d["skew"][:,None]*logden
            hh=d["skew"][:,None]
            jf=(jf0-hh*je-d["ee"][:,None]*jh)/d["cd"][:,None]
            jf+=(d["fr"]*d["skew"]/d["den"])[:,None]*jh
            jg=(jg0-2*hh*jf0+hh*hh*je+(-2*d["ff"]+2*d["skew"]*d["ee"])[:,None]*jh)/d["den"][:,None]
            jg+=(2*d["skew"]*d["gr"]/d["den"])[:,None]*jh
            jk=[]
            for k,sg in ((0,-1),(1,1)):
                v0=d["vv"][:,0,k];v1=d["vv"][:,1,k];kap=d["kval"][:,k]
                W=v0[:,None]**2*A+2*(v0*v1)[:,None]*B+v1[:,None]**2*C
                Z=(W-d["N"]*np.sum(W*d["N"],axis=1)[:,None])/np.maximum(d["area"],1e-100)[:,None]
                td=v0[:,None]*U+v1[:,None]*V
                dx=np.cross(V,Z)[:,c]-2*kap*v0*td[:,c]
                du=np.cross(Z,U)[:,c]-2*kap*v1*td[:,c]
                hess=v0[:,None]**2*Bxx+2*(v0*v1)[:,None]*Bxu+v1[:,None]**2*Buu
                der=d["N"][:,c,None]*hess+dx[:,None]*Bx+du[:,None]*Bu
                act=sg*kap>self.cfg["curvature_target"]
                jk.append(self.curvature_weight*sg*act[:,None]*der)
            ja=-(np.cross(V,d["N"])[:,c,None]*Bx+np.cross(d["N"],U)[:,c,None]*Bu)
            ja*=((d["area"]<self.cfg["area_floor"])*self.cfg["area_weight"]/self.cfg["area_floor"])[:,None]
            return np.vstack([wt*h for h in (je,jf,jg,jk[0],jk[1],ja)])
        blocks=[column(c,self.B) for c in range(3)]
        phase=sum(column(c,[v[:,c,None] for v in d["phase"]]) for c in range(3))
        ans=np.column_stack(blocks+[phase])
        reg=np.zeros((3*self.nc,3*self.nc+1))
        np.fill_diagonal(reg[:,:-1],self.cfg["regularization"])
        return np.vstack((ans,reg))

    def save(self,z,path):
        d=self.evaluate(z)
        np.savez_compressed(path,coefficients=z[:-1].reshape(3,self.nc).T,phase=z[-1],
            knots=self.knots,radial=self.x,angle=self.u,world=d["j"][0],
            dx=d["j"][1],du=d["j"][2],dxx=d["j"][3],dxu=d["j"][4],duu=d["j"][5],
            normal=d["N"],II=d["II"],curvatures=d["kval"],
            metric_mean_E=d["me"].reshape(self.nr,self.na)[:,0],
            metric_mean_G=d["mg"].reshape(self.nr,self.na)[:,0],
            metric_mean_F=d["mf"].reshape(self.nr,self.na)[:,0],
            orthogonal_pose=self.Q,cayley_coefficients=self.cayley,
            hard_rim_radius=self.a,enneper_scale=self.cfg["C"],
            enneper_center=np.asarray(self.cfg["center"]),waist_radius=self.cfg["b"],
            waist_meridional_curvature=self.cfg["waist_meridional_curvature"])


def radial_grid(panels):
    gl,_=np.polynomial.legendre.leggauss(3)
    nodes=np.concatenate([(k+(gl+1)/2)/panels for k in range(panels)])
    tiny=np.array([.0005,.001,.002,.004,.008,.016,.032])
    x=np.unique(np.r_[nodes,tiny,1-tiny])
    edges=np.r_[0,(x[1:]+x[:-1])/2,1]
    return x,np.diff(edges)


def diagnostics(cfg,kind,z,out,label,x,u):
    w=np.ones(len(x))/len(x)
    m=Model(cfg,kind,x,u,w);d=m.evaluate(z)
    m.save(z,out/(kind+"-"+label+"-complete-field.npz"))
    return d["report"]


def main(cfg,out):
    out.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter();all_rows=[]
    x,weights=radial_grid(cfg["panels"]);u=2*np.pi*np.arange(cfg["angles"])/cfg["angles"]
    for kind in ["enneper-to-vertical-waist"]:
        model=Model(cfg,kind,x,u,weights)
        z=np.r_[np.zeros(3*model.nc),cfg.get("initial_phase",0.)]
        init=model.evaluate(z)["report"];model.save(z,out/(kind+"-initial-complete-field.npz"))
        print("ENNEPER_WAIST_BRIDGE_INITIAL",kind,json.dumps(init),flush=True)
        rng=np.random.default_rng(940)
        direction=rng.normal(size=len(z));direction/=np.linalg.norm(direction)
        analytic=model.jac(z)@direction
        def activity(q):
            d=model.evaluate(q)
            return np.concatenate((-d["kval"][:,0]>cfg["curvature_target"],
                                   d["kval"][:,1]>cfg["curvature_target"],
                                   d["area"]<cfg["area_floor"]))
        mask=activity(z);found=False
        for h in (2e-6,2e-7,2e-8,2e-9,2e-10):
            plus=activity(z+h*direction);minus=activity(z-h*direction)
            if not(np.array_equal(plus,mask) and np.array_equal(minus,mask)):continue
            finite=(model.fun(z+h*direction)-model.fun(z-h*direction))/(2*h)
            delta=np.linalg.norm(analytic-finite)/max(np.linalg.norm(analytic),1e-14)
            found=True;break
        if not found:raise AssertionError("Initial penalty is on a hinge; no smooth centred-difference step")
        print("ENNEPER_TRUE_BRIDGE_JACOBIAN_CHECK",json.dumps(dict(step=h,error=float(delta),activity_preserved=True)),flush=True)
        if not delta<cfg["jacobian_tolerance"]:raise AssertionError(("actual derivative mismatch",kind,delta))
        traces=[]
        def callback(v):
            model.iterations+=1
            record=dict(iteration=model.iterations,**model.evaluate(v)["report"])
            traces.append(record)
            model.save(v,out/(kind+"-latest-complete-field.npz"))
            write_json(out/(kind+"-trace.json"),traces)
            print("ENNEPER_WAIST_BRIDGE_ACCEPTED",kind,json.dumps(record),flush=True)
        limits=np.tile(np.repeat(np.array([cfg["coefficient_bound"]/(1+k/2) for k in model.harmonics])[None,:],
                                 model.ns,axis=0).reshape(-1),3)
        lower=np.r_[-limits,0.];upper=np.r_[limits,2*math.pi]
        sol=least_squares(model.fun,z,jac=model.jac,bounds=(lower,upper),method="trf",
                          tr_solver="lsmr",tr_options=dict(atol=2e-5,btol=2e-5,maxiter=160),
                          max_nfev=cfg["max_evaluations"],ftol=2e-9,xtol=2e-9,gtol=2e-9,
                          x_scale=1.,callback=callback,verbose=0)
        model.save(sol.x,out/(kind+"-accepted-complete-field.npz"))
        coarse=model.evaluate(sol.x)["report"]
        fine=diagnostics(cfg,kind,sol.x,out,"independent",
                         np.unique(np.r_[np.linspace(0,1,cfg["independent_radial"]+1),
                                         x/2,1-x/2]),
                         2*np.pi*(np.arange(cfg["independent_angles"])+.371)/cfg["independent_angles"])
        row=dict(bridge=kind,initial=init,accepted=coarse,independent=fine,
                 jacobian_direction_error=float(delta),status=int(sol.status),message=sol.message,
                 nfev=sol.nfev,njev=sol.njev,accepted_steps=model.iterations)
        all_rows.append(row);write_json(out/"continuation.json",all_rows)
        print("ENNEPER_WAIST_BRIDGE_COMPLETE",json.dumps(row),flush=True)
    files=[]
    for path in sorted(out.iterdir()):
        if path.is_file():
            data=path.read_bytes();files.append(dict(name=path.name,bytes=len(data),sha256=hashlib.sha256(data).hexdigest()))
    summary=dict(scientific_seconds=time.perf_counter()-start,
                 scope="A genuine Enneper rim to a vertical circular waist; all radial metric components and curvature fitted jointly. No fixed-metric refinement, continuous tube or complete isometric family is claimed.",
                 results=all_rows,files=files)
    write_json(out/"summary.json",summary)
    print("ENNEPER_WAIST_BRIDGE_FINISHED",json.dumps(summary),flush=True)


if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--config",required=True);ap.add_argument("--out",required=True)
    args=ap.parse_args();main(json.loads(Path(args.config).read_text()),Path(args.out))
