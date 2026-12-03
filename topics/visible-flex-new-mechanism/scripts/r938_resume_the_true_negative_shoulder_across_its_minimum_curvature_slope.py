"""Resume a saved true half-length shoulder and measure its transported curvature thresholds.

This entry never recreates the inlet or the previous t<=1/2 development. The
whole angular minimum after 0.90 is a numerical read, separate from the strict
continuum comparison for this very material.
"""
import argparse
from collections import deque
import hashlib
import json
from pathlib import Path
import time
import traceback

import numpy as np
from scipy.signal import resample
import r938_true_mild_negative_shoulder_outlet_for_the_mixed_polar_cap as base


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def quantities(t,y):
    p,v,a=base.profile(t);q=np.sqrt(a/p)
    L,M=y[:,0],y[:,1];m=M/p**2
    if np.min(L)<=0 or np.max(abs(m))>=q or not np.isfinite(y).all():
        raise ArithmeticError("The computed continuation lost the positive hyperbolic chart")
    r=(1+m/q)/L;s=(1-m/q)/L;n=(p*m*m-a)/L
    return p,v,a,q,L,m,n,r,s


def rhs(t,y):
    # Independent of the finite inlet solver's arbitrary L>.05 chart floor.
    p,v,a,q,L,m,n,r,s=quantities(t,y)
    enlarged=resample(y[:,:2],3*len(y)//2,axis=0)
    dense=quantities(t,enlarged)
    nf=resample(dense[6],len(y),axis=0)
    e,T,N=y[:,3:6],y[:,6:9],y[:,9:12]
    out=np.empty_like(y)
    out[:,0]=base.derivative(m)+v*nf
    out[:,1]=p*base.derivative(nf)
    out[:,2]=p*nf
    out[:,3:6]=m[:,None]*N;out[:,6:9]=nf[:,None]*N
    out[:,9:12]=-m[:,None]*e-nf[:,None]*T;out[:,12:15]=T
    return out,q*float(max(np.max(dense[7]),np.max(dense[8])))


def thresholds(t,z):
    p,v,_,q,L,m,_,r,s=quantities(t,z)
    hr=v*v+r**-2;hs=v*v+s**-2
    imin,jmin=np.unravel_index(np.argmin(np.stack((hr,hs))), (2,len(z)))
    beta=np.sqrt(v*v+np.min(L/(1+abs(m)/q))**2)
    return np.column_stack((hr,hs)),dict(beta=float(beta),max_effective=float(np.sqrt(max(hr.max(),hs.max()))),
        beta_minus_inlet=float(beta-base.K_LOW),minimum_component=int(imin),minimum_node=int(jmin),
        maximum_abs_ratio_m_over_q=float(np.max(abs(m)/q)),min_L=float(min(L)),max_L=float(max(L)),
        sampled_next_midpoint_slope=float((base.K_LOW+beta)/2))


def observations(t,y,u):
    D=base.derivative
    p,v,a,q,L,m,n,r,s=quantities(t,y)
    e,T,N,X=[y[:,j:j+3] for j in (3,6,9,12)]
    er=np.column_stack((np.cos(u),np.sin(u)));et=np.column_stack((-np.sin(u),np.cos(u)))
    Su=L[:,None]*et+(p*v*m)[:,None]*er;S=base.periodic_primitive(Su)
    area=float(np.pi*np.mean(S[:,0]*Su[:,1]-S[:,1]*Su[:,0]))
    rate=float(-2*np.pi*(1+p*a-v*v)*np.mean(np.sum(S*et,axis=1)*m))
    GW=[D(X)-p*e,D(e)+v*T-L[:,None]*N,D(T)-v*e-p*m[:,None]*N,D(N)+L[:,None]*e+p*m[:,None]*T]
    h,read=thresholds(t,y)
    read.update(t=float(t),p=float(p),slope=float(v),area_plus_pi_slope_sq=area+np.pi*v*v,work_rate=rate,
                area_primitive_closure=float(np.linalg.norm(np.mean(Su,axis=0))),
                W_u_minus_M=float(np.max(abs(D(y[:,2])-y[:,1]))),
                independent_angular_GW=[float(np.linalg.norm(z,axis=1).max()) for z in GW],
                maximum_angular_speed=float(q*max(np.max(r),np.max(s))),
                upper_quarter_spectral_coefficients=(np.max(abs(np.fft.rfft(y[:,:2],axis=0)[3*len(y)//8:]),axis=0)/len(y)).tolist())
    return read


def independent(t,history,h):
    """Two radial strides on the final equispaced block. All normals and all six X-jets are physical."""
    y=history[-1];X=y[:,12:15];Xu=base.derivative(X);Xuu=base.derivative(Xu)
    out=[]
    for st in (1,2):
        dt=st*h
        states=[history[-1-j*st] for j in range(5)]
        d=[z[:,12:15]-X for z in states]
        Xt=(-48*d[1]+36*d[2]-16*d[3]+3*d[4])/(12*dt)
        Xtt=(-104*d[1]+114*d[2]-56*d[3]+11*d[4])/(12*dt**2)
        Xtu=base.derivative(Xt)
        N=np.cross(Xt,Xu);det=np.sum(N*N,axis=1)
        if np.min(det)<=1e-16:raise ArithmeticError("An actual differentiated outlet position lost rank")
        N=N/np.sqrt(det)[:,None]
        dot=lambda a,b:np.sum(a*b,axis=1)
        E,F,G=dot(Xt,Xt),dot(Xt,Xu),dot(Xu,Xu)
        Btt,Btu,Buu=dot(N,Xtt),dot(N,Xtu),dot(N,Xuu)
        Kg=(Btt*Buu-Btu**2)/det;mean=(G*Btt+E*Buu-2*F*Btu)/(2*det)
        kmax=abs(mean)+np.sqrt(np.maximum(0.,mean*mean-Kg))
        zt=Xt[:,2];zu=Xu[:,2]
        den=zt*zt*G+zu*zu*E-2*zt*zu*F
        regular=den>1e-12
        kh=np.divide(zt*zt*Buu+zu*zu*Btt-2*zt*zu*Btu,den,out=np.zeros_like(den),where=regular)
        hp=[thresholds(t-j*dt,zz)[0] for j,zz in enumerate(states)]
        hdot=(25*hp[0]-48*hp[1]+36*hp[2]-16*hp[3]+3*hp[4])/(12*dt)
        p,v,a,q,L,m,n,r,s=quantities(t,y)
        # A=(log(p^2q))_tau; here p''=12 c t^2 on every resumed point.
        A=(1.5*v/p+1/t)/q;B=p*v*q
        weight=r*r*s*s/(r+s)
        c1=weight*(A/r**3+2*B/r);c2=weight*(A/s**3+2*B/s)
        hu=base.derivative(hp[0]);jump=hp[0][:,1]-hp[0][:,0]
        eqr=hdot[:,0]/q+s*hu[:,0]-c1*jump
        eqs=hdot[:,1]/q-r*hu[:,1]+c2*jump
        out.append(dict(radial_stride=st,position_Gram=[float(np.max(abs(E-1))),float(np.max(abs(F/p))),float(np.max(abs(G/p**2-1)))],
            independent_principal_peak=float(np.max(kmax)),actual_Gauss_interval=[float(min(Kg)),float(max(Kg))],
            vertical_tangent_min=float(min(zt)),minimum_normal_horizontal_length=float(np.min(np.linalg.norm(N[:,:2],axis=1))),
            minimum_horizontal_curvature_minus_point32_absK=float(min((kh-.32*abs(Kg))[regular])) if regular.any() else None,
            nonregular_horizontal_samples=int(np.count_nonzero(~regular)),transported_threshold_equation_max=[
                float(np.max(abs(eqr))),float(np.max(abs(eqs)))],
            minimum_normal_agreement=float(np.min(np.sum(N*y[:,9:12],axis=1)))))
    return out


def advance(left,right,y,cfl,limit):
    # Roll back only the current *new* short block on a failed trial. The final
    # nine equispaced positions allow an independent endpoint derivative check.
    n=len(y);width=right-left
    _,speed=rhs(left,y)
    count=max(10,int(np.ceil(1.15*width*n*speed/(2*np.pi*cfl))))
    tried=[]
    while True:
        if count>limit:raise ArithmeticError("New local block exceeds the given step budget")
        dt=width/count;z=y.copy();old=deque([z.copy()],maxlen=9);peak=0.
        try:
            for j in range(count):
                t=left+j*dt
                k1,s1=rhs(t,z);k2,s2=rhs(t+dt/2,z+dt*k1/2)
                k3,s3=rhs(t+dt/2,z+dt*k2/2);k4,s4=rhs(t+dt,z+dt*k3)
                peak=max(peak,s1,s2,s3,s4)
                if dt*n*peak/(2*np.pi)>cfl:raise ArithmeticError("CFL changed inside the current block")
                z+=dt*(k1+2*k2+2*k3+k4)/6
                if j>=count-9:old.append(z.copy())
            quantities(right,z)
            return z,old,dt,count,tried
        except ArithmeticError as error:
            tried.append(dict(steps=count,reason=repr(error)));count*=2


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ("config","parent","out"):ap.add_argument("--"+name,type=Path,required=True)
    ap.add_argument("--state",type=Path,required=True,action="append")
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());src=json.loads(a.parent.read_bytes())
    if sha(a.parent)!=cfg["antecedent_summary_sha256"]:raise ValueError("Different upper/lower parent summary")
    if src["source_sha256"]!=cfg["antecedent_entry_sha256"]:raise ValueError("Different true shoulder/bridge entry")
    levels=cfg["resumed_levels"]
    if len(levels)!=len(a.state):raise ValueError("One full original outlet is required for each actual level")
    root=a.out;root.mkdir(parents=True,exist_ok=True);started=time.perf_counter_ns()
    doc=dict(status="entered",source_sha256=sha(__file__),parent_summary_sha256=sha(a.parent),levels=[],
        no_inlet_reintegration=True,global_position_or_reach_on_the_new_part_proven=False)
    def save():
        doc["elapsed_ns"]=time.perf_counter_ns()-started
        p=root/"partial.json";p.write_text(json.dumps(doc,allow_nan=False)+"\n");p.replace(root/"summary.json")
    save()
    try:
        for cfgrow,fpath in zip(levels,a.state,strict=True):
            idx=cfgrow["antecedent_level"];an=src["levels"][idx]["lower"]
            if sha(fpath)!=cfgrow["state_sha256"] or an["checkpoint"]["sha256"]!=sha(fpath):
                raise ValueError("Unverified actual saved lower-end state")
            with np.load(fpath,allow_pickle=False) as z:
                if not np.array_equal(z["parameters"],[base.C,base.K_LOW,base.K_HIGH,base.EPS,base.SWITCH,base.WAIST_HALF]):
                    raise ValueError("The original mild material changed")
                u=z["u"];y=z["t500000_state"].copy();shape=z["t500000_shape"].copy()
                if y.shape!=(len(u),15) or not np.array_equal(u,2*np.pi*np.arange(len(u))/len(u)):
                    raise ValueError("Unexpected physical labels or missing frame")
            _,_,_,_,L,m,n,_,_=quantities(.5,y)
            if np.max(abs(shape-np.column_stack((L/base.profile(.5)[0],m,n))))>1e-12:
                raise ValueError("Both archived representations of the actual outlet disagree")
            row=dict(level=idx,resumed_at=.5,original_angular_count=len(u),start=observations(.5,y,u),outlets=[])
            doc["levels"].append(row);save()
            oldB=an["rows"][0]["B"];last=.5;last_rate=row["start"]["work_rate"];total_work=0.;refB=row["start"]["area_plus_pi_slope_sq"]
            tb=(base.K_LOW/(4*base.C))**(1/3)
            goals=sorted(set([.65,.8,.90,1.,tb]+[float(t) for t in cfgrow.get("additional_outlets",[])]))
            if min(goals)<=.5 or max(goals)>1.15:raise ValueError("Requested new outlet is outside this experiment")
            for end in goals:
                edges=np.linspace(last,end,max(1,int(np.ceil((end-last)/.01)))+1)
                nstep=0;retr=[]
                for aa,bb in zip(edges[:-1],edges[1:]):
                    y,hist,h,count,tr=advance(float(aa),float(bb),y,cfgrow["cfl"],cfgrow.get("max_block_steps",5000))
                    nstep+=count;retr.extend(tr)
                    rr=observations(float(bb),y,u)
                    total_work+=.5*(bb-aa)*(last_rate+rr["work_rate"]);last_rate=rr["work_rate"]
                rr["new_steps_in_segment"]=nstep;rr["local_retries"]=retr
                rr["independent_position_and_thresholds"]=independent(end,hist,h)
                rr["work_since_waist"]=rr["area_plus_pi_slope_sq"]-oldB
                rr["new_area_minus_integrated_work"]=rr["area_plus_pi_slope_sq"]-refB-total_work
                target=root/("slope-restart-%d-%d.npz"%(idx,round(end*1.e9)))
                np.savez_compressed(target,t=end,u=u,state=y,threshold_fields=thresholds(end,y)[0],
                                    parameters=[base.C,base.K_LOW,base.K_HIGH,base.EPS,base.SWITCH,base.WAIST_HALF],
                                    parent_sha256=sha(fpath))
                rr["checkpoint"]=dict(name=target.name,bytes=target.stat().st_size,sha256=sha(target))
                row["outlets"].append(rr);save()
                print("TRUE_EFFECTIVE_SLOPE_OUTLET",json.dumps(rr,allow_nan=False),flush=True)
                last=end
        doc["status"]="completed the requested actual outlets on one fixed metric from the stored half-length state";save()
    except Exception as exc:
        doc.update(status="partial",error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=="__main__":main()
