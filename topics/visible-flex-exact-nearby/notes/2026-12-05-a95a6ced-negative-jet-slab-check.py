"""Continuous upper-envelope assembly for a complete raw Fourier/Taylor slab.
Use all output slabs, exact endpoint jumps and a scalar R400 continuation.
The implementation is under review, so isolated rows are not a root result.
"""
import argparse, ctypes, hashlib, json, math
from pathlib import Path
import numpy as np
from scipy.fft import irfft, next_fast_len
import importlib.util
ROOT=Path(__file__).parent

def module(name,suffix):
    path=ROOT/('2026-12-05-a95a6ced-'+suffix)
    spec=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

gen=module('negative_slab','raw-angle-taylor-residual-diagnostic.py')
MACHINE=np.finfo(float).eps
LONG=np.finfo(np.longdouble).eps

def up(x):
    return np.abs(x)*(1+2e-12)+1e-280

def W(x,order):
    arr=np.abs(x).astype(np.longdouble).copy();arr[...,1:]*=2
    n=2*np.arange(arr.shape[-1],dtype=np.longdouble)
    return up(np.array([np.sum(arr*n**j,axis=-1) for j in range(order+1)]).T.astype(float))

def ang(a,b):
    # Positive angular jet products with a short time-series axis.
    return np.stack([sum(math.comb(j,i)*np.convolve(a[:,i],b[:,j-i]) for i in range(j+1)) for j in range(3)],axis=1)

def scal(x,r):
    return np.stack([np.convolve(x[:,j],r) for j in range(3)],axis=1)

def sumrow(a,b,c=None):
    n=max(len(a),len(b),len(c) if c is not None else 0)
    out=np.zeros((n,3));out[:len(a)]+=a;out[:len(b)]+=b
    if c is not None:out[:len(c)]+=c
    return out

def monomials(u,v,ur,vr,F):
    u2,v2=ang(u,u),ang(v,v)
    return [[ang(u,ur),ang(v,vr),ang(F,sumrow(u,ang(u,u2))),ang(F,ang(u,v2))],
            [sumrow(ang(u,vr),ang(v,ur)),np.zeros((1,3)),ang(F,sumrow(v,ang(v,u2))),ang(F,ang(v,v2))]]

def mat(z,f,k):
    a,b,c,d=z
    return up(np.array([a,b/f,c/f**2+b*k[1]/f**3,
             d/f**3+3*c*k[1]/f**4+b*(3*k[1]**2/f**5+k[2]/f**4)]))

def point_majorants(poly,end,F,FE,rhoE,raw_t,rwhole,mid,rrad,rtail,N,P,h,fn):
    cols=poly.shape[-1];M=cols-1;D=4*M+7
    x=np.ascontiguousarray(poly,np.complex128); fc=np.ascontiguousarray(F,float)
    rp=np.ascontiguousarray(mid[:,:P],float)
    maxima=np.zeros((2,P));geom=np.zeros(4)
    ptr=lambda a:a.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    ret=fn(ptr(x),ptr(fc),ptr(rp),M,N,P,h,ptr(maxima),ptr(geom))
    if ret:raise ValueError('unsupported verifier build or grid')
    w=[W(poly[:,k],3) for k in range(2)];fj=W(F,3)
    f=.65;fm=f-FE[0];fcap=up(fj+FE)
    coeff=monomials(w[0][:,:3],w[1][:,:3],w[0][:,1:],w[1][:,1:],fj[None,:3])
    angle_factor=1/(1-.5*(np.pi*D/N)**2)
    if angle_factor<1:raise ValueError('angular sampling too coarse')
    geom_factor=1/(1-.5*(np.pi*M/N)**2)
    angle_powers=np.array([1,2*D,(2*D)**2],dtype=float)
    Eraw=[];rawH=[]
    deg=np.arange(1,P+1)[:,None]/h
    for i in range(2):
        # h in the polynomial t-coordinate is pi/(2J); kernel uses its center.
        # A finite radial coefficient uncertainty multiplies a smooth angular
        # polynomial. Differentiate that product before bounding the error.
        low_abs=sum((scal(c,abs(r))[:P] for c,r in zip(coeff[i],mid)),np.zeros((P,3)))
        time=ang(fj[None,:3],w[i][1:,:3]*deg)
        G=up(low_abs+time)
        err_w=up(500*LONG*(np.log2(N)+1)**2*G[:,0]+1e-280)
        finite=up(np.sum(maxima[i]+err_w)*angle_factor*angle_powers)
        later=sum((np.sum(scal(c,abs(r))[P:],axis=0) for c,r in zip(coeff[i],mid)),np.zeros(3))
        uncertain=sum((np.sum(c,axis=0)*(sum(rad)+rtail) for c,rad in zip(coeff[i],rrad)),np.zeros(3))
        raw=up(finite+later+uncertain+20*MACHINE*np.sum(time,axis=0))
        # The linear angular fluxes whose factor is 1/F are stored in slots 0,1.
        flux=up(sum(np.sum(c,axis=0)*(np.sum(abs(rad))+np.sum(raderr)+rtail)
                   for c,rad,raderr in zip(coeff[i][:2],mid[:2],rrad[:2])))
        invdiff=np.array([FE[0]/fm**2,FE[1]/fm**2+2*fcap[1]*FE[0]/fm**3,
                FE[2]/fm**2+(2*fcap[2]*FE[0]+4*fcap[1]*FE[1])/fm**3+6*fcap[1]**2*FE[0]/fm**4])
        inv=np.array([1/fm,fcap[1]/fm**2,fcap[2]/fm**2+2*fcap[1]**2/fm**3])
        epartial=ang(raw[None,:],inv[None,:])[0]+ang(flux[None,:],invdiff[None,:])[0]
        Eraw.append(up([epartial[0],epartial[1]/f,epartial[2]/f**2+epartial[1]*fcap[1]/f**3]))
        whole=np.sum(w[i],axis=0)
        whole[0]=up(geom_factor*(geom[i]+60*LONG*(np.log2(N)+1)**2*whole[0]))
        whole[1]=up(geom_factor*(geom[2+i]+60*LONG*(np.log2(N)+1)**2*whole[1]))
        rawH.append(mat(whole,f,fcap))
    # The exact dyadic next state can differ from the left polynomial at 1.
    # Bound all resulting jumps separately. Each time piece is exact and the
    # scalar comparison is restarted with the finite endpoint discrepancy.
    jump=[]
    for i in range(2):
        q=np.asarray(poly[:,i],np.clongdouble)
        resid=abs(np.asarray(end[i],np.clongdouble)-np.sum(q,axis=0))
        resid+=up((2*P+4)*LONG*np.sum(abs(q),axis=0))
        jet=W(resid,3);jump.append(mat(jet,f,fcap)[:3])
    return np.array([Eraw[0],Eraw[1]]),np.array(rawH),np.array(jump)

def read(file):
    a=np.fromfile(file,dtype='<f8');M,J,N,d=map(int,a[:4]);h,rt=a[4:6];re=a[6:10];fe=a[10:14]
    off=14;rho=a[off:off+M+1];off+=M+1;F=a[off:off+M+8];off+=M+8+N
    cells=a[off:].reshape(J,7+8*(d+1));return M,J,N,d,h,rt,re,fe,rho,F,cells

def run(args):
    M,J,N,d,h,rt,re,fe,rho,F,cells=read(args.input)
    p=8;base=Path(args.cpp).resolve()
    lib=ctypes.CDLL(str(base));fun=lib.astro_slab
    pd=ctypes.POINTER(ctypes.c_double)
    fun.argtypes=[pd,pd,pd,ctypes.c_int,ctypes.c_int,ctypes.c_int,ctypes.c_double,pd,pd];fun.restype=ctypes.c_int
    work=next_fast_len(4*(M+8),real=True);G=irfft(F,n=work,norm='forward')
    state=np.stack([np.zeros_like(rho),-rho]).astype(complex);result=[]
    entry=None
    for i in range(args.stop):
        if i==args.start:entry=state.copy()
        data=cells[i];r=data[7:].reshape(4,d+1,2);m=(r[...,1]+r[...,0])/2;rerr=up(r[...,1]-r[...,0]+8*MACHINE*np.abs(m))
        if i:
            pol=gen.construct(state,G,i*h,h,p,gen.CDEFAULT,M)
            end=np.sum(pol,axis=0)
        else:
            pol=np.zeros((p+1,2,M+1),dtype=complex);pol[0]=state;end=state
        if i>=args.start and (i-args.start)%args.stride==0:
            if not np.isfinite(pol).all() or np.any(pol[:,0].real!=0) or np.any(pol[:,1].imag!=0):raise ValueError("invalid reflection or coefficient")
            E,H,delta=point_majorants(pol,end,F,fe,re,i,cells[i],m,rerr,rt,N,p,h,fun)
            result.append(np.concatenate([[i],data[:7],E.ravel(),H.ravel(),delta.ravel()]))
            if len(result)==1 or (len(result)%128==0):print(json.dumps({'checked':i,'physicalResidual':E.astype(float).tolist(),'physicalJets':H.astype(float).tolist()}),flush=True)
        state=end
    np.savez_compressed(args.output,rows=np.array(result),header=np.array([M,J,N,d,h,rt,*re,*fe]),entry=entry,exit=state,
       inputSHA=np.array(hashlib.sha256(Path(args.input).read_bytes()).hexdigest()))
    if args.stop==J:np.savez_compressed(args.output+'.rim.npz',state=state,F=F,FE=fe)

if __name__=='__main__':
    p=argparse.ArgumentParser(__doc__);p.add_argument('input');p.add_argument('cpp');p.add_argument('output')
    p.add_argument('--start',type=int,default=0);p.add_argument('--stop',type=int,required=True);p.add_argument('--stride',type=int,default=1)
    args=p.parse_args();run(args)
