"""Adjoint response to the single original exterior parameter in 25 material modes."""
import hashlib
import importlib.util
import json
import math
import sys
from pathlib import Path
import numpy as np

here=Path(__file__).resolve().parent
area=Path(sys.argv[1]);stage=sys.argv[2]
rpath=here/"2026-12-06-e68bc6c3-R487-low-schur-ritz-residuals.py"
spec=importlib.util.spec_from_file_location("adjoint_ritz",rpath)
core=importlib.util.module_from_spec(spec);spec.loader.exec_module(core)
b=core.b
head=json.loads((area/'directional-head.json').read_text())
grid=np.asarray(head['grid'])
anchor=head['anchor']
m=24;e=25;j=np.arange(e);wt=np.where(j,.5,1.);freq=1+9*j*j
fee=2e-12

def select():
    base=here/'2026-12-07-e68bc6c3-R570-selected-three-responses.py'
    s=base.read_text();s=s[:s.index("    base=json.loads",s.index("def select():"))]
    s+="""
    ga=np.zeros((2,n));ga[0,0]=1;ga[0,n-e]=-1
    ga[1,head['anchor']*e+modes[1:]]=(1-.43**2)*modes[1:]*.43**(modes[1:]-1)
    AT=np.zeros_like(A,order='F')
    for k in range(-w,w+1):
        l=max(0,-k);r=min(n,n-k)
        AT[w+k,l:r]=A[w-k,l+k:r+k]
    del A
    X=solve_banded((w,w),AT,ga.T.copy(order='F'),overwrite_ab=True,overwrite_b=True,check_finite=False)
    C=columns.reshape(n,2)/np.array([16.,1.])
    pars=np.linalg.solve(C.T@X,np.array([0.,1.]))
    h=np.r_[X@pars,-pars].astype('<f8');h.tofile(directory/'kw-adjoint-nodes.bin')
    print('KW_ADJOINT_DESIGN',hashlib.sha256(h.tobytes()).hexdigest(),flush=True)
select()
"""
    exec(compile(s,str(base),'exec'),{'__name__':'__main__','__file__':str(base)})

def upper_square(q):
    return math.sqrt(math.fsum(np.ravel(q)))*(1+fee)+1e-250

def price():
    ar=np.fromfile(area/'kw-adjoint-nodes.bin',dtype='<f8')
    field=ar[:-2].reshape(len(grid),e,1);mu,al=ar[-2:]
    if not np.isfinite(ar).all():raise ValueError('finite trial')
    clock=np.asarray(json.loads((area/'ritz-clock.json').read_text()))
    coeff=np.memmap(area/'ritz-coefficients.bin',dtype='<f8',mode='r',shape=(len(clock),8,49,5))
    edges=np.unique(np.r_[grid,clock[:,0],clock[:,1]]);L=edges[:-1];R=edges[1:]
    ci=np.searchsorted(clock[:,0],L,side='right')-1
    fi=np.searchsorted(grid,L,side='right')-1
    if np.any(R>clock[ci,1]) or np.any(R>grid[fi+1]):raise ValueError('clock')
    slopes,accels=b.slopes(field,grid,anchor)
    caps=[.225620999,.143429934];s0=caps[0]*(3*j*wt)*field[0,:,0];s0[0]+=mu
    e0=fee*(np.abs(caps[0]*(3*j*wt)*field[0,:,0])+abs(mu)+1e-250)
    left=3*j*wt*caps[1]*field[-1,:,0];left[0]-=mu
    anch=(1-.43**2)*j*.43**np.maximum(j-1,0);anch[0]=0
    run=np.zeros(e);err=np.zeros(e);bulk=[];energy=[];par=np.zeros(2);perr=np.zeros(2)
    normcut=lambda f:upper_square(wt*np.sqrt(freq)*f**2)
    for at in range(0,len(L),80):
        ix=slice(at,min(at+80,len(L)));n=fi[ix];cc=clock[ci[ix]];dt=R[ix]-L[ix]
        H=b.box(np.nextafter(dt,-np.inf),np.nextafter(dt,np.inf))
        tm=b.extend(b.coordinates(L[ix],R[ix],cc[:,0],cc[:,1],False))
        tx=b.coordinates(L[ix],R[ix],grid[n],grid[n+1],True)
        h,hp,_,_=b.hfield(field,slopes,accels,grid,n,tx)
        a=coeff[cc[:,2].astype(int)];v=b.compose([b.plain(a[:,:,:,k]) for k in range(4)],tm,a[:,:,:,4])
        D,S,G,V=[core.moment_matrix(core.cball(v,k),24,k) for k in range(4)]
        P=b.scale(b.plus(b.mm(D,hp),b.mm(S,h)),-1)
        Q=b.scale(b.plus(b.mm(b.transpose(S),hp),b.mm(b.plus(G,V),h)),-1)
        gain=b.compose([b.plain(cc[:,8+k,None,None]) for k in range(4)],tm,cc[:,12,None,None])
        gain1=b.compose([b.plain(cc[:,3+k,None,None]) for k in range(4)],tm,cc[:,7,None,None])
        erows=[core.nested(core.cball(v,k).pick((slice(None),slice(e)))) for k in range(4,8)]
        eP=b.times(gain1,erows[0]);eQ=b.plus(b.times(gain,erows[1]),b.times(gain1,erows[2]))
        for k,vv in enumerate([b.scale(b.plus(b.inner(eP,hp),b.inner(eQ,h)),1/16),b.inner(erows[3],h)]):
            av,rad=b.average(vv);val=dt*av.ravel();ee=dt*rad.ravel()+fee*(abs(val)+1e-250)
            perr[k]=(perr[k]+math.fsum(ee)+fee*(abs(par[k])+math.fsum(abs(val))))*(1+fee)
            par[k]+=math.fsum(val)
        p=b.plus(P,b.primitive_from_left(Q,b.extend(b.scale(H,.5))),-1)
        av,rad=b.average(Q);inc=av[:,:,0]*dt[:,None]
        er=(rad[:,:,0]*dt[:,None]+fee*(abs(inc)+1e-250))*(1+fee)
        for hidx in range(len(dt)):
            if L[at+hidx]==grid[anchor]:
                runerr=fee*(abs(run)+abs(al)*abs(anch)+1e-250)
                run+=al*anch;err=(err+runerr)*(1+fee)
            center=p.c[0][hidx,:,0];error=p.e[hidx,:,0]+err+e0+fee*(abs(center)+abs(run)+abs(s0))
            diff=abs(center-run-s0)+error+sum(abs(v[hidx,:,0]) for v in p.c[1:])
            bulk.append(dt[hidx]*math.fsum(diff**2/wt)*(1+fee))
            err=(err+er[hidx]+fee*(abs(run)+abs(inc[hidx])+1e-250))*(1+fee);run+=inc[hidx]
        mag=h.norm()[:,:,0];vel=hp.norm()[:,:,0]
        energy.extend(dt*np.sum(wt*(vel**2+freq*mag**2),axis=1)*(1+fee))
    fnorm=upper_square(energy);total=math.hypot(fnorm,mu,al)*(1+fee)
    south,north=normcut(field[0,:,0]),normcut(field[-1,:,0])
    terminal=abs(run+s0+left)+err+e0+fee*(abs(run)+abs(s0)+abs(left)+abs(mu))
    boundary=1.000008*(upper_square(terminal**2/(wt*np.sqrt(freq)))+.0011*south+.0001*north)
    perr[0]+=.000011165*1.000008*fnorm/16
    pt=math.hypot(abs(par[0])+perr[0],abs(par[1]-1)+perr[1]+fee)
    res=math.hypot(upper_square(bulk)+boundary,pt)*(1+fee)
    raw=total+28190*(res+1.60315e-7*total)
    print('KW_ADJOINT_CERTIFICATE',json.dumps({'field':fnorm,'multipliers':[mu,al],'trial':total,'bulk':upper_square(bulk),'end':boundary,'parameterCenters':par.tolist(),'parameterRadii':perr.tolist(),'residual':res,'rawAdjointNorm':raw,'cuts':[south,north],'commonCells':len(L)},separators=(',',':')),flush=True)
if stage=='select':select()
elif stage=='price':price()
else:raise ValueError(stage)
