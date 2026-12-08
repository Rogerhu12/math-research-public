"""Full weak residual of the saved physical Fourier trials.
This consumer measures every retained product mode of the literal P7 trial
against the signed cubic bank.  Its outputs are reference-polynomial residual
data, not a true R607 propagation certificate; true coefficient differences,
bank remainders and both actual root pads remain separate charges.
"""
import argparse
import json
import math
import time
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.fft import rfft,irfft
from numpy.polynomial.legendre import leggauss
from r607_south_physical_dtn import CollarBank,digest
from r607_negative_wave_trials import SOUTH,NORTH


def gauss(n):
    x,w=leggauss(n)
    def leg(t):
        a,b=Fraction(1),t
        for j in range(1,n):
            a,b=b,((2*j+1)*t*b-j*a)/(j+1)
        return a,b
    for xx,ww in zip(x,w):
        center=Fraction(float(xx)); rad=Fraction(1,10**14)
        lo,hi=center-rad,center+rad
        if not -1<lo<hi<1 or leg(lo)[1]*leg(hi)[1]>=0:
            raise ValueError("unverified Gauss root")
        for _ in range(42):
            mid=(lo+hi)/2
            if leg(lo)[1]*leg(mid)[1]<=0:hi=mid
            else:lo=mid
        center=(lo+hi)/2;radius=(hi-lo)/2
        a,b=leg(center)
        der=abs(n*(a-center*b)/(1-center*center))
        dl,du=der-n**4*radius,der+n**4*radius
        denlo=1-max(lo*lo,hi*hi)
        denhi=1-(0 if lo<=0<=hi else min(lo*lo,hi*hi))
        low,high=2/(denhi*du*du),2/(denlo*dl*dl)
        q=Fraction(float(ww));e=Fraction(2,10**13)
        if not 0<dl or not q*(1-e)<=low<=high<=q*(1+e):
            raise ValueError("unverified Gauss weight")
    return (x+1)/2,w/2


def bernstein(degree,x):
    return np.array([[math.comb(degree,k)*t**k*(1-t)**(degree-k)
                      for k in range(degree+1)] for t in x])


def physical_fourier(data,samples):
    # data has (quadrature,mode,column,slot), orthonormal real cosines.
    q,n,c,s=data.shape
    z=np.zeros((q,samples//2+1,c,s),dtype=complex)
    z[:,0]=samples*data[:,0]
    z[:,1:n]=samples/np.sqrt(2)*data[:,1:]
    return irfft(z,n=samples,axis=1,workers=1)


def coefficient_fourier(c,samples):
    z=np.zeros((samples//2+1,4,4),dtype=complex)
    z[:709]=samples*c[:,:,:709].transpose(2,1,0)
    z[:,:,1]*=-1j
    return irfft(z,n=samples,axis=0,workers=1)


def power_bernstein(c):
    a0,a1,a2,a3=c
    v0=a0-a1+a2-a3
    v1=2*a1-4*a2+6*a3
    v2=4*a2-12*a3
    v3=8*a3
    return np.stack((v0,v0+v1/3,v0+2*v1/3+v2/3,v0+v1+v2+v3))


def main(archive,tape,out):
    started=time.time()
    meta=json.loads((tape/"wave-trial-summary.json").read_text())
    if digest(tape/"endpoints.npz")!=meta["endpointSHA256"]:
        raise ValueError("wrong exact trial endpoints")
    manifest=tape/"blocks.ndjson"
    if digest(manifest)!=meta["blocksManifestSHA256"]:
        raise ValueError("changed block manifest")
    files=[json.loads(s) for s in manifest.read_text().splitlines()]
    bank=CollarBank(archive,SOUTH[1],NORTH[0])
    if bank.files!=meta["allOriginalShards"]:
        raise ValueError("wrong original signed coefficients")
    nodes,weights=gauss(11)
    basis=bernstein(7,nodes)
    slope=bernstein(6,nodes)
    maximum=meta["modes"]-1
    samples=meta["angularSamples"]
    columns=meta["columns"]
    lastmode=maximum+708
    if samples<=2*lastmode:raise ValueError("aliased direct products")
    freq=3*np.arange(samples//2+1)
    mass=np.full(len(freq),2./samples**2)
    mass[0]=1./samples**2;mass[-1]=1./samples**2
    beta=np.zeros((columns,3))
    integrals=np.zeros((columns,4))
    spectrum=np.zeros((lastmode+1,columns,3))
    rows=[]
    previous=None
    current=-1;grid=None
    largest_gap=0.
    maxima=np.zeros((columns,2))
    cells=0
    out.mkdir(parents=True,exist_ok=True)
    for block in files:
        file=tape/block["name"]
        if digest(file)!=block["sha256"]:raise ValueError("changed trial block")
        with np.load(file) as data:
            for native,interval,local,B in zip(data["native"],data["interval"],data["local"],data["bernstein"]):
                native=int(native)
                lo,hi=map(float,interval);x0,x1=map(float,local)
                exact_width=(Fraction(hi)-Fraction(lo))*(Fraction(x1)-Fraction(x0))
                if exact_width<=0:raise ValueError("nonpositive exact time interval")
                width=float(exact_width)
                left=Fraction(lo)+(Fraction(hi)-Fraction(lo))*Fraction(x0)
                right=Fraction(lo)+(Fraction(hi)-Fraction(lo))*Fraction(x1)
                if meta["direction"]=="south-to-north":
                    if previous is not None:
                        if previous[0]!=left:raise ValueError("noncontiguous trial")
                        largest_gap=max(largest_gap,float(np.max(abs(B[0]-previous[1]))))
                    previous=(right,B[-1].copy())
                else:
                    if previous is not None:
                        if previous[0]!=right:raise ValueError("noncontiguous reverse trial")
                        largest_gap=max(largest_gap,float(np.max(abs(B[-1]-previous[1]))))
                    previous=(left,B[0].copy())
                a,b=bank.rows[native][0][:2]
                if not a<=lo<hi<=b:raise ValueError("trial changed native bank row")
                if native!=current:
                    current=native
                    coeff=bank.coeff(native)
                    grid=coefficient_fourier(coeff,samples)
                    cb=power_bernstein(coeff.transpose(1,0,2))
                    # Exact cubic Bernstein enclosure in time, Fourier l1 in angle.
                    dm2=np.max(2*np.sum(np.abs(cb[:,0,:])*((3*np.arange(cb.shape[-1]))**2),axis=1))
                    control=power_bernstein(grid.transpose(1,0,2))
                    dmin=float(np.min(-control[:,:,0]))-.5*dm2*(np.pi/(3*samples))**2
                    if dmin<=0:raise ValueError("unresolved continuous time coefficient")
                    sj=np.arange(cb.shape[-1],dtype=float)*3
                    ds=np.max(np.abs(cb[:,:,0])+2*np.sum(np.abs(cb[:,:,1:]),axis=2),axis=0)
                    deriv=np.max(2*np.sum(np.abs(cb)*sj[None,None,:],axis=2),axis=0)
                    cmax=ds[1]/dmin
                    cder=(deriv[1]+cmax*deriv[0])/dmin
                    ader=deriv[0]/dmin**2
                u=x0+(x1-x0)*nodes
                z=((lo-a)+(hi-b))/(b-a)+(hi-lo)/(b-a)*(2*u-1)
                geometry=np.einsum("qp,apc->qac",np.column_stack((np.ones(11),z,z*z,z**3)),grid)
                D,S,G,V=geometry.transpose(2,0,1)
                field=np.einsum("qi,imcs->qmcs",basis,B)
                derivative=np.einsum("qi,imcs->qmcs",slope,7*np.diff(B,axis=0)/width)
                # Sine derivatives use a complex Fourier multiplier directly.
                shape=(11,samples//2+1,columns)
                fh=np.zeros(shape,dtype=complex)
                fh[:,0]=samples*field[:,0,:,0]
                fh[:,1:maximum+1]=samples/np.sqrt(2)*field[:,1:,:,0]
                ht_grid=physical_fourier(derivative[:,:,:,0:1],samples)[:,:,:,0]
                vals=physical_fourier(field,samples)
                h,p=vals[:,:,:,0],vals[:,:,:,1]
                htheta=irfft(fh*(1j*freq)[None,:,None],n=samples,axis=1,workers=1)
                g=p+D[:,:,None]*ht_grid+S[:,:,None]*htheta
                flux=S[:,:,None]*ht_grid+G[:,:,None]*htheta
                value=V[:,:,None]*h
                ghat=rfft(g,axis=1,workers=1)
                rhs=-1j*freq[None,:,None]*rfft(flux,axis=1,workers=1)+rfft(value,axis=1,workers=1)
                pprime=np.zeros(shape,dtype=complex)
                pprime[:,0]=samples*derivative[:,0,:,1]
                pprime[:,1:maximum+1]=samples/np.sqrt(2)*derivative[:,1:,:,1]
                rhat=pprime+rhs
                gg=np.einsum("q,qmc,m->mc",weights,np.abs(ghat)**2,mass)
                rr=np.einsum("q,qmc,m->mc",weights,np.abs(rhat)**2,mass)
                gx=gg*freq[:,None]**2
                # These are full product norms, not the original Galerkin projection.
                g0=np.sqrt(np.sum(gg,axis=0))
                g1=np.sqrt(np.sum(gg+gx,axis=0))
                r0=np.sqrt(np.sum(rr,axis=0))
                upper1=g1/dmin+ader*g0
                upper2=r0+cmax*np.sqrt(np.sum(gx,axis=0))+cder*g0
                local_beta=width*np.sqrt(upper1*upper1+upper2*upper2)
                beta[:,0]+=local_beta
                beta[:,1]+=width*g1
                beta[:,2]+=width*r0
                integrals+=width*np.column_stack((g0*g0,g1*g1,r0*r0,
                    np.sum(rr[maximum+1:],axis=0)))
                spectrum[:,:,0]+=width*gg[:lastmode+1]
                spectrum[:,:,1]+=width*gx[:lastmode+1]
                spectrum[:,:,2]+=width*rr[:lastmode+1]
                modeenergy=np.sum(field*field*np.array([1.,0.])[None,None,None,:],axis=3)*(1+9*np.arange(maximum+1)**2)[None,:,None]
                modeenergy+=field[:,:,:,1]**2
                energies=np.max(np.sum(modeenergy,axis=1),axis=0)
                maxima[:,0]=np.maximum(maxima[:,0],energies)
                maxima[:,1]=np.maximum(maxima[:,1],np.max(np.sum(modeenergy[:,-65:],axis=1),axis=0))
                # Store compact, reproducible refinement information only.
                rows.append([native,float(left),float(right),dmin,cmax,cder,ader,
                             *local_beta.tolist(),*np.sum(rr[maximum+1:],axis=0).tolist()])
                cells+=1
        if len(rows)%512<block["cells"]:
            print("REFERENCE_WAVE_RESIDUAL_PROGRESS",json.dumps(dict(cells=cells,seconds=time.time()-started,beta=beta[:,0].tolist())),flush=True)
    if largest_gap!=0.:raise ValueError("the stored canonical trial is not exactly continuous")
    np.savez_compressed(out/"reference-wave-residual.npz",rows=np.asarray(rows),
                        spectrum=spectrum,integrals=integrals,beta=beta,maxima=maxima)
    result=dict(scope="reference cubic-polynomial residual centers only; complete true-operator fees remain",
        arithmetic="no floating-point enclosure is claimed for these diagnostic center norms",
        direction=meta["direction"],cells=cells,columns=columns,modes=maximum+1,
        betaModel=beta[:,0].tolist(),integratedG_H1=beta[:,1].tolist(),
        integratedRtilde_L2=beta[:,2].tolist(),
        timeL2Rtilde=np.sqrt(integrals[:,2]).tolist(),
        timeL2RtildeAboveCut=np.sqrt(integrals[:,3]).tolist(),
        inputEndpointSHA256=meta["endpointSHA256"],inputManifestSHA256=meta["blocksManifestSHA256"],
        outputSHA256=digest(out/"reference-wave-residual.npz"),
        largestExactCanonicalJump=largest_gap,seconds=time.time()-started)
    (out/"reference-wave-residual.json").write_text(json.dumps(result,sort_keys=True))
    print("REFERENCE_WAVE_RESIDUAL",json.dumps(result,sort_keys=True),flush=True)


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("archive",type=Path);ap.add_argument("tape",type=Path);ap.add_argument("output",type=Path)
    z=ap.parse_args();main(z.archive,z.tape,z.output)
