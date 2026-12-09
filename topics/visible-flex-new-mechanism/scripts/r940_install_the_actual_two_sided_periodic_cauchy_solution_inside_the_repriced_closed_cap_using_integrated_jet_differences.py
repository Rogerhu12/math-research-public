"""Evaluate one complete closed position with its true Gauss-Codazzi subcollar and a C2 transition to the returned physical sphere."""
from pathlib import Path
from fractions import Fraction
import json,time
import numpy as np
import r940_attach_the_new_exact_intrinsically_rotational_circle_data_to_both_sides_of_the_actual_seventy_fifth_gamma20_world as ed

OUT="actual-closed-cap-with-the-installed-two-sided-exact-gram-periodic-band"

def spectral_derivative(x):
    n=len(x);f=np.fft.rfft(x,axis=0);v=np.arange(len(f),dtype=float);v[-1]=0.
    return np.fft.irfft(f*(1j*v).reshape((-1,)+(1,)*(x.ndim-1)),n=n,axis=0)

def primitive(f,h):
    # Includes every intermediate location. On each pair use its interpolating parabola.
    z=np.zeros_like(f);a,b,c=f[:-2:2],f[1::2],f[2::2]
    full=h*(a+4*b+c)/3
    z[2::2]=np.cumsum(full,axis=0)
    z[1::2]=z[:-2:2]+h*(5*a+8*b-c)/12
    return z

def plateau(s,width):
    # 1 on the central third, 0 outside the outer two thirds; exact global C2 join.
    x=np.abs(s)/width;t=np.clip(3*x-1.,0.,1.);cp=30*t*t*(1-t)**2
    ch=1-t*t*t*(10-15*t+6*t*t);cs=-cp*3*np.sign(s)/width
    css=-60*t*(1-t)*(1-2*t)*9/width**2
    return ch,cs,css

def side(w,x,shoulder,curve,C0,K,width,n,steps,sign,return_complete=False):
    theta=np.arange(n)*2*np.pi/n
    gam=ed.exact.raw(curve,theta,0,1)
    e,N,c,b,speed,*_=ed.exact.data(curve,theta)
    v=speed[0,:,0];up=v/C0;upp=speed[1,:,0]/C0;T=gam[1]/v[:,None]
    e0=e[0];n0=N[0];b0=b[0,:,0];cc=c[0,:,0]
    kg=float(ed.exact.KG);lam0=np.sqrt(-K);Q0=np.stack(((b0+lam0)/cc,(b0-lam0)/cc),axis=1)
    fr=np.column_stack((e0,T,n0));size=len(fr)
    def values(s,Y):
        q=Y[:,:2]+Q0;E,TV,NM=np.split(Y[:,2:11]+fr,3,axis=1)
        C=C0*(1-kg*s-K*s*s/2);Cp=C0*(-kg-K*s);tau=Cp/C
        lam=np.sqrt(-K*C0/C);c=2*lam/(q[:,0]-q[:,1]);b=c*q.mean(axis=1);a=c*q[:,0]*q[:,1]
        return q,E,TV,NM,C,Cp,tau,a,b,c
    def rhs(s,Y):
        q,E,TV,NM,C,Cp,tau,a,b,c=values(s,Y)
        dq=spectral_derivative(q)*(C0/(C*v))[:,None];p,m=q.T
        qp=m*dq[:,0]-tau*(m+p*p*m+(p-m)/4)
        qm=p*dq[:,1]-tau*(p+m*m*p-(p-m)/4)
        return np.column_stack((qp,qm,a[:,None]*NM,b[:,None]*NM,-a[:,None]*E-b[:,None]*TV,E))
    grid=sign*width*np.arange(steps+1)/steps;dt=grid[1]
    yy=np.zeros((size,14));zs=[];diff=[];rings=[];metrics=[];frame=[]
    for i,s in enumerate(grid):
        if i:
            t=grid[i-1];k1=rhs(t,yy);k2=rhs(t+dt/2,yy+dt*k1/2)
            k3=rhs(t+dt/2,yy+dt*k2/2);k4=rhs(t+dt,yy+dt*k3);yy+=dt*(k1+2*k2+2*k3+k4)/6
        q,E,TV,NM,C,Cp,tau,a,b,c=values(s,yy)
        phys=np.stack((gam[0]+yy[:,11:],E,(C*up)[:,None]*TV,a[:,None]*NM,
              up[:,None]*(Cp*TV+(C*b)[:,None]*NM),
              (C*upp)[:,None]*TV+(up*up)[:,None]*(-C*Cp*E+(C*C*c)[:,None]*NM)),axis=1)
        if sign>0:base=ed.reference(w,x,np.full(n,s),theta)
        else:base=shoulder.field(np.full(n,shoulder.S+s),theta)
        d=phys[:,3:]-base[:,3:];diff.append(d);rings.append(base)
        D=np.stack((E,TV,NM),axis=1);frame.append(float(np.max(abs(D@D.swapaxes(1,2)-np.eye(3)))))
        HH=np.stack((E,phys[:,2]/(C*up)[:,None]),axis=1);GG=HH@HH.swapaxes(1,2)
        metrics.append(float(np.max(abs(GG-np.eye(2)))))
        if i in (0,steps//3,steps//2,2*steps//3,steps):zs.append(np.column_stack((q,yy[:,11:],E,TV,NM)))
    base=np.array(rings);diff=np.array(diff)
    # To prevent loss of about 18 digits, recover F_CK-F_base by integrating true
    # second derivative differences in s from the exactly shared position and first jet.
    ds=primitive(diff[:,:,0],dt);du=primitive(diff[:,:,1],dt)
    pos=grid[:,None,None]*ds-primitive(grid[:,None,None]*diff[:,:,0],dt)
    ch,cs,css=plateau(grid,width);ch=ch[:,None,None];cs=cs[:,None,None];css=css[:,None,None]
    out=base.copy()
    out[:,:,0]+=ch*pos;out[:,:,1]+=ch*ds+cs*pos;out[:,:,2]+=ch*du
    out[:,:,3]+=ch*diff[:,:,0]+2*cs*ds+css*pos
    out[:,:,4]+=ch*diff[:,:,1]+cs*du;out[:,:,5]+=ch*diff[:,:,2]
    G,N,kv,ar=ed.neck.prices(out);idx=np.argmax(abs(kv));ii=np.unravel_index(idx,kv.shape)
    tangent=out[:,:,[1,2]];GG=tangent@tangent.swapaxes(-1,-2)
    C=C0*(1-kg*grid-K*grid*grid/2)
    scl=np.ones((len(grid),n,2));scl[:,:,1]=C[:,None]*up
    GG=GG/(scl[:,:,:,None]*scl[:,:,None,:])
    ev=np.linalg.eigvalsh(GG)
    delta=np.max(abs(diff),axis=(0,1,3))
    record=dict(angular_points=n,radial_steps=steps,physical_signed_width=sign*width,
        full_registered_band_and_transition_relative_gram=float(abs(ev-1).max()),
        full_bicollar_and_true_band_observed_max_focal=float(1.01*abs(kv).max()),
        finite_worst_signed_s_u=[float(grid[ii[0]]),float(theta[ii[1]])],
        observed_max_difference_GC_minus_bicollar_second_jets=delta.tolist(),
        maximum_recovered_position_gap=float(np.max(np.linalg.norm(pos,axis=-1))),
        maximum_formula_frame_error=max(frame),whole_GC_frame_gram_work=max(metrics))
    if return_complete:
        delta_radial=np.stack((ch*pos,ch*ds+cs*pos,ch*diff[:,:,0]+2*cs*ds+css*pos),axis=2)
        return record,delta_radial
    return record,out[[0,steps//3,steps//2,2*steps//3,steps]],np.asarray(zs)

def main():
    start=time.perf_counter();w,H,x,q0,q1,q,h,reg=ed.restore();sh,cfg=ed.sleeve()
    [f]=list(Path("directed-circle").rglob("*.json"));[fc]=list(Path("true-focal").rglob("*.json"))
    [wc]=list(Path("actual-corrected-world").rglob("*.json"));bridge=json.loads(wc.read_text())
    proof=json.loads(f.read_text());radius=json.loads(fc.read_text());width=float(Fraction(radius["entire_two_sided_true_GC_focal_half_width"]))
    K=Fraction(proof["gauss_rational"]);C=ed.actual_rim();jet=ed.exact.Edge(C,K);clock=ed.Clock(C)
    shoulder=ed.Corrected(sh,jet,sh.S);w.C=ed.Corrected(w.C,jet);sums=[];cache={};old={}
    for n,m in ((2048,12),(4096,24)):
        for sign in (-1,1):
            rec,world,st=side(w,x,shoulder,C,clock.radius,float(K),width,n,m,sign)
            if sign in old:
                rec["independent_grid_max_jet_change"]=np.max(abs(world[:,::2]-old[sign]),axis=(0,1,3)).tolist()
            old[sign]=world;cache[str(sign)+"_world"]=world;cache[str(sign)+"_state"]=st
            sums.append(rec);print("TRUE GC INSTALLED IN THE SINGLE CLOSED WORLD",json.dumps(rec,separators=(",",":")),flush=True)
            Path(OUT+".json").write_text(json.dumps(dict(analytic=radius,physical_parent=48367203778,completed_grids=sums),separators=(",",":")))
    np.savez_compressed(OUT+".npz",**cache,phase_dimensionless=width,complete_widths=np.array([0,1/3,1/2,2/3,1])*width)
    result=dict(physical_parent=48367203778,strict_analytic_focal=radius,actual_registered_caps_parent_price=bridge["actual_gram_149_248"],
        completed_grids=sums,seconds=time.perf_counter()-start)
    Path(OUT+".json").write_text(json.dumps(result,separators=(",",":"),allow_nan=False))
if __name__=="__main__":main()
