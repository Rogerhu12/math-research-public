"""March nonplanar Cauchy data on both sides of the actual curved/flat shoulder junctions."""
import argparse
import importlib
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline

import march


def table(family,j,q):
    count=2*len(family.reference[0].ks)+5
    u=2*np.pi*np.arange(count)/count
    sign=1 if j in (1,5) else -1
    rows=[]
    for block in np.array_split(q,max(1,(len(q)+23)//24)):
        x=block if sign>0 else 1-block
        data=family._jets(j,x,u,0.,family.reference,False)
        _,V,U,A,M,H=np.moveaxis(data,-2,0)
        E,G=march.dot(V,V).mean(1),march.dot(U,U).mean(1)
        Eq,Gq=2*sign*march.dot(V,A).mean(1),2*sign*march.dot(U,M).mean(1)
        Gqq=2*(march.dot(M,M)-march.dot(A,H)).mean(1)
        if np.max(abs(march.dot(V,U).mean(1)/np.sqrt(E*G)))>3e-12:
            raise ValueError("shoulder full mean has a mixed component")
        f,sp=np.sqrt(G),np.sqrt(E)
        rows.append(np.column_stack((f,sp,Gq/(2*f*sp),(Eq*Gq/E+Gq**2/G-2*Gqq)/(4*E*G),Eq/(2*sp))))
    return np.vstack(rows)


def curve(u,f,fs,a,c,phase):
    def trig(v):
        z=v+phase
        t=a*np.sin(3*z)+c*np.cos(9*z)
        d=3*a*np.cos(3*z)-9*c*np.sin(9*z)
        dd=-9*a*np.sin(3*z)-81*c*np.cos(9*z)
        return t,d,dd,np.hypot(np.cos(t),d)
    z=np.linspace(0,2*np.pi,8193)
    lengths=trig(z)[-1];lengths[-1]=lengths[0]
    arc=CubicSpline(z,lengths,bc_type="periodic").antiderivative()
    m=arc(2*np.pi)/(2*np.pi)
    v=np.interp(u,arc(z)/m,z)
    for _ in range(3):v-=(arc(v)/m-u)*m/trig(v)[-1]
    t,d,dd,q=trig(v)
    radial=np.column_stack((np.cos(v),np.sin(v),np.zeros(len(v))))
    angular=np.column_stack((-np.sin(v),np.cos(v),np.zeros(len(v))))
    axis=np.array([0.,0.,1.])
    T=np.cos(t)[:,None]*angular+np.sin(t)[:,None]*axis
    F=(-np.cos(t)[:,None]*radial-(np.sin(t)*d)[:,None]*angular+(np.cos(t)*d)[:,None]*axis)/q[:,None]
    B=np.cross(T,F)
    kappa=m/f;kg=-fs/f
    if not abs(kg)<kappa:raise ValueError("nonplanar angular curvature fails")
    h=np.sqrt(kappa**2-kg**2)
    V=kg/kappa*F+h/kappa*B
    N=h/kappa*F-kg/kappa*B
    b=-m*(np.sin(t)*(np.cos(t)**2+2*d*d)+np.cos(t)*dd)/(f*q**3)
    count=len(u);fre=np.fft.fftfreq(count)*count
    coeff=np.fft.fft(f*T,axis=0);drift=float(np.max(abs(coeff[0]))/count)
    coeff[0]=0.;coeff[count//2]=0.
    coeff[1:]/=(1j*fre[1:,None])
    P=np.fft.ifft(coeff,axis=0).real
    return np.column_stack((P,V,T,N,b,np.full(count,h))),f*f*kappa*F,drift


def solve(family,j,Y0,H0,raw,a):
    sigma=1 if j in (1,4) else -1
    extent=a.flat if sigma>0 else a.curved
    count=a.flat_steps if sigma>0 else a.curved_steps
    step=extent/count
    wave=np.fft.fftfreq(a.angular)*a.angular
    mask=abs(wave)<=a.degree+.1
    def project(z,k):
        return np.fft.ifft(np.fft.fft(z)*mask*(1j*wave)**k).real
    def rhs(Y,m):
        f,sp,fs,K,_=m;fs*=sigma
        V,T,N,b,h=Y[:,3:6],Y[:,6:9],Y[:,9:12],Y[:,12],Y[:,13]
        if h.min()<1e-5 or not np.isfinite(Y).all():raise ArithmeticError("angular curvature left positive patch")
        L=(K+b*b)/h
        return sigma*sp*np.column_stack((V,L[:,None]*N,b[:,None]*N,-L[:,None]*V-b[:,None]*T,
                    (project(L,1)-2*fs*project(b,0))/f,(project(b,1)+fs*project(L-h,0))/f))
    Y=Y0.copy();samples=[];rad=[];stop=None;seam=None
    for k in range(count+1):
        f,sp,fs,K,spp=raw[2*k]
        V,T,N,b,h=Y[:,3:6],Y[:,6:9],Y[:,9:12],Y[:,12],Y[:,13]
        if h.min()<1e-5 or not np.isfinite(Y).all():
            stop="positive angular curvature lost";break
        L=(K+b*b)/h
        if np.max((abs(L+h)+np.hypot(L-h,2*b))/2)>a.shape_stop:
            stop="principal shape cutoff";break
        if k%a.save==0 or k==count:
            rad.append(k*step);samples.append(np.stack((Y[:,:3],sigma*sp*V,sigma*spp*V+(sp**2*L)[:,None]*N)))
        if k==0:
            seam=np.stack((Y[:,:3],V,f*T,L[:,None]*N,sigma*fs*T+(f*b)[:,None]*N,H0))
        if k==count:break
        try:
            z1=rhs(Y,raw[2*k]);z2=rhs(Y+step*z1/2,raw[2*k+1])
            z3=rhs(Y+step*z2/2,raw[2*k+1]);z4=rhs(Y+step*z3,raw[2*k+2])
        except ArithmeticError as e:
            stop=str(e);break
        Y+=step*(z1+2*z2+2*z3+z4)/6
    if len(samples)<2:raise RuntimeError(("no physical radial cell",j,stop))
    return np.array(rad),np.stack(samples),seam,stop


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("reference",type=Path);p.add_argument("out",type=Path)
    p.add_argument("--target",choices=march.REFERENCES,required=True)
    p.add_argument("--angular",type=int,default=288);p.add_argument("--degree",type=int,default=36)
    p.add_argument("--held",type=int,default=503);p.add_argument("--offset",type=float,default=.3641)
    p.add_argument("--flat",type=float,default=.8);p.add_argument("--curved",type=float,default=.06)
    p.add_argument("--flat-steps",type=int,default=960);p.add_argument("--curved-steps",type=int,default=480)
    p.add_argument("--tilts",type=float,nargs="+",default=[.015,.025]);p.add_argument("--ninth",type=float,default=.0001)
    p.add_argument("--save",type=int,default=4);p.add_argument("--shape-stop",type=float,default=10.)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    g=importlib.import_module("3f95_short_waist_complete_metric_jets").Waist(reference=a.reference)
    ident,archive=march.REFERENCES[a.target]
    if g.metric_id!=ident or march.sha(a.reference)!=archive:raise ValueError("foreign reference")
    if a.flat>g.m.rf/g.m.flat-g.m.ri/g.m.flat+1e-12:raise ValueError("flat strip reaches static metric marks")
    info=dict(target=a.target,metric=ident,source=march.sha(Path(__file__)),rows=[],seams=[])
    def save():
        tmp=a.out/"receipt.tmp";tmp.write_text(json.dumps(info,allow_nan=False)+"\n");tmp.replace(a.out/"receipt.json")
    u=2*np.pi*np.arange(a.angular)/a.angular
    for n,(curved,flat) in enumerate(((0,1),(5,4))):
        tables={}
        for j,extent,steps in ((curved,a.curved,a.curved_steps),(flat,a.flat,a.flat_steps)):
            tables[j]=table(g,j,np.linspace(0,extent,2*steps+1))
        f,_,fs,K,_=tables[flat][0]
        for k,aa in enumerate(a.tilts):
            Y0,H0,drift=curve(u,f,fs,aa,a.ninth,.19*n)
            seams=[]
            for j in (curved,flat):
                rows=tables[j]
                rad,field,seam,stop=solve(g,j,Y0,H0,rows,a)
                dest=a.out/f"rim-{n}-case-{k}-chart-{j}.npz"
                tmp=dest.with_suffix(".tmp.npz");np.savez_compressed(tmp,p=rad,cartesian_jets=field);tmp.replace(dest)
                reference=march.reference_table
                try:
                    march.reference_table=table
                    detail=march.audit(g,j,rad,field,a.held,a.offset,[.01,.02,.03,.04,.06,.1,.2,.4,.6,.8])
                finally:march.reference_table=reference
                sub=rows[:2*int(round(rad[-1]/((a.flat/a.flat_steps) if j==flat else (a.curved/a.curved_steps))))+1]
                W=1-sub[:,2]**2
                row=dict(rim=n,chart=j,tilt=aa,extent=float(rad[-1]),stop=stop,archive=march.sha(dest),
                         sampled_W=[float(W.min()),float(W.max())],sampled_metric_K=[float(sub[:,3].min()),float(sub[:,3].max())],**detail)
                info["rows"].append(row);print(json.dumps(row),flush=True);save()
                seams.append(seam)
            gap=[float(np.max(abs(h))) for h in seams[0]-seams[1]]
            result=dict(rim=n,tilt=aa,signed_arclength_twojet=gap,central_tangent_mean=drift)
            info["seams"].append(result);print(json.dumps(result),flush=True);save()


if __name__=="__main__":main()
