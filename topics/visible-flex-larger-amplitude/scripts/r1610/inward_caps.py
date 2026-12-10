"""Shoot inward from an original R1604 physical cap, leaving the terminal waist free."""
import hashlib
import json
import os
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from cap_transport import Frozen, geometry_at
from physical_normal import polar


def original_normal_records(X):
    path=Path(os.environ["RUNNER_TEMP"],"polar-seed",str(X),"disk_to_normal.json")
    raw=path.read_bytes()
    hashes={3:"93d92d2086b0f64b4e01ced48522b0a36d5d942b8f9b1e7653e36b02935dc0d0",
            4:"0944f307262a81dc0f7d37e9eea79116b2919a82f340873f5117705b08e05db0"}
    if hashlib.sha256(raw).hexdigest()!=hashes[X]:raise ValueError("wrong cap parent")
    return json.loads(raw)["stages"][-1]["rows"]


def cap_second_form(f,X,q,row):
    r=1/f.profile.ode.sol(float(X))[0]
    r,k,u,w,a,a2,j,j2,up,z=(float(x[0,0]) for x in polar(f,np.array([r])))
    h=r*r*k;e=f.e;alpha=row["alpha"];C,S=np.cos(2*q),np.sin(2*q)
    def vec(x,y,z):return np.stack(np.broadcast_arrays(x,y,z),axis=-1)
    U=vec(1+e*h*a*C,-e*h*a*S/2,r*(-f.L/u+e*k*j*C))
    V=vec(-1.5*e*h*S,np.ones_like(C),-2*e*r*k*w*S/f.L)
    VV=vec(e*r*k*(a-3)*C,-e*r*k*(a+3)*S/2,-f.L/u+e*k*(j-4*w/f.L)*C)
    dot=lambda A,B:np.sum(A*B,axis=-1)
    aa,bb,cc=dot(U,U),dot(U,V),dot(V,V);det=dot(np.cross(U,V),np.cross(U,V))
    g2r=(cc*dot(VV,U)-bb*dot(VV,V))/det
    kg=(1/r-g2r)*np.sqrt(det)/(cc*np.sqrt(cc))
    speed=r*np.sqrt(cc);gxq=-u*r*r*bb;gxnorm=u*r*np.sqrt(det/cc)
    bt=-2*r*k*w*S/f.L
    ws=-alpha*bt/np.sqrt(cc)
    ccq=4*e**2*(2.25*h**2+4*(r*k*w/f.L)**2)*S*C
    wss=alpha*(4*k*w*C/(f.L*cc)+ccq*bt/(2*r*cc**2))
    co0=np.array(row["Neumann"]);co=co0[:,0]+1j*co0[:,1];freq=np.arange(1,len(co))
    waves=np.exp(1j*np.outer(q,freq))
    N=co[0].real+2*np.real(waves@co[1:])
    Ns=2*np.real(waves@(1j*freq*co[1:]))/speed
    nz=np.sqrt(1-ws**2-N**2)
    if not np.all(np.isfinite(nz)):raise ValueError("unpaid initial projection")
    T=(kg*N-wss)/nz
    M=-(Ns+kg*ws)/nz
    return np.stack((speed**2*T/r**2,(gxq*T+speed*gxnorm*M)/r**2))


def inward(f,X,order,q,field,row):
    k=np.fft.fftfreq(len(q))*len(q);mask=(abs(k)<=order)
    def proj(y):return np.fft.ifft(np.fft.fft(y,axis=-1)*mask,axis=-1).real
    def deriv(y):return np.fft.ifft(1j*k*np.fft.fft(y,axis=-1),axis=-1).real
    init=cap_second_form(f,X,q,row)
    origin=field(X)[[2,1]]
    mismatch=float(np.max(abs(init-origin)))
    if row["alpha"]==f.e:
        if mismatch>5e-6:raise ValueError(("original seed disagreement",mismatch))
        # The known initial immersion supplies its exact second form.
        init=origin
    Y=proj(init-origin)
    class Stop(Exception):pass
    def rhs(x,Y,audit=False):
        l,m,n,a,b,c,A,B,C,D,E,G=field(x);dn,dm=Y
        N=n+dn;M=m+dm
        if np.max(N)>-.00015:raise Stop("qq normal approaches zero")
        dl=(2*m*dm+dm**2-l*dn)/N
        S=l+dl;det=a*c-b*b;H=(c*S-2*b*M+a*N)/(2*det);K=(l*n-m*m)/det
        curv=np.max(abs(H)+np.sqrt(np.maximum(0.,H**2-K)))
        if not np.isfinite(curv):raise Stop("nonfinite shape")
        if curv>4.2:raise Stop("physical curvature over 4.2")
        raw=np.vstack((deriv(dm)+A*dm+B*dn+C*dl,deriv(dl)+D*dl+E*dm+G*dn))
        if audit:return (float(curv),float(np.max(abs(M))),
                         float(np.max(abs(raw-proj(raw)))),float(np.max((abs(M)+np.sqrt(abs(l*n-m*m)))/abs(N))))
        return proj(raw)
    x=float(X);steps=0;highest=0.;orig=rhs(x,Y,True);reason="free material waist"
    samples=[];last=x+1.
    while x>1e-10:
        curv,mix,loss,speed=rhs(x,Y,True)
        highest=max(highest,loss)
        if x<=last-.248:
            samples.append([x,curv,mix,loss]);last=x
        step=min(1/64,.22/(order*max(1.,speed)),x)
        accepted=False
        for check in range(10):
            try:
                j1=rhs(x,Y);j2=rhs(x-step/2,Y-step*j1/2)
                j3=rhs(x-step/2,Y-step*j2/2);j4=rhs(x-step,Y-step*j3)
                trial=Y-step*(j1+2*j2+2*j3+j4)/6
                rhs(x-step,trial,True);accepted=True;break
            except Stop as err:
                reason=str(err);step/=2
        if not accepted or step<1e-8:break
        Y=trial;x-=step;steps+=1
        if steps>=100000:reason="original finite steps";break
    lastinfo=rhs(x,Y,True);reached=x<1e-10
    if reached:reason="free material waist"
    return dict(alpha=row["alpha"],last_x=x,reached=reached,steps=steps,reason=reason,
                start_relative_to_initial=mismatch,initial_C=orig[0],final_C=lastinfo[0],
                final_mixed=lastinfo[1],largest_omitted_Codazzi_rhs=highest,
                trace=samples+[[x,*lastinfo[:3]]])


def main():
    cut,lev=os.environ["SCIENCE_INPUT"].split("_");X,order=int(cut),int(lev)
    f=Frozen();q=2*np.pi*np.arange(4*order)/(4*order)
    x=np.linspace(0.,X,X*256+1)
    field=CubicSpline(x,np.array([geometry_at(f,float(xx),q) for xx in x]),axis=0)
    err=max(np.max(abs(field(xx)-geometry_at(f,float(xx),q))) for xx in x[1::127]-.00031)
    if err>2e-6:raise ValueError("metric interpolation")
    rows=[];out=dict(cut=X,order=order,interp=float(err),rows=rows)
    for row in original_normal_records(X):
        item=inward(f,X,order,q,field,row);rows.append(item)
        print("INWARD_TRUE_CAP_SEED",X,order,item["alpha"],item["last_x"],item["reason"],
              item["final_mixed"],item["largest_omitted_Codazzi_rhs"],flush=True)
        Path("inward_caps.json").write_text(json.dumps(out,allow_nan=False)+"\n")


if __name__=="__main__":main()
