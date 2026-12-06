"""Certify the continuous R517 residual of each independently selected lambda response.
Every field and bound in this file refers to the same analytic physical lock.
"""
import importlib.util
import json
import math
import sys
from pathlib import Path
from fractions import Fraction as Q
import numpy as np

here=Path(__file__).parent
def module(name):
    location=here/("2026-12-06-e68bc6c3-R487-low-schur-"+name+".py")
    spec=importlib.util.spec_from_file_location("physical_response_"+name.replace("-","_"),location)
    result=importlib.util.module_from_spec(spec);spec.loader.exec_module(result);return result
core=module("ritz-residuals");b=core.b
FEE=8e-13
def upper(x):return np.nextafter(x*(1+FEE)+1e-245,np.inf)
def norm(x):return upper(np.linalg.norm(x))
def q(x):
    if isinstance(x,(float,np.floating)):return Q.from_float(float(x))
    return Q(x)
def interval(l,r=None):
    return (q(l),q(l if r is None else r))
def plus(x,y):return x[0]+y[0],x[1]+y[1]
def neg(x):return -x[1],-x[0]
def times(x,y):
    v=[a*z for a in x for z in y];return min(v),max(v)
def divide(x,y):
    if y[0]<=0<=y[1]:raise ValueError("denominator touches zero")
    return times(x,(1/y[1],1/y[0]))
def mag(x):return max(abs(x[0]),abs(x[1]))
def to_ball(x):
    c=float((x[0]+x[1])/2);return c,float(np.nextafter(float(max(q(c)-x[0],x[1]-q(c))),np.inf))

def polar_rows(side,trace,eta,gain,D,S):
    m=len(trace)-1;j=np.arange(m+1);n=3*j
    if side==0:
        w=interval(".018315638888733",".018315638888735");ratio=interval(".998")
        d=interval("-2.103175501","-2.103175479");T=q(".001182")
    else:
        w=interval(".0097332741",".0097333034");ratio=interval(".63447",".63450")
        d=interval("-2.103269331","-2.103269319");T=q(".000140")
    wr=times(times(w,w),ratio);u=interval(".9997",1)
    rho=times(w,ratio);v=interval("2.21187621782","2.21187621803")
    g=times(gain,interval(eta)) if side else interval(0)
    tmean=divide(plus(interval(trace[0]),neg(times(times(interval(2),g),v))),times(d,d))
    wrd=times(wr,d);leading=times(divide(wrd,u),tmean)
    p0=times(divide(w,u),plus(w,times(d,rho)))
    mid,rounding=to_ball(plus(leading,times(times(interval(2),g),p0)))
    tv=sum(q("1.01")**i*(3*i)**2*abs(q(trace[i])) for i in range(1,m+1))/min(abs(wrd[0]),abs(wrd[1]))+2*mag(g)*T
    x=T/q(".989153");de=q(".000343201")*x
    mean=mag(divide(wrd,u))*(q(".0141")*tv+q(".0010")*mag(tmean)+2*mag(g)*(q(".013")*x+x*de))
    extra0=mag(wrd)*(q(".0431")*tv+q(".00027")*mag(tmean)+2*mag(g)*(q(".0315")+q(".010847")+q("1.0315")*de)*x)/3
    delta=upper(float(mean+extra0)+rounding)
    dp=n*trace;dp[0]=mid
    dm,dme=D;sm,sme=S;orient=1 if side else -1
    center=-dm@dp+orient*(sm@trace)
    rad=dme@np.abs(dp)+sme@np.abs(trace)+FEE*(np.abs(dm)@abs(dp)+np.abs(sm)@abs(trace))+1e-245
    # The true multiplier has sup|D_b|<.23 on each real cap mouth.
    return center,rad,upper(.23*delta),{"outwardMeanCenter":mid,"meanRemainder":upper(float(mean)+rounding),"nonmeanWienerRemainder":upper(float(extra0)),"trace":trace.tolist(),"g":list(map(float,g))}

def matrix_endpoint(whole,m,side):
    j=1 if side else -1
    center=whole[:,: ,0]+j*whole[:,:,1]+whole[:,:,2]
    err=whole[:,:,3]+FEE*np.sum(abs(whole[:,:,:3]),axis=-1)+1e-245
    result=[]
    for k in [0,1]:
        ball=core.moment_matrix(b.Ball([center[k][None,:]],err[k][None,:]),m,k)
        result.append((ball.c[0][0],ball.e[0]))
    return result

def certify(m,dest,clock,coeff,head):
    grid=np.array(head['grid']);anchor=int(head['anchor']);e=m+1;j=np.arange(e);weights=np.where(j,.5,1.);omega2=1+9*j*j;T=grid[-1]
    raw=np.fromfile(dest/('phase-response-m%d-lambda.bin'%m),dtype='<f8')
    y=raw[:-2].reshape(len(grid),e,1);eta,kappa=raw[-2]/16,raw[-1]
    sl,ss=b.slopes(y,grid,anchor)
    for slopes in [sl,ss]:
        mid=(slopes[anchor-1,1]+slopes[anchor,0])/2;slopes[anchor-1,1]=mid;slopes[anchor,0]=mid
    z=np.unique(np.concatenate([grid,clock[:,0],clock[:,1]]));L,R=z[:-1],z[1:];N=len(L)
    ie=np.searchsorted(grid,L,side='right')-1;ic=np.searchsorted(clock[:,0],L,side='right')-1
    if np.any(R>grid[ie+1]) or np.any(R>clock[ic,1]) or np.any(ic<0):raise ValueError('incomplete material clock')
    constant=np.zeros((N,e));variation=np.zeros_like(constant);value_err=np.zeros_like(constant)
    curr=np.zeros(e);ce=np.zeros(e);eng=np.zeros(N)
    for st in range(0,N,192):
        ix=slice(st,min(st+192,N));g=ic[ix];i=ie[ix];cl=clock[g];inside=cl[:,2].astype(int);h=R[ix]-L[ix]
        H=b.box(np.nextafter(h,-np.inf),np.nextafter(h,np.inf));tm=b.coordinates(L[ix],R[ix],cl[:,0],cl[:,1],False);tx=b.coordinates(L[ix],R[ix],grid[i],grid[i+1],True)
        yy,yp=b.hfield(y,sl,ss,grid,i,tx)[:2]
        whole=coeff[inside];v=b.compose([b.plain(whole[:,:,:,k]) for k in range(3)],b.extend(tm),whole[:,:,:,3])
        def control(start):
            return b.compose([b.plain(cl[:,start+k,None,None]) for k in range(3)],b.extend(tm),cl[:,start+3,None,None])
        dt=b.plus(b.scale(control(3),eta),control(11));gain=b.plus(b.scale(control(7),eta),control(15))
        D,S,G,V=[core.moment_matrix(core.cball(v,k),m,k) for k in range(4)]
        p=b.scale(b.plus(b.mm(D,yp),b.mm(S,yy)),-1);q0=b.scale(b.plus(b.mm(b.transpose(S),yp),b.mm(b.plus(G,V),yy)),-1)
        rows=[core.nested(core.cball(v,k).pick((slice(None),slice(0,e)))) for k in range(4,8)]
        p=b.plus(p,b.times(dt,rows[0]));qq=b.plus(q0,b.plus(b.times(gain,rows[1]),b.plus(b.times(dt,rows[2]),b.scale(rows[3],kappa))))
        value_err[ix]=qq.e[:,:,0]
        qc=b.Ball(qq.c);prim=b.primitive_from_left(qc,b.extend(b.scale(H,.5)));pp=b.plus(p,prim,-1)
        av,ae=b.average(qc);av=av[:,:,0];ae=ae[:,:,0];inc=av*h[:,None]
        err=H.e[:,None]*abs(av)+ae*(abs(h[:,None])+H.e[:,None])+FEE*abs(inc)+1e-245
        var=np.sum([abs(w[:,:,0]) for w in pp.c[1:]],axis=0)
        for z0 in range(len(h)):
            constant[st+z0]=pp.c[0][z0,:,0]-curr
            variation[st+z0]=var[z0]+pp.e[z0,:,0]+ce+FEE*(abs(curr)+abs(pp.c[0][z0,:,0])+var[z0])+1e-245
            ce=upper(ce+err[z0]+FEE*(abs(curr)+abs(inc[z0]))+1e-245);curr+=inc[z0]
        eng[ix]=((yy.norm()[:,:,0]**2*omega2+yp.norm()[:,:,0]**2)*weights).sum(axis=1)
    val=sum(q(float(v)) for v in clock[-1,7:10]);er=q(float(clock[-1,10]));gain=(val-er,val+er)
    edges=[polar_rows(side,y[(-1 if side else 0),:,0],eta,gain,*matrix_endpoint(coeff[int(clock[(-1 if side else 0),2])],m,side)) for side in [0,1]]
    aS,aN=[x[0] for x in edges];M=(curr+aS+aN)/T;mid=(L+R)/2;h=R-L
    grad=abs(constant+mid[:,None]*M-aS)+variation+.5*h[:,None]*abs(M)+FEE*(abs(constant)+abs(T*M)+abs(aS)+variation)+1e-245
    end=abs(curr+aS+aN-T*M)+ce+FEE*(abs(curr)+abs(aS)+abs(aN)+abs(T*M))+1e-245
    sd=np.sqrt(weights*np.sqrt(omega2))
    edge=1.000008*(norm(np.r_[edges[0][1]/sd,(edges[1][1]+end)/sd])+edges[0][2]+edges[1][2])
    value=abs(M)[None,:]+value_err+FEE*abs(M)[None,:]+1e-245
    E=((grad**2)/weights+(value**2)/(weights*omega2)).sum(axis=1)
    bulk=upper(math.sqrt(math.fsum(E*h)))
    ga=(1-.43**2)*j*.43**np.maximum(0,j-1);ga[0]=0
    gu=norm([abs(y[0,0,0]-y[-1,0,0])+FEE*np.sum(abs(y[[0,-1],0,0])),abs(ga@y[anchor,:,0])+FEE*np.sum(abs(ga*y[anchor,:,0]))])
    kw=3.2691e-8*abs(kappa);res=upper(norm([bulk+edge+kw,gu]));inverse=4690.576 if m==3 else 3091.614
    return dict(m=m,materialCells=N,sourceControl="lambda_metric",state="27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203",
     realPriceIncludesPhysicalLock=True,eta=eta,auxiliary=kappa,bulk=bulk,polar=edge,polarDetail=[x[-1] for x in edges],kwColumnChange=kw,
     gauges=gu,residual=res,fullRadialResponseH1Error=upper(inverse*res),fullTrialH1=upper(math.sqrt(math.fsum(eng*h)+raw[-2]**2+raw[-1]**2)),
     materialResidualBySector=[upper(math.sqrt(math.fsum((E*h)[(L<right)&(R>left)]))) for left,right in [(0,4.67142),(4.67141,6.23093),(6.23092,T)]])
if __name__=='__main__':
    dest=Path(sys.argv[1]);head=json.loads((dest/'directional-head.json').read_text())
    clock=np.array(json.loads((dest/'ritz-clock.json').read_text()))
    if clock.shape[1]!=19:raise ValueError('both physical metric clocks required')
    model=np.memmap(dest/'ritz-coefficients.bin',dtype='<f8',mode='r').reshape(len(clock),8,15,4)
    for m in [3,7]:print("CERTIFIED_LOCKED_PHYSICAL_RESPONSE "+json.dumps(certify(m,dest,clock,model,head),separators=(',',':')),flush=True)
