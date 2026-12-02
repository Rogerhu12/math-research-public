"""Evolve the original Gauss--Codazzi and spatial frame from a signed nonlinear support curve."""
import argparse
import json
from pathlib import Path
import numpy as np
from arc_port_jet import sha
from true_profile import TrueTurns, v as exact


def meridian(meta):
    parts=[]
    length=0.
    angle=0.
    for target,cap in zip((meta["frozen_peak"],-np.arctan2(1.,meta["physical_cut"]["backgroundSlope"])),meta["turn_caps"]):
        sign=np.sign(target-angle);duration=abs(target-angle)/(.9*cap)
        for span,curv,slope in ((.1*duration,0.,sign*cap/(.1*duration)),
                                (.8*duration,sign*cap,0.),(.1*duration,sign*cap,-sign*cap/(.1*duration))):
            parts.append((length,length+span,angle,curv,slope))
            angle+=curv*span+slope*span**2/2
            length+=span
    return parts


def profile(t,part):
    start,_,angle,k,kp=part
    x=t-start;a=angle+k*x+kp*x*x/2
    return np.sin(a),np.cos(a)*(k+kp*x)


def spectral(y,degree=None,order=0):
    n=y.shape[-1];k=np.arange(n//2+1);cf=np.fft.rfft(y,axis=-1)
    if degree is not None:cf[...,k>degree]=0.
    if order:
        cf*=((1j*k)**order)
        if n%2==0 and order%2:cf[...,-1]=0
    return np.fft.irfft(cf,n=n,axis=-1)


class EquatorialField:
    def __init__(self,frequencies,coefficients,degree,grid):
        self.degree=degree;self.grid=grid
        p=self.angles=np.arange(grid)*(2*np.pi/grid);k=frequencies;c=coefficients
        cp,sp=np.cos(p),np.sin(p)
        self.normal=np.stack((cp,sp,0*p));self.tangent=np.stack((-sp,cp,0*p))
        phase=np.outer(p,k);h=1+np.cos(phase)@c
        hp=-np.sin(phase)@(k*c)
        self.rho=1+np.cos(phase)@((1-k*k)*c)
        self.density_derivative=-np.sin(phase)@(k*(1-k*k)*c)
        assert self.rho.min()>0
        self.material=p+np.sin(phase)@((1-k*k)*c/k)
        self.gamma=h*self.normal+hp*self.tangent
        self.ez=np.zeros_like(self.normal);self.ez[2]=1.
        self.initial=np.zeros((14,grid));self.initial[1]=spectral(-1/self.rho,degree)
        self.initial[5:8]=self.ez
        self.initial[8:11]=self.tangent;self.initial[11:14]=self.normal

    def rhs(self,field,r,rp,rpp):
        M,N=field[:2];A=field[5:8];T=field[8:11];normal=field[11:14]
        L=(M*M-r*rpp)/N
        Lu,Mu=spectral(np.stack((L,M)),order=1)/self.rho
        result=np.empty_like(field)
        result[:2]=spectral(np.stack((Lu-rp*M/r,Mu+r*rp*L+rp*N/r)),self.degree)
        result[2:5]=A-self.ez
        result[5:8]=L*normal
        result[8:11]=(M/r)*normal
        result[11:14]=-L*A-(M/r)*T
        return result

    def read(self,field,s,r,rp,rpp):
        M,N=field[:2];U=field[2:5];A=field[5:8];T=field[8:11];normal=field[11:14]
        X=self.gamma+s*self.ez+U
        Xp=self.rho*self.tangent+spectral(U,order=1)
        Xpp=self.density_derivative*self.tangent-self.rho*self.normal+spectral(U,order=2)
        B=Xp/(r*self.rho)
        dot=lambda a,b:np.sum(a*b,axis=0)
        aa=dot(A,A);ab=dot(A,B);bb=dot(B,B);det=aa*bb-ab**2
        err=abs((aa+bb)/2-1)+np.hypot((aa-bb)/2,ab)
        n=np.cross(B.T,A.T).T/np.sqrt(det)
        L=(M*M-r*rpp)/N
        h0=L*dot(n,normal);h1=dot(n,spectral(A,order=1))/(r*self.rho)
        h2=dot(n,Xpp)/(r*self.rho)**2
        tr=(bb*h0-2*ab*h1+aa*h2)/det;prod=(h0*h2-h1*h1)/det
        curvature=abs(tr/2)+np.sqrt(np.maximum(0,tr**2/4-prod))
        tail=np.fft.rfft(field[:2],axis=-1)/self.grid
        frames=[X,A,r*T,L*normal,rp*T+M*normal,-r*rp*A+N*normal]
        return frames,dict(arclength=s,radius_coordinate=r,metric=float(err.max()),
            maximum_sampled_principal_curvature=float(curvature.max()),minimum_sampled_support=float(dot(n,X).min()),
            frame_compatibility=float(np.linalg.norm(B-T,axis=0).max()),gauss_denominator_upper=float(N.max()),
            last_four_MN_modes=float(2*abs(tail[:,self.degree-3:self.degree+1]).sum()))


def compare_shoulder(path,fixed,arclength,angles,stored):
    from physical_center_jet import lift
    from readback_closed_step import eval_field
    from smallcut_c2_representative import SharedJetQuintic
    with np.load(path) as z:
        k=z["knots"];odd=z["odd"];even=z["even"];core=z["core_coefficients"];m=z["core_frequencies"]
        e0=float(z["chart_E0"]);w=float(z["lift_width"]);rep=SharedJetQuintic(k,z["jets"])
        model=TrueTurns(fixed,z)
    # TrueTurns is given in the original polynomial chart. Invert its monotone physical arclength.
    s=arclength
    for _ in range(4):
        x,der,der2=model.coordinate(exact(s));s-=(float(x.mid)-arclength)/float(der.mid)
    x,der,der2=model.coordinate(exact(s));hp=float(der.mid);hpp=float(der2.mid)
    tau=np.clip(4*s/k[-1]-3,0,1);e=e0*(1-tau**3*(10-15*tau+6*tau*tau))
    ep=-120*e0*tau*tau*(1-tau)**2/k[-1];epp=-960*e0*tau*(1-tau)*(1-2*tau)/k[-1]**2
    psi=angles.copy()
    for _ in range(7):psi-=(psi-e*np.sin(2*psi)/2-angles)/(1-e*np.cos(2*psi))
    xx={}
    for j in range(0,len(psi),64):
        phases=psi[j:j+64];svec=np.array([0.,s])
        fn=lambda i,b:eval_field(rep,svec,i,phases,odd,even,False,b)
        vals={(i,b):fn(i,b) for i,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))}
        lift(svec,w,vals,lambda i,b:fn(i,b)[:,0],m,core,e0,phases)
        for ij,v in vals.items():xx.setdefault(ij,[]).append(v[:,-1].T)
    xx={k:np.concatenate(v,axis=1) for k,v in xx.items()}
    pu=1-e*np.cos(2*psi);ps=-ep*np.sin(2*psi)/2;l=ps/pu
    pss=-epp*np.sin(2*psi)/2;psp=-ep*np.cos(2*psi);ppp=2*e*np.sin(2*psi)
    ls=(pss-l*psp)/pu;lp=(psp-l*ppp)/pu
    A=(xx[1,0]-l*xx[0,1])/hp;B=xx[0,1]/pu
    S=(xx[2,0]-2*l*xx[1,1]+l*l*xx[0,2]-(ls-l*lp)*xx[0,1]-hpp*A)/(hp*hp)
    M=(xx[1,1]-l*xx[0,2]-lp*xx[0,1])/(hp*pu);N=(xx[0,2]-ppp*B)/(pu*pu)
    jets=[xx[0,0],A,B,S,M,N]
    return dict(chart_s=s,maximum_six_vector_differences=[float(np.linalg.norm(a-b,axis=0).max()) for a,b in zip(stored,jets)])


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ("definition","fixed","out"):p.add_argument("--"+key,type=Path,required=True)
    p.add_argument("--degree",type=int,default=128);p.add_argument("--grid",type=int,default=512)
    p.add_argument("--step",type=float,default=.00035);p.add_argument("--stop",type=float,default=.4)
    p.add_argument("--shoulder",type=Path);p.add_argument("--save-field",action="store_true")
    a=p.parse_args();d=json.loads(a.definition.read_bytes());fixed=json.loads(a.fixed.read_bytes())
    k=np.array(d.get("frequencies",d.get("core_frequencies")),int)
    c=np.array([float.fromhex(v) for v in d.get("frozen_coefficients",d.get("core_coefficients_hex"))])
    from fractions import Fraction
    assert 2*sum(Fraction(float(x)) for i,x in zip(k,c) if i%4==2)==Fraction(379928727087035074680815062251,1267650600228229401496703205376)
    assert a.grid>=3*a.degree+1 and a.grid%2==0
    if a.shoulder:
        with np.load(a.shoulder) as z:
            assert np.array_equal(z["core_coefficients"],c) and np.array_equal(z["core_frequencies"],k)
    field=EquatorialField(k,c,a.degree,a.grid);U=field.initial.copy()
    parts=meridian(fixed);s=0.;r=1.;count=0;rows=[]
    stops=sorted(t for t in {0.,.02,.1,.2,.25,.3,.328,.35,.38,.4,.42,.45,.47,.5,a.stop,*[v[1] for v in parts]} if 0<=t<=a.stop)
    for end in stops:
        arc=next(v for v in parts if s>=v[0]-1e-13 and end<=v[1]+1e-13)
        n=int(np.ceil((end-s)/a.step))
        if n:
            dt=(end-s)/n
            for j in range(n):
                at=s+j*dt
                s0=profile(at,arc);s1=profile(at+dt/2,arc);s2=profile(at+dt,arc)
                f0=field.rhs(U,r,*s0)
                f1=field.rhs(U+dt*f0/2,r+dt*s0[0]/2,*s1)
                f2=field.rhs(U+dt*f1/2,r+dt*s1[0]/2,*s1)
                f3=field.rhs(U+dt*f2,r+dt*s1[0],*s2)
                U+=dt*(f0+2*f1+2*f2+f3)/6;r+=dt*(s0[0]+4*s1[0]+s2[0])/6
                assert np.isfinite(U).all()
            count+=n
        s=end;frames,rec=field.read(U,s,r,*profile(s,arc));rows.append(rec)
    if a.shoulder:rows[-1]["shared_field_comparison"]=compare_shoulder(a.shoulder,fixed,s,field.material,frames)
    out=dict(source=sha(Path(__file__)),definition=sha(a.definition),fixed=sha(a.fixed),degree=a.degree,
        grid=a.grid,step=a.step,steps=count,terminal_arclength=s,rows=rows,
        scope="Numerical periodic Galerkin Gauss-Codazzi evolution of the original support, with independent differentiation of the accumulated Cartesian immersion. This is an open material collar.")
    if a.shoulder:out["comparison_shoulder"]=sha(a.shoulder)
    if a.save_field:
        path=a.out.with_suffix(".npz")
        np.savez_compressed(path,normal_angle=field.angles,material_angle=field.material,arclength=s,r=r,
            position=frames[0],Xl=frames[1],Xu=frames[2],Xll=frames[3],Xlu=frames[4],Xuu=frames[5],M=U[0],N=U[1])
        out["arrays"]=sha(path)
    a.out.write_text(json.dumps(out,indent=2,allow_nan=False)+"\n");print(rows[-1],flush=True)

if __name__=="__main__":
    main()
