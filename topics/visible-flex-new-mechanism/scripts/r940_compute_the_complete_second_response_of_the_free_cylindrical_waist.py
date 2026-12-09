"""Actual complete second response of the new free cylindrical-waist material.
The solves and geometric samples are floating audits, not interval certificates.
"""
import argparse
import hashlib
import json
import time
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp, solve_bvp, cumulative_simpson

COEFFICIENTS = np.array([-.4, .1, .25, .1])
MU = 2.5
HC = .025


def emit(tag, data):
    print(tag + " " + json.dumps(data, allow_nan=False), flush=True)


def scalar_functions(s):
    s = np.asarray(s)
    u = 1-s
    g = np.zeros_like(s)
    gs = np.zeros_like(s)
    reduced = np.zeros_like(s)
    side = np.real(s) < .5
    for n, c in enumerate(COEFFICIENTS, 1):
        g += np.where(side, c*np.sin(n*np.pi*s),
                      c*(-1)**(n+1)*np.sin(n*np.pi*u))
        gs += c*n*np.pi*np.cos(n*np.pi*s)
        reduced += np.where(side,
             c*n*np.pi*np.sinc(n*s)/np.where(side,u,1),
             c*(-1)**(n+1)*n*np.pi*np.sinc(n*u)/np.where(side,1,s))
    x = -g
    near = np.abs(x) < 1e-5
    rel = np.where(near, 1+x/2+x*x/6+x**3/24+x**4/120+x**5/720,
                   np.expm1(x)/np.where(near,1,x))
    a = 1+.75*s
    ps = a*reduced*rel
    js = ps*(-1+3*np.exp(g)*u*u/(a*a))
    return g, gs, ps, js, a


class Profile:
    def __init__(self):
        def rhs(s, state):
            z = scalar_functions(np.asarray(s))
            return np.array([z[2],z[3]])
        self.pj = solve_ivp(rhs, (0,1), [0,0], method="DOP853",
                            rtol=2e-13, atol=2e-14, max_step=1/128,
                            dense_output=True)
        if not self.pj.success:
            raise RuntimeError(self.pj.message)
        self.height = solve_ivp(lambda y,z: [2*float(self.mass(np.array(y)))],
                   (0,1), [HC], method="DOP853", rtol=2e-13, atol=2e-14,
                   max_step=1/256, dense_output=True)
        if not self.height.success:
            raise RuntimeError(self.height.message)

    def mass(self, y):
        y=np.asarray(y)
        s=(1-y)*(1+y)*(1+y*y)
        g,gs,ps,js,a=scalar_functions(s)
        p,j=self.pj.sol(np.real(s))
        if np.iscomplexobj(s):
            j=j+1j*np.imag(s)*scalar_functions(np.real(s))[3]
        return MU*np.exp(g+j)/a**8

    def at(self, y):
        y = np.asarray(y)
        s = (1-y)*(1+y)*(1+y*y)
        r = np.sqrt(s)
        z = scalar_functions(s)
        g, gs, ps, js, a = z
        p,j = self.pj.sol(np.real(s))
        if np.iscomplexobj(s):
            zr = scalar_functions(np.real(s))
            p = p + 1j*np.imag(s)*zr[2]
            j = j + 1j*np.imag(s)*zr[3]
        ep = np.exp(p)
        m = MU*np.exp(g+j)/a**8
        f = s*y**7*ep
        A = (2*MU/3)*r**3*np.exp(p+j)/a**7
        middle = 4*y**4-2*a*np.exp(-g)
        fr = r*y**3*ep*middle
        Ar = m*s*ep*middle
        ry = -2*y**3/r
        D = 9*A*A/(16*r)+f*f/r
        Dr = 9*A*Ar/(8*r)+2*f*fr/r-9*A*A/(16*r*r)-f*f/(r*r)
        ah = 3*Ar*Ar/16+fr*fr/4
        sh = -.75*A*Ar-f*fr
        eta = 4*sh+r*Dr-D+r*ah
        mean_y = -2*y**6/(m*s)*(-Dr+5*Ar*Ar/16+fr*fr/4)
        return dict(y=y,s=s,r=r,m=m,f=f,A=A,fr=fr,Ar=Ar,ry=ry,
                    D=D,Dr=Dr,ah=ah,eta=eta,mean_y=mean_y,
                    Ms=gs+js-6/a)

    def matrix(self,y,j=4):
        z=self.at(y); y=z["y"]; s=z["s"]; r=z["r"]; m=z["m"]
        jj=j*j
        return np.array([[-2*jj*y**3/s, 2*(jj-1)*y**6/(m*r**3)],
                         [-2*jj*m/r, 2*(jj-1)*y**3/s]])

    def force(self,y):
        z=self.at(y); y=z["y"]; s=z["s"]; r=z["r"]; m=z["m"]
        return np.array([-2*y**6*z["eta"]/(m*r**3),
                         -2*y**3*z["eta"]/s+2*y**3*z["ah"]/r])

    def regular_pole_ratio(self,r,j):
        c=3*.95*np.pi-5.25
        aj=c*j*(j-1)/(2*(j+1))
        y=(1-r*r)**.25
        z=self.at(y)
        w=z["m"]*r/y**3
        return float(w*(j*j-j-2*aj*r*r)/(j*j-1))


def second_response(profile,r0,tolerance,ninit):
    end=(1-r0*r0)**.25
    y=np.sin(np.linspace(0,np.pi/2,ninit))**2*end
    def fun(y,Y):
        return np.einsum("abn,bn->an",profile.matrix(y),Y)+profile.force(y)
    def jac(y,Y):
        return profile.matrix(y)
    ratio=profile.regular_pole_ratio(r0,4)
    eta_end=float(profile.at(end)["eta"])
    def bc(left,right):
        return np.array([left[0],right[1]-ratio*right[0]-eta_end/15])
    def bcjac(left,right):
        return (np.array([[1.,0],[0,0]]),np.array([[0.,0],[-ratio,1.]]))
    sol=solve_bvp(fun,bc,y,np.zeros((2,len(y))),fun_jac=jac,bc_jac=bcjac,
                  tol=tolerance,bc_tol=tolerance/10,max_nodes=160000)
    if not sol.success:
        raise RuntimeError("actual forced BVP: "+sol.message)
    mean=solve_ivp(lambda y,z:[float(profile.at(y)["mean_y"])],
                   (0,end),[0.],method="DOP853",rtol=2e-12,atol=2e-13,
                   max_step=1/1024,dense_output=True)
    if not mean.success:
        raise RuntimeError(mean.message)
    report={"r0":r0,"tolerance":tolerance,"nodes":len(sol.x),
       "max_collocation_relative_residual":float(np.max(sol.rms_residuals)),
       "boundary_residual":bc(sol.y[:,0],sol.y[:,-1]).tolist()}
    return sol,mean,report


def independent_line_audit(profile,r0):
    end=(1-r0*r0)**.25
    records=[]
    for j in [2,4,6,8,10,12,16,20]:
        def fun(y,Y):
            return profile.matrix(np.asarray(y),j)@Y
        left=solve_ivp(fun,(0,.5),[0.,1.],method="DOP853",
                    rtol=2e-12,atol=2e-13,max_step=1/512)
        right=solve_ivp(fun,(end,.5),[1.,profile.regular_pole_ratio(r0,j)],
                    method="DOP853",rtol=2e-12,atol=2e-13,max_step=1/512)
        if not left.success or not right.success:
            raise RuntimeError("true two-end transfer failed")
        l=left.y[:,-1]; h=right.y[:,-1]
        det=(l[0]*h[1]-l[1]*h[0])/(np.linalg.norm(l)*np.linalg.norm(h))
        records.append({"j":j,"balanced_determinant":float(det),
                        "left_log_norm":float(np.log(np.linalg.norm(l))),
                        "right_log_norm":float(np.log(np.linalg.norm(h)))})
    return records


def sampled_world(profile,sol,mean,y,q,ntheta):
    z=profile.at(y)
    e=1e-25
    zc=profile.at(y+1j*e)
    Y=sol.sol(y)
    M=profile.matrix(y); force=profile.force(y)
    Yy=np.einsum("abn,bn->an",M,Y)+force
    My=np.imag(profile.matrix(y+1j*e))/e
    force_y=np.imag(profile.force(y+1j*e))/e
    Yyy=np.einsum("abn,bn->an",My,Y)+np.einsum("abn,bn->an",M,Yy)+force_y
    v,B=Y; vy,By=Yy; vyy,Byy=Yyy
    v0=mean.sol(y)[0]; v0y=z["mean_y"]; v0yy=np.imag(zc["mean_y"])/e
    P0=-z["D"]; P0y=-z["Dr"]*z["ry"]
    P0yy=np.imag(-zc["Dr"]*zc["ry"])/e
    C=(-P0-B)/4; Cy=(-P0y-By)/4; Cyy=(-P0yy-Byy)/4
    A=z["A"]; Ay=z["Ar"]*z["ry"]
    Ayy=np.imag(zc["Ar"]*zc["ry"])/e
    f=z["f"]; fy=z["fr"]*z["ry"]
    fyy=np.imag(zc["fr"]*zc["ry"])/e
    h=profile.height.sol(y)[0]; hy=2*z["m"]; hyy=2*np.imag(zc["m"])/e
    r=z["r"]; ry=z["ry"]; ryy=np.imag(zc["ry"])/e
    th=np.arange(ntheta)*2*np.pi/ntheta
    c2=np.cos(2*th)[None,:]; s2=np.sin(2*th)[None,:]
    c4=np.cos(4*th)[None,:]; s4=np.sin(4*th)[None,:]
    col=lambda x:np.asarray(x)[:,None]
    def components(rad,rad_y,rad_yy,az,az_y,az_yy,hei,hei_y,hei_yy):
        return None
    R=col(r)+q*col(A)*c2+q*q*(col(P0)+col(B)*c4)
    T=-q*col(A)/2*s2+q*q*col(C)*s4
    Z=col(h)+q*col(f)*c2+q*q*(col(v0)+col(v)*c4)
    Ry=col(ry)+q*col(Ay)*c2+q*q*(col(P0y)+col(By)*c4)
    Ty=-q*col(Ay)/2*s2+q*q*col(Cy)*s4
    Zy=col(hy)+q*col(fy)*c2+q*q*(col(v0y)+col(vy)*c4)
    Ryy=col(ryy)+q*col(Ayy)*c2+q*q*(col(P0yy)+col(Byy)*c4)
    Tyy=-q*col(Ayy)/2*s2+q*q*col(Cyy)*s4
    Zyy=col(hyy)+q*col(fyy)*c2+q*q*(col(v0yy)+col(vyy)*c4)
    Rt=-2*q*col(A)*s2-4*q*q*col(B)*s4
    Tt=-q*col(A)*c2+4*q*q*col(C)*c4
    Zt=-2*q*col(f)*s2-4*q*q*col(v)*s4
    Ryt=-2*q*col(Ay)*s2-4*q*q*col(By)*s4
    Tyt=-q*col(Ay)*c2+4*q*q*col(Cy)*c4
    Zyt=-2*q*col(fy)*s2-4*q*q*col(vy)*s4
    Rtt=-4*q*col(A)*c2-16*q*q*col(B)*c4
    Ttt=2*q*col(A)*s2-16*q*q*col(C)*s4
    Ztt=-4*q*col(f)*c2-16*q*q*col(v)*c4
    stack=lambda a,b,c:np.stack(np.broadcast_arrays(a,b,c),axis=-1)
    X=stack(R,T,Z)
    Xy=stack(Ry,Ty,Zy)
    Xt=stack(Rt-T,R+Tt,Zt)
    Xyy=stack(Ryy,Tyy,Zyy)
    Xyt=stack(Ryt-Ty,Ry+Tyt,Zyt)
    Xtt=stack(Rtt-2*Tt-R,2*Rt+Ttt-T,Ztt)
    dot=lambda a,b:np.einsum("...k,...k->...",a,b)
    E=dot(Xy,Xy); F=dot(Xy,Xt); G=dot(Xt,Xt)
    Eref=col(ry*ry+hy*hy); Gref=col(r*r)
    metric=np.stack([np.stack([E/Eref-1,F/np.sqrt(Eref*Gref)],axis=-1),
                     np.stack([F/np.sqrt(Eref*Gref),G/Gref-1],axis=-1)],axis=-2)
    meterr=np.max(np.abs(np.linalg.eigvalsh(metric)),axis=-1)
    cross=np.cross(Xy,Xt); area2=dot(cross,cross)
    norm=np.sqrt(area2); normal=-cross/norm[...,None]
    e2=dot(normal,Xyy); f2=dot(normal,Xyt); g2=dot(normal,Xtt)
    perp2=area2/E
    s11=e2/E
    s12=(f2-F/E*e2)/np.sqrt(E*perp2)
    s22=(g2-2*F/E*f2+(F/E)**2*e2)/perp2
    shape=np.stack([np.stack([s11,s12],axis=-1),
                    np.stack([s12,s22],axis=-1)],axis=-2)
    kmax=np.max(np.abs(np.linalg.eigvalsh(shape)),axis=-1)
    diameter_sample=2*np.sqrt(np.max(dot(X,X)))
    ie=np.unravel_index(np.argmax(meterr),meterr.shape)
    ik=np.unravel_index(np.argmax(kmax),kmax.shape)
    return {"q":q,"sample_relative_gram_operator_error":float(meterr[ie]),
       "gram_max_location_y_theta":[float(y[ie[0]]),float(th[ie[1]])],
       "sample_absolute_principal_curvature_max":float(kmax[ik]),
       "curvature_max_location_y_theta":[float(y[ik[0]]),float(th[ik[1]])],
       "sample_diameter":float(diameter_sample),
       "sample_curvature_times_diameter_over_ten":float(np.max(kmax)*diameter_sample/10),
       "min_sample_area_ratio":float(np.min(norm/np.sqrt(Eref*Gref)))}


def audit(profile,sol,mean,report,n,ntheta,qs):
    end=sol.x[-1]
    y=np.unique(np.r_[np.linspace(0,end,n),
         end*(1-np.geomspace(1e-8,.05,n//3)),
         end*np.geomspace(1e-8,.05,n//3)])
    z=profile.at(y); v,B=sol.sol(y); v0=mean.sol(y)[0]
    P0=-z["D"]; C=(-P0-B)/4
    th=np.arange(ntheta)*2*np.pi/ntheta
    c2=np.cos(2*th); s2=np.sin(2*th); c4=np.cos(4*th); s4=np.sin(4*th)
    first=np.sqrt((z["A"][:,None]*c2)**2
                  +(.5*z["A"][:,None]*s2)**2+(z["f"][:,None]*c2)**2)
    second=np.sqrt((P0[:,None]+B[:,None]*c4)**2
                   +(C[:,None]*s4)**2+(v0[:,None]+v[:,None]*c4)**2)
    i1=np.unravel_index(np.argmax(first),first.shape)
    i2=np.unravel_index(np.argmax(second),second.shape)
    fy=z["fr"]*z["ry"]; Ay=z["Ar"]*z["ry"]
    Yy=np.einsum("abn,bn->an",profile.matrix(y),sol.sol(y))+profile.force(y)
    P0r=-z["Dr"]
    vr=Yy[0]/np.where(z["ry"]==0,1,z["ry"])
    Br=Yy[1]/np.where(z["ry"]==0,1,z["ry"])
    w=z["m"]*z["r"]/np.where(y==0,1,y**3)
    rr4=Br-w*vr+z["ah"]
    keep=(y>1e-6)&(y<end-1e-9)
    report.update({"sample_nodes":len(y),"angles":ntheta,
        "first_world_max":float(first[i1]),"first_max_y_theta":[float(y[i1[0]]),float(th[i1[1]])],
        "second_world_max":float(second[i2]),"second_max_y_theta":[float(y[i2[0]]),float(th[i2[1]])],
        "mean_height_max":float(np.max(np.abs(v0))),
        "fourfold_height_max":float(np.max(np.abs(v))),
        "waist_fourfold_radial":float(B[0]),
        "waist_first_radial":float(z["A"][0]),
        "independent_fourfold_rr_identity_max":float(np.max(np.abs(rr4[keep]))),
        "whole_polynomial_samples":[sampled_world(profile,sol,mean,y,q,ntheta) for q in qs]})
    data={"y":y,"first_f":z["f"],"first_A":z["A"],
          "mean_height":v0,"fourfold_height":v,"fourfold_radial":B,
          "mean_radial":P0,"fourfold_tangential":C,
          "bvp_nodes":sol.x,"bvp_values":sol.y}
    return report,data


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("configuration"); parser.add_argument("output")
    args=parser.parse_args()
    cfg=json.loads(Path(args.configuration).read_text())
    out=Path(args.output); out.mkdir(parents=True,exist_ok=True)
    start=time.monotonic(); profile=Profile()
    records=[]; previous=None
    for setting in cfg["resolutions"]:
        sol,mean,report=second_response(profile,setting["r0"],setting["tolerance"],setting["initial_nodes"])
        report,data=audit(profile,sol,mean,report,setting["sample_meridians"],
                           cfg["sample_angles"],cfg["q_values"])
        if previous is not None:
            oldsol,oldmean=previous
            common=np.linspace(0,min(oldsol.x[-1],sol.x[-1]),8193)
            diff=np.abs(sol.sol(common)-oldsol.sol(common))
            report["previous_solution_common_grid_max_difference"]=np.max(diff,axis=1).tolist()
            report["previous_mean_common_grid_max_difference"]=float(np.max(np.abs(mean.sol(common)-oldmean.sol(common))))
        report["actual_two_end_lines"]=independent_line_audit(profile,setting["r0"])
        filename="compact-second-r0-"+str(setting["r0"])+".npz"
        np.savez_compressed(out/filename,**data)
        report["artifact_member"]={"filename":filename,"bytes":(out/filename).stat().st_size,
                 "sha256":hashlib.sha256((out/filename).read_bytes()).hexdigest()}
        records.append(report); previous=(sol,mean)
        (out/("completed-row-"+str(setting["r0"])+".json")).write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
        emit("COMPACT_SECOND_RESULT",report)
    reference=profile.at(np.array(0.))
    result={"material_source_blob":cfg["reference_source_blob"],
      "definitions":"s=1-y^4; four signed sine G; mu=5/2; cylinder half-width=1/40",
      "frozen_physical_input":True,"method":"complete forced 0/4 BVP with true regular-pole truncation refinement",
      "claims":"floating second-order response and polynomial samples only; no finite exact family or reach certificate",
      "waist_A":float(reference["A"]),"pole_height":float(profile.height.sol(1)[0]),
      "elapsed_seconds":time.monotonic()-start,"resolutions":records}
    (out/"compact-second-report.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    emit("COMPACT_SECOND_DONE",{"elapsed_seconds":result["elapsed_seconds"],"resolutions":len(records)})


if __name__=="__main__":
    main()
