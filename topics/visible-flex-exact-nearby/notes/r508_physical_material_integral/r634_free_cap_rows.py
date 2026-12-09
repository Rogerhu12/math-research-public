"""Free type-fixed cap rows on the full unprojected true regular midpoint waves."""
from pathlib import Path
import argparse,io,json,zipfile,math,hashlib
import numpy as np
import r634_cap_trial_forms as cf

RANK=[0,1,2,4,8,12,16,24,32,64,128,256]
NUM=[['2dc8a9d9fbe33f76ea6fafca068a57ac1cc32b7705cca1678a55e01676b55b96','9f3ba3d85b29530655319e3edaaeaefbecb86a5e8530c3f4d57dfbe041b01f3a'],['c6daa26aaade5d182a0b9bfac2ad84d2d021c383d5a56e6c455f9aacd594eda1','199607cff8583147a309f549f5424fa181f00ace07a96b685b7487d62c6230da']]
UP=1.00001
def absbound(a):return np.asarray(a)*UP+1.e-80
def sqrtup(a):return absbound(np.sqrt(np.maximum(0,a)))
def hashfile(p):return cf.sha(p.read_bytes())

def free_coeff(side,n,p):
    j=np.arange(5)
    pad=4e-13 if side=='south' else 4e-12
    zeta,fp,m,terr,delta=(1.276,.402,.000035918234,8.147e-8,6.85e-8) if side=='south' else (3.043,.2326,.000004099099,1.235e-9,8.88e-8)
    diag=lambda a:np.maximum(0,np.diagonal(a,axis1=-2,axis2=-1)[...,:5])
    spec=lambda g:1.00002*np.sqrt(1.00002*diag(g)+1.e-90)
    modelNear=spec(n['signedCenterGrams'][1])+spec(n['errorGramsOnAbsoluteCoefficients'][1])
    gs=p['slots'];rad=p['radii']
    physNear=spec(p['rootAngular']+p['rootRadius'] if side=='north' else gs[3]+rad[3])
    # The previous near bound paid 1.2 sqrt((tmax+pad)/.05). The
    # nonzero-trace part of the same transported bound costs <=1.2.
    b=(modelNear+physNear)*math.sqrt(.05/pad)
    endp=spec(n['endPressureSquare'])+1.00002*n['endPressureError'][:5]
    mul=3*j;pd=endp+.451*mul;pdt=3*771*endp+3e5*mul+.451*mul**2
    b+=1.2*pad*(3e5*mul+3*mul**2+10*pdt+2e4*pd+66+zeta*pd)
    # f(cut)=1. The trace at the inner reference face enters the
    # far cut L2 estimate divided by the appropriate profile infimum.
    # The whole-disk mean-free trace estimate depends on gradient energy only.
    b+=1.2/fp*((m+terr+delta)*abs(p['cutMean'][:5])+(terr+delta)*spec(p['cutOsc']+p['cutOscRadius']))
    return absbound(b),cf.zero_radii(side,n,p,5)

def capsqrt(side,orders):
    J,D,c,R=(1.09360,2.361861,58,1.719) if side=='south' else (1.004634968,.813586444,49,1.399)
    n=3*np.array(orders,dtype=float);width=np.minimum(.00589998,(6*D/(c*np.maximum(n,1.)**2))**(1/3))
    return sqrtup(J*(D/width+c*n**2*width**2/12+100*width)+R)

def physical_heights(side,payload,Tmax):
    # For a nonzero dyad 2^k..2^(k+1)-1, test by physical unit conormal
    # at the true root. No turn pressure is lifted angularly at the midpoint.
    # a/J=w W exp(-int H)/Q0, (D/J)^-1=w W Q0 exp(int H).
    # w<1.726, W<4.427, .0805<Q0<27.06, exp<=1.30 including R607 transfer.
    A=124.; invD=270.
    assert A>1.726*4.427*1.30/.0805 and invD>1.726*4.427*1.30*27.06
    mu,g0=(20.35,6.646967*1.00052) if side=='south' else (2.1964,2.180195*1.00052)
    # The wing tests start at |j|=256. Count the entire shell there a
    # second time for the orthogonal j>=257 projection, by inclusion.
    n=256.;d=.00079
    wave=g0*(d*math.sqrt(A)+math.sqrt(invD/(mu*d))/(3*n))*UP
    # For n=2^i*256 let the physical impulse stay for length d*(256/n)^(2/3).
    # T_(2n)^1/2 is dominated by the admissible tent at width
    # u_512*(256/n)^(2/3), bounded by T_512^1/2*(n/256)^(1/3).
    e0=np.arange(payload['endpointTrial'].shape[1])//2
    rho=np.arange(len(e0))%2
    # y_m=e_j pairs with the test primitive momentum: exact mean bound
    # z_m for j=0, and 3j*z_m sqrt(D_m) for j>0; p_m=e_j pairs
    # against the test height, with norm sqrt(a_m).
    t=absbound(wave*np.where(rho==1,math.sqrt(3.099),np.where(e0==0,.3951,3*e0*math.sqrt(Tmax))))
    tailL=t/math.sqrt(1-2**(-4/3));tailE=t*capsqrt(side,[512])[0]/math.sqrt(1-2**(-2/3))
    Y=payload['endpointTrial'][:,:,0]; eh=payload['heightError']
    freq=np.arange(257); wt=capsqrt(side,freq)
    def bound(weights,tail):
        ctr=np.linalg.norm(weights[:,None]*Y,axis=0)
        # Dynamic minimum over partitions; each prefix price is joint in output.
        best=[np.zeros(Y.shape[1])]
        for stop,k in enumerate(RANK):
            best.append(np.min([best[start]+absbound(weights[(0 if not start else RANK[start-1]+1):k+1].max()*eh[stop]) for start in range(stop+1)],axis=0))
        return absbound(np.hypot(absbound(ctr+best[-1]),tail))
    return bound(np.ones(257),tailL),bound(wt,tailE)

def primitive_roundoff(f,side):
    # Confirm uniform radial bank spectra rather than assume the 772 signed
    # coefficients are exact. Constants below use full analytic degree 708.
    C=f['coefficients'][:,:,:,:5]; nodes=f['nodes']
    h=np.diff(nodes);I=np.arange(64)
    y=np.einsum('ap,eaik->epik',cf.V,C)
    t=np.einsum('ap,eaik->epik',cf.T,C)/h[:,None,None,None]
    ya=np.einsum('ap,eaik->epik',abs(cf.V),abs(C))
    ta=np.einsum('ap,eaik->epik',abs(cf.T),abs(C))/h[:,None,None,None]
    integral=lambda v: np.einsum('e,eik->ik',h,v.sum(axis=1))
    # Reordering the shape and coefficient contractions also pays for
    # arithmetic before signed endpoint cancellations.
    return integral(abs(t)),integral(abs(y)),integral(ta),integral(ya)

def spectra(base,bounds):
    import struct
    path=base/'banks.zip'
    with path.open('rb') as fh: assert hashlib.file_digest(fh,'sha256').hexdigest()==cf.BANK
    env={s:np.zeros((4,709)) for s in bounds}; middle=[]
    # The original 65536-cell whole-middle audit gives w0>.34237185
    # and uniform actual coefficient corrections F=(2.798e-9,8.549e-10,5.796e-8).
    # Re-enclose T=G+S^2/w0 from the signed native at that same physical time.
    mid=5.45176731631273
    with zipfile.ZipFile(path) as z:
        for member in sorted(n for n in z.namelist() if n.endswith('/rows.bin')):
            raw=z.read(member);ptr=10
            while ptr<len(raw):
                hd=struct.unpack_from('<10d',raw,ptr);ptr+=80
                hit=[s for s,(a,b) in bounds.items() if hd[0]<b and hd[1]>a]
                is_mid=(hd[0]-1e-13<mid<hd[1]+1e-13)
                if is_mid:mc=np.zeros((4,709))
                if hit:box=np.zeros((4,709))
                for l in range(32):
                    k=struct.unpack_from('<H',raw,ptr)[0];ptr+=2
                    if l<16 and (hit or is_mid) and k:
                        entry=np.frombuffer(raw,'<f8',k,ptr)
                        if hit:box[l//4,:k]+=abs(entry)
                        if is_mid:mc[l//4,:k]+=abs(entry)
                    ptr+=8*k
                for s in hit:np.maximum(env[s],box,out=env[s])
                if is_mid:
                    magn=mc[:,0]+2*mc[:,1:].sum(axis=1)
                    middle.append(absbound(magn[2]+6e-8+(magn[1]+9e-10)**2/.34237185))
    if not middle:raise ValueError('missing actual middle row')
    return env,float(max(middle))

def rounding_form(f,side,envelope):
    T,Y,Ta,Ya=primitive_roundoff(f,side);i=np.arange(64)[:,None];j=np.arange(772)
    v=np.pad(envelope,((0,0),(0,128)));d=abs(i-j);s=i+j
    cost=3*j*(v[1,d]+v[1,s]);sp=9*i*j*(v[2,d]+v[2,s])+v[3,d]+v[3,s]
    rr=absbound(2.001e-8*(cost.T@T+sp.T@Y)+1e-11*(cost.T@Ta+sp.T@Ya)) +1.e-9
    return absbound(np.linalg.norm(rr,axis=0))

def price(base,dest,seedfolder):
    end=zipfile.ZipFile(base/'ends.zip')
    dat={}
    for side in ('south','north'):
        f,m,n,p=cf.read(base,side); m.close();dat[side]=(f,n,p)
    spec,Tmax=spectra(base,{s:(d[0]['nodes'][0],d[0]['nodes'][-1]) for s,d in dat.items()})
    result={}
    for ei,side in enumerate(('south','north')):
        f,n,p=dat[side];P=np.load(seedfolder/(side+'-cap-trial-and-all-primitive.npz'))['rootModelFreePressure']
        assert P.shape==(772,5);b,r=free_coeff(side,n,p); roundfee=rounding_form(f,side,spec[side])
        raw=end.read(f'physical-true-root-{ei}-0.npz');assert cf.sha(raw)==NUM[ei][0]
        src=np.load(io.BytesIO(raw)); y=src['endpointTrial'][:,:,0];q=src['endpointTrial'][:,:,1]
        assert list(src['ranks'])==RANK
        L,En=physical_heights(side,src,Tmax)
        ph=P[:257].T@y; cen=(ph-q[:5]) if ei==0 else (ph+q[:5])
        direrr=[]
        for g in range(5):
            # Includes actual angular frequencies beyond 256 in the model
            # pressure pairing, using the full old endpoint H^-1 error.
            full=np.linalg.norm(P[:,g]*np.sqrt(1+(3*np.arange(772))**2))*src['heightError'][-1]
            best=[np.zeros(y.shape[1])]
            for stop,k in enumerate(RANK):
                best.append(np.min([best[start]+absbound(np.linalg.norm(P[(0 if not start else RANK[start-1]+1):k+1,g])*src['heightError'][stop]) for start in range(stop+1)],axis=0))
            tail=np.linalg.norm(P[257:,g]*np.sqrt(1+(3*np.arange(257,772))**2))*src['heightError'][-1]
            dp=np.minimum(full,best[-1]+tail)
            idx=next(k for k,v in enumerate(RANK) if v>=g)
            direrr.append(absbound(dp+src['pressureError'][idx]+absbound(r[g]*En)+(b[g]+roundfee[g])*L+1e-12*(1+abs(P[:257,g])@abs(y))))
        radii=np.array(direrr);best=abs(cen)>radii
        # Opposite (odd) tests vanish exactly for each even cap row, by reflection.
        path=dest/(side+'-five-complete-wave-cap-rows.npz')
        np.savez_compressed(path,centers=cen,radii=radii,capFunctionalEnergy=r,capFunctionalL2=b+roundfee,midpointTraceL2=L,midpointTraceTentEnergy=En,shapeFull=[5,130])
        result[side]=dict(middleT=Tmax,signedCounts=best.sum(axis=1).tolist(),signedMean=best[:,:2].tolist(),energy=r.tolist(),boundary=b.tolist(),primitiveRound=roundfee.tolist(),meanCenter=cen[:,:2].tolist(),meanRadii=radii[:,:2].tolist(),meanL=L[:2].tolist(),meanE=En[:2].tolist(),sha256=hashfile(path))
    print(json.dumps(result,allow_nan=False,sort_keys=True))
    (dest/'cap-and-wave.json').write_text(json.dumps(result,allow_nan=False,sort_keys=True)+'\n')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('base',type=Path);p.add_argument('result',type=Path);args=p.parse_args();price(args.base,args.result,args.result)
