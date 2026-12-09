"""Shoot the true intrinsic geodesics from the planar pole on the frozen canonical cap and transport the Jacobi field."""
import json,time
from pathlib import Path
import numpy as np
import r940_define_a_single_piecewise_biquintic_world_cap_with_periodic_angular_jets_and_its_exact_hard_and_planar_edges as quilt
import r940_certify_the_focal_matrices_and_position_radius_of_the_single_complete_biquintic_cap_with_exact_fourier_edge_remainders as cert
OUT="complete-intrinsic-polar-geodesic-and-jacobi-fan-on-the-canonical-gamma20-cap"
def dot(x,y):return np.einsum("...i,...i->...",x,y)

def rates(C,s,Y,more=False):
    u,p,L,J,P=Y.T
    W=C.field(np.full(len(u),s),u);A,B=W[:,1],W[:,2]
    a,b,c=dot(A,A),dot(A,B),dot(B,B);det=a*c-b*b
    if min(det)<=0:raise ArithmeticError("nonregular physical chart")
    vel=A+p[:,None]*B;speed=np.sqrt(dot(vel,vel))
    acc=W[:,3]+(2*p)[:,None]*W[:,4]+(p*p)[:,None]*W[:,5]
    f,g=dot(A,acc),dot(B,acc);cs=(c*f-b*g)/det;ct=(a*g-b*f)/det
    n=np.cross(B,A)/np.sqrt(det)[:,None]
    K=(dot(n,W[:,3])*dot(n,W[:,5])-dot(n,W[:,4])**2)/det
    out=np.stack((p,p*cs-ct,-speed,-speed*P,speed*K*J),axis=1)
    if not np.all(np.isfinite(out)) or np.max(abs(p))>400:raise ArithmeticError("outgoing ray became nontransverse to a material circle")
    if more:
        # fixed s angular ray Jacobian and first variation of length for fixed material endpoints
        jac=J*speed/np.sqrt(det);kn=dot(acc,n)/(speed*speed)
        return out,dict(jac=jac,kn=kn,nu=n,v=speed,point=W[:,0])
    return out

def fourth(C,s,y,h):
    k1=rates(C,s,y);k2=rates(C,s+h/2,y+h*k1/2);k3=rates(C,s+h/2,y+h*k2/2)
    k4=rates(C,s+h,y+h*k3);return y+h*(k1+2*k2+2*k3+k4)/6

def fan(C,n,substeps):
    phi=np.arange(n)*2*np.pi/n;rad=C.flat*(C.S-C.s[-1])
    Y=np.stack((phi,np.zeros(n),np.full(n,rad),np.full(n,rad),np.ones(n)),axis=1)
    ss=C.s[::-1];v=[Y.copy()];jacs=[];normal_load=[];kns=[];minj=1.;mint=1.
    for i in range(len(ss)):
        s=ss[i];_,aux=rates(C,float(s),Y,True);jac,kn=aux["jac"],aux["kn"]
        minj=min(minj,float(np.min(Y[:,3]/Y[:,2])));mint=min(mint,float(jac.min()))
        jacs.append(jac);kns.append(kn);normal_load.append(kn[:,None]*aux["nu"]*aux["v"][:,None])
        if i+1==len(ss):break
        ends=np.linspace(s,ss[i+1],substeps+1)
        for left,right in zip(ends[:-1],ends[1:]):
            # Cached endpoints are exact input material nodes. Clamp only last-bit roundoff at a patch edge.
            h=right-left;k1=rates(C,left,Y);k2=rates(C,left+h/2,Y+h*k1/2)
            k3=rates(C,left+h/2,Y+h*k2/2);k4=rates(C,right,Y+h*k3)
            Y=Y+h*(k1+2*k2+2*k3+k4)/6
        v.append(Y.copy())
    Z=np.array(v);jacs=np.array(jacs);load=np.array(normal_load);kns=np.array(kns)
    mode=np.fft.fftfreq(n)*n;periodic=Z[:,:,0]-phi[None,:]
    derivative=1+np.fft.ifft(np.fft.fft(periodic,axis=1)*(1j*mode)[None,:],axis=1).real
    L=Y[:,2];bound=(max(L)**2-min(L)**2)/(max(L)**2+min(L)**2)
    rr=np.linspace(rad+.005,min(L)-.005,181)
    JJ=np.column_stack([np.interp(rr,Z[:,k,2],Z[:,k,3]) for k in range(n)])
    a=JJ.min(axis=1);b=JJ.max(axis=1);width=(b*b-a*a)/(a*a+b*b)
    info=dict(angles=n,steps_per_defining_radial_cell=substeps,min_jacobi_ratio=minj,min_material_ray_jac=mint,
              endpoint_length_range=[float(L.min()),float(L.max())],peak_length_based_relative_error=float(bound),
              endpoint_angle_displacement=float(abs(Y[:,0]-phi).max()),
              endpoint_material_jac_range=[float(jacs[-1].min()),float(jacs[-1].max())],
              endpoint_angular_derivative_crosscheck=float(abs(jacs[-1]-derivative[-1]).max()),
              complete_jacobian_crosscheck=float(abs(jacs-derivative).max()),
              peak_parallel_jacobi_relative_error=float(width.max()),parallel_distance_at_peak=float(rr[np.argmax(width)]),
              maximum_material_angular_slope=float(abs(Z[:,:,1]).max()),actual_geodesic_normal_curvature=float(abs(kns).max()))
    return Z,jacs,load,info

def main():
    start=time.perf_counter();[f]=list(Path("canonical").rglob(cert.OUT+".npz"))
    with np.load(f) as a:C=quilt.Canonical(a["s"],a["jet"],a["hard"],float(a["tip"]),float(a["flat"]),float(a["S"]))
    coarse,j0,_,summary0=fan(C,64,1)
    print("COARSE GEODESIC AND JACOBI FAN",json.dumps(summary0),flush=True)
    fine,j1,load,summary=fan(C,128,3)
    delta=np.max(abs(coarse-fine[:,::2]),axis=(0,1))
    rep=dict(complete=True,canonical_run=48304160070,coarse=summary0,fine=summary,coarse_fine_state_differences=delta.tolist(),
             material_order="angle, dangle/ds, physical arclength from pole, transverse Jacobi length, Jacobi arclength derivative",
             seconds=time.perf_counter()-start)
    Path(OUT+".json").write_text(json.dumps(rep,separators=(",",":"),allow_nan=False))
    np.savez_compressed(OUT+".npz",s=C.s[::-1],launch_angle=np.arange(128)*2*np.pi/128,polar_state=fine,
                        material_ray_jacobian=j1,fixed_endpoint_world_length_load=load)
    print("ENTIRE ACTUAL SPATIAL CAP GEODESIC AND JACOBI FAN",json.dumps(rep),flush=True)
if __name__=="__main__":main()
