"""Solve every zero through fifth whole-sphere Cartesian strain with stable
two-point polar transfer on an actual sixth-line-controlled pocket.
"""
import json,os
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq,newton
from scipy.linalg import solve_banded
import pocket as pocket
from fifth import Site

RANGES={"b":(1.6,2.),"c":(2.,2.4)}
def design_for(tag,b,n,cut):
    frac,up,down=pocket.SPEC[tag]
    p2,d2=pocket.line(2,frac,b,up,down)
    p6,d6=pocket.line(6,frac,b,up,down)
    def primary(J):return pocket.mismatch(2,J,p2,frac)
    J=newton(primary,.99,x1=1.02,tol=4e-13,maxiter=18)
    state,inners=pocket.core(J,n)
    xe,H,R,c=pocket.ext(J,state);xp=np.sqrt(1-frac**2)
    target=pocket.mismatch(6,J,p6,frac)
    if not n:return J,target,None
    parts=[]
    for z,r,rp,a,ap,h,hp,Q in inners:
        lam=cumulative_simpson(R**2/(H*r*r),x=z,initial=0.)
        parts.append((lam,z,r,rp,a,ap,Q))
    ce=np.arctanh(xe);cp=np.arctanh(xp)
    xi=np.linspace(ce,cp,2*n+1);x=np.tanh(xi);r=R/np.cosh(xi);z=c+H*x
    rp=-R*x/(H/np.cosh(xi));dz=H/np.cosh(xi)**2
    c6=np.cosh(2*(xi-cp));s6=np.sinh(2*(xi-cp))
    vv=c6*p2[0]+.5*s6*p2[1];vd=2*s6*p2[0]+c6*p2[1]
    scale=state[2]*R**2/(H*r[0]*vv[0])
    a=scale*H*r*vv/R**2;ap=scale*H*(rp*vv+r*vd/dz)/R**2
    parts.append((xi-xi[0],z,r,rp,a,ap,-1/dz**2))
    z0=z[-1]
    for j,(lo,hi) in enumerate(((0.,up),(up,up+down))):
        y=np.linspace(lo,hi,2*n+1);r=R*frac*np.exp(-y)
        x=np.sqrt(1-(r/R)**2);p,dp=pocket.pocket(y,b,up,down);mu=1/x**2-dp/p
        slope=-H*r*p/(R**2*x);z=z0+cumulative_simpson(-r*slope,x=y,initial=0.)
        z0=z[-1];rp=1/slope
        f,fy=d2[j](y)
        a=scale*slope*(-fy-4*f)/3
        ap=scale*fy/r
        lam=cumulative_simpson(p/x,x=y,initial=0.)
        parts.append((lam,z,r,rp,a,ap,-mu/(r*r*slope*slope)))
    cc=z0-H*x[-1];xi0=np.arctanh(x[-1]);ae=a[-1];re=r[-1]
    xi=np.linspace(xi0,xi0+cut,4*n+1);x=np.tanh(xi);r=R/np.cosh(xi)
    z=cc+H*x;dz=H/np.cosh(xi)**2;rp=-R*x/(H/np.cosh(xi))
    a=ae*r*np.exp(-2*(xi-xi0))/re;ap=a*(-x-2)/dz
    parts.append((xi-xi0,z,r,rp,a,ap,-1/dz**2))
    offset=0.;arr=[]
    for j,part in enumerate(parts):
        lam,*q=part;sl=slice(1,None) if j else slice(None)
        arr.append(np.array([lam[sl]+offset]+[v[sl] for v in q]));offset+=lam[-1]
    combined=np.concatenate(arr,axis=1)
    return J,target,(H,R,cc,combined,polar_sixth(tag,b,J,n,cut,inners,xe,H,R,p6,d6))

def polar_sixth(tag,b,J,n,cut,inners,x0,H,R,par,dense):
    frac,up,down=pocket.SPEC[tag];j=6
    cp=np.arctanh(np.sqrt(1-frac*frac));ce=np.arctanh(x0)
    Ue,Ve=pocket.transport(j,ce-cp,par)
    # Construct the pole-normalized homogeneous line independently of
    # the inhomogeneous boundary mesh and of the physical axial scale.
    second=[];g=[0.,1.]
    for seg,(t,r,rp,a,ap,h,hp,q) in enumerate(inners):
        lo,hi=t[0],t[-1]
        def rhs(z,X):
            v=(z-lo)/(hi-lo)
            pot=0 if seg==0 else pocket.ease(v) if seg==1 else 1 if seg==2 else 1-(1+J)*pocket.ease(v)
            return [X[1],-35*pot*X[0]]
        gs=pocket.ivp(rhs,(lo,hi),g)(t);g=gs[:,-1]
        second.append(gs)
    r=inners[-1][1][-1];rp=inners[-1][2][-1]
    h=inners[-1][5][-1];hp=inners[-1][6][-1]
    ae=r*Ue;ap=rp*Ue+r*Ve/(H*(1-x0*x0))
    c=ae*g[1]-ap*g[0];d=h*ap-hp*ae
    vr=[];wr=[]
    for (t,r,rp,a,ay,h,hp,q),(g,gp) in zip(inners,second):
        am=c*h+d*g;dm=c*hp+d*gp
        vr.append(am/r);wr.append(H/R**2*(dm*r-rp*am))
    xi=np.linspace(ce,cp,2*n+1);cs=np.cosh(j*(xi-cp));sn=np.sinh(j*(xi-cp))
    vr.append(cs*par[0]+sn*par[1]/j)
    wr.append(j*sn*par[0]+cs*par[1])
    for i,(lo,hi) in enumerate(((0.,up),(up,up+down))):
        y=np.linspace(lo,hi,2*n+1);xx=np.sqrt(1-frac**2*np.exp(-2*y));p,_=pocket.pocket(y,b,up,down)
        f,fy=dense[i](y);u=p*(fy+j*j*f)/((j*j-1)*xx)
        vr.append(u);wr.append(fy+xx*u/p)
    tau=np.linspace(0,cut,4*n+1);ut=vr[-1][-1]*np.exp(-j*tau)
    vr.append(ut);wr.append(-j*ut)
    join=lambda arr:np.concatenate([a if i==0 else a[1:] for i,a in enumerate(arr)])
    return join(vr),join(wr)

def through(word,k,order):
    H0,R,cc,geom,six=word
    lam,z,r,r0,a,ap0,Q=geom;H=H0/k;rp=k*r0
    i=Site(z/k,r,rp,a,k*ap0,None)
    U=Q*r**4*H0**2/R**4
    mid=(lam[:-1]+lam[1:])/2
    Um=CubicSpline(lam,U)(mid)
    h=np.diff(lam)[:,None,None]
    trace={}
    for n in range(2,order+1):
        js=list(range(2*(n%2),2*n+1,4));i.source(n,32,js)
        row={}
        for j in js:
            if j==0:
                i.setfield(n,0,None,None);continue
            p,_,_,e=i.sources[j]
            g=H*e/R**2
            f=np.array([g,-j*j*H**2*r*r*p/R**4]).T
            f0=f[:-1];f1=f[1:];fm=CubicSpline(lam,f,axis=0)(mid)
            def matrix(U):
                z=np.zeros((len(U),2,2));z[:,0,1]=1;z[:,1,0]=-j*j*U
                return z
            L=matrix(U[:-1]);M=matrix(Um);N=matrix(U[1:]);eye=np.eye(2)[None,:,:]
            cl=-eye-h/6*(L+2*M+h/2*(M@L));cr=eye-h/6*(N+2*M-h/2*(M@N))
            rhs=h[:,:,0]/6*(f0+4*fm+f1+h[:,:,0]/2*np.einsum("nij,nj->ni",M,f0-f1))
            index=np.arange(len(mid));bands=np.zeros((5,2*len(lam)));rhs0=np.zeros(2*len(lam))
            rhs0[1:-1]=rhs.ravel()
            for di in (0,1):
                rowix=2*index+1+di
                for dj in (0,1):
                    col=2*index+dj
                    bands[2+rowix-col,col]=cl[:,di,dj]
                    bands[2+rowix-col-2,col+2]=cr[:,di,dj]
            if j in (2,6):bands[2,0]=1. # normalized higher resonant coefficient zero
            else:bands[1,1]=1.     # mirror requires this derivative zero
            bands[3,-2]=j;bands[2,-1]=1.
            sol=solve_banded((2,2),bands,rhs0).reshape(-1,2)
            v,w=sol.T
            correction=0.
            if j==6:
                vr,wr=six;correction=-w[0]/wr[0]
                v=v+correction*vr;w=w+correction*wr
            flow=rp*v+R*R*w/(H*r)
            row[j]=[float(w[0]),float(v[0]),float(max(abs(v))),float(correction)]
            if n==order and j==2:break
            i.setfield(n,j,r*v,flow)
        trace[n]=row
    d=2*max(max(np.hypot(r,z/k)),(cc+H0)/k)
    C=max(max(abs(k*k*Q*r)/(1+rp*rp)**1.5),max(1/(r*np.sqrt(1+rp*rp))),H/R**2)
    return dict(trace=trace,D=d,C=C,CD=C*d)

def main():
    tag=os.environ["SCIENCE_INPUT"];records=[];cache={}
    def m6(b):
        if b not in cache:cache[b]=design_for(tag,b,0,0)[:2]
        return cache[b][1]
    critical=brentq(m6,*RANGES[tag],xtol=5e-15,maxiter=75)
    for target in (-.04,-.005,-.0001,-.000001,.000001,.0001,.005,.04):
        item=dict(tag=tag,target=target,levels=[]);records.append(item)
        try:
            b=critical+target
            item.update(beta=b,critical=critical,witness=m6(b))
            for n,cut in ((76,3.6),(150,4.7),(260,5.5)):
                J,m,word=design_for(tag,b,n,cut)
                def coeff(k):return through(word,k,3)["trace"][3][2][0]
                lo,hi=1.28,2.14
                fa,fb=coeff(lo),coeff(hi)
                if fa*fb>=0:
                    result=dict(guard="no cubic bracket",endpoint=[fa,fb])
                else:
                    k=brentq(coeff,lo,hi,xtol=1e-10)
                    result=through(word,k,5);result.update(k=k,J=J)
                    print("REGULAR_POLAR_FIFTH",tag,target,b,n,k,result["D"],result["CD"],
                          result["trace"][3][6],result["trace"][5][2],flush=True)
                item["levels"].append(result)
        except (ValueError,RuntimeError,ZeroDivisionError,np.linalg.LinAlgError) as error:
            item["guard"]=str(error)
        Path("matched.json").write_text(json.dumps(records,allow_nan=False)+"\n")
        print("REGULAR_POLAR_DONE",tag,target,item.get("guard","full"),flush=True)
if __name__=="__main__":main()
