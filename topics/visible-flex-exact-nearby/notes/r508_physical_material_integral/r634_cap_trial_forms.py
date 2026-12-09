"""Read signed P4 whole-cap bilinear forms and preserve natural outer Dirichlet extensions."""
import argparse, hashlib, io, json, math, struct, zipfile
from pathlib import Path
from fractions import Fraction
import numpy as np
from numpy.polynomial import legendre as leg

FILES={
'north':('9ad0ba08cc89a154cb802c064f63a9934c8af5af27e851a0348827a8fc866248','724cf5bb8c6898718b8bfaefc1c40862d8dd6124e728a33f9b73bf2a4f349547','6102dc97a6dcec79972c400d7785745f2b27d2c28bbc707710271c2a9b4e3f92'),
'south':('9b6d1f585e1d4c2b995a7d0a58655777508ca373a1f3034e015c9c8e12d129fc','b6ed32f68087523ca5a55deaffd6e5b7c605528a768968cb8f6f0491b0bad4ff','ea525b4f8d1777c07f769b4a86d3b1dc22bfe937ba293e8eeebed7a12e63b437')}
BANK='c70c196d604d6be3ad15b8b0e8b71164a986b8ede85ec9a5ff47f1dcf251c3af'
SURVEY='8877a135c7de8b991d1c9b263743af1c61acdf4e90bed278f48e0b04cfae7ac6'
def sha(v):return hashlib.sha256(v).hexdigest()
def get(base,zname,suffix,checksum):
    with zipfile.ZipFile(base/(zname+'.zip')) as z:
        names=[n for n in z.namelist() if n.endswith(suffix)]
        assert len(names)==1
        raw=z.read(names[0])
        assert sha(raw)==checksum
    return np.load(io.BytesIO(raw),allow_pickle=False)
def bank_bounds(base,bounds):
    path=base/'banks.zip'
    assert sha(path.read_bytes())==BANK
    se={side:[] for side in bounds}
    hashes=[]
    with zipfile.ZipFile(path) as z:
        for nm in sorted(n for n in z.namelist() if n.endswith('rows.bin')):
            raw=z.read(nm);hashes.append(sha(raw))
            assert raw[:10]==b'MTERM001\x08\x04'
            p=10
            while p<len(raw):
                hdr=struct.unpack_from('<10d',raw,p);p+=80
                sides=[side for side,(a,b) in bounds.items() if hdr[0]<b and hdr[1]>a]
                envelope=np.zeros(4)
                for i in range(32):
                    count=struct.unpack_from('<H',raw,p)[0];p+=2
                    if sides and i<16 and count:
                        y=np.frombuffer(raw,dtype='<f8',offset=p,count=count)
                        envelope[i//4]+=abs(y[0])+2*np.sum(abs(y[1:]))
                    p+=8*count
                for side in sides:se[side].append((hdr[:6],envelope.copy()))
            assert p==len(raw)
    assert len(hashes)==24
    return se,sorted(hashes)
def geometry(base,side):
    p=base/'r614.zip';assert sha(p.read_bytes())==SURVEY
    with zipfile.ZipFile(p) as z:
        g=json.loads(z.read('positive-receipt.json'))
    assert g['inputs']['candidateSHA256']=='6aaa234a831c20fa327dfacb99c3ddb9dc194c4b10890e8b663fbf1d56f7c2f6'
    assert g['inputs']['allowanceSHA256']=='753a7cefa312b5a658b050c5b5f5a9b31d29e5200eee9b96499c19e598f647fd'
    rows=g['cases']['actual']['summary']; half=rows[:2] if side=='south' else rows[2:]
    mx=lambda k: max(r[k] for r in half)*1.0000001+1e-100
    f=.6443 if side=='south' else 1.1245
    J=f**(-1.5)*1.0000001; dW=1.501*mx('dW')/f
    dk=2.4**2*(2502*8.449e-13+1e-10)+31*1.235*8.449e-13
    return np.array([mx('dD'),J*mx('dM')+.421*dW,J*(mx('dX')+mx('F')/(.5506 if side=='south' else .4723))+2.061*dW,2*J*dk+64*dW+3*2.4**2*J*mx('F')/f])*1.000001+1e-100
def zero_radii(side,nom,phys,ns):
    j=np.arange(ns);pad=4e-13 if side=='south' else 4e-12
    zeta=1.276 if side=='south' else 3.043
    ds=lambda gram: np.maximum(0,np.diagonal(gram,axis1=-2,axis2=-1)[..., :ns])
    # Raw uncorrected pressure. Absolute and signed Gram diagonals use the same singleton price.
    spectral=lambda g: 1.00001*np.sqrt(1.00001*ds(g)+1e-100)
    endp=spectral(nom['endPressureSquare'])+1.00001*nom['endPressureError'][:ns]+1e-100
    pd=endp+.451*3*j
    pdt=3*771*endp+3e5*3*j+.451*(3*j)**2
    rs=1.00001*(np.sqrt(pad/.05)*pd+1.2*pad*np.sqrt(pad/.05)*(3e5*3*j+3*(3*j)**2+10*pdt+2e4*pd+66+zeta*pd))
    nominal=1.00001*(rs+spectral(nom['signedCenterGrams']).sum(axis=0)+spectral(nom['errorGramsOnAbsoluteCoefficients']).sum(axis=0))
    gs=phys['slots'];rad=phys['radii']
    bulk=spectral((gs[:3]+rad[:3]).sum(axis=0))
    near=spectral(phys['rootAngular']+phys['rootRadius'] if side=='north' else gs[3]+rad[3])
    weak=1.00001*phys['weak'][:,:ns].max(axis=0)
    ca,cb=phys['capConstants']
    polar=1.00001*(ca*abs(phys['cutMean'][:ns])+cb*spectral(phys['cutOsc']+phys['cutOscRadius']))
    return 1.00001*(nominal+bulk+near+weak+polar)+1e-90
def read(base,side):
    field,nom,phy=FILES[side];tag=side[0]
    f=get(base,side,'-turn-trials-00.npz',field)
    m=get(base,tag+'mom','-physical-legendre-moments.npz',str(f['momentSHA']))
    n=get(base,tag+'_nom','-model-residual-gram-00.npz',nom)
    p=get(base,tag+'_weak','-grams.npz' if side=='north' else '-and-polar.npz',phy)
    return f,m,n,p
def basis():
    vals=np.zeros((5,5));vals[0,:2]=[.5,-.5];vals[1,:2]=[.5,.5]
    for d in range(2,5):vals[d,d-2],vals[d,d]=-1/(2*d-1),1/(2*d-1)
    slopes=np.array([np.pad(2*leg.legder(v),(0,1)) for v in vals])
    return vals,slopes
def products(left,right):
    t=np.zeros((5,5,9))
    for i,l in enumerate(left):
        for j,r in enumerate(right):
            c=leg.legmul(l,r);t[i,j,:len(c)]=c
    return t
V,T=basis()
DD,DV,VV=products(T,T),products(T,V),products(V,V)
def element(moment,h,modes):
    i,j=modes[:,None],modes[None,:];d,s=abs(i-j),i+j
    norm=np.where(modes==0,np.sqrt(.5),1.)
    def radial(prod,channel):
        return np.einsum('abk,km->abm',prod,moment[:,channel,:127],optimize=True)
    D=radial(DD,0)/h**2;S=radial(DV,1)/h;G=radial(VV,2);Z=radial(VV,3)
    X=3*j*(S[:,:,s]+np.sign(j-i)*S[:,:,d])
    B=(-D[:,:,d]-D[:,:,s]+X+X.transpose(1,0,3,2)-9*i*j*(G[:,:,d]-G[:,:,s])-Z[:,:,d]-Z[:,:,s])*(norm[:,None]*norm[None,:])
    return B.transpose(0,2,1,3).reshape(320,320)
def root_primitive(moment,h,C):
    # Ordered trial (left) and a radially constant angular test (right).
    # The true polar extension of that test is charged separately.
    j=np.arange(772);i=np.arange(64)[:,None];total=i+j;diff=abs(i-j)
    scale=np.where(i==0,math.sqrt(.5),1)*np.where(j==0,math.sqrt(.5),1)
    def radial(v,ch):
        return np.pad(v@moment[:5,ch],((0,0),(0,128)))
    s=radial(T,1)/h;g=radial(V,2);w=radial(V,3)
    A=(3*j*(s[:,total]+np.sign(j-i)*s[:,diff])-9*i*j*(g[:,diff]-g[:,total])-w[:,diff]-w[:,total])*scale
    return np.einsum('aik,aij->jk',C,A,optimize=True)
def wing(base,out,side,inputs,rows,hashes):
    f,m,n,p=inputs;modes=f['modes'];nodes=f['nodes'];c=f['coefficients'][:,:,:,:5];cut=f['outerHeight'][:,:5]
    assert modes.tolist()==list(range(64)) and np.array_equal(m['nodes'],nodes)
    assert sorted(m['hashes'])==hashes and np.array_equal(f['legendreCoefficients'],V)
    assert np.array_equal(c[:-1,1],c[1:,0])
    assert np.array_equal((c[-1,1] if side=='south' else c[0,0]),np.eye(64)[:,:5])
    assert np.array_equal(cut,c[0,0] if side=='south' else c[-1,1])
    mom=m['moments'];cap=.225620999 if side=='south' else .143429934
    Q=3*modes; constant=3*cap*modes
    form=cut.T@(constant[:,None]*cut)
    full=np.zeros((772,5));full[:64]=constant[:,None]*cut
    err=np.zeros((5,5)); mag=np.zeros((5,5)); absNorm=[np.zeros((5,5)) for _ in range(4)]
    baseDelta=geometry(base,side)
    br=sorted(rows,key=lambda ent:ent[0][0]); start=0
    for e,(ll,rr) in enumerate(zip(nodes,nodes[1:])):
        h=rr-ll
        while start+1<len(br) and br[start][0][1]<=ll:start+=1
        last=start
        while last+1<len(br) and br[last+1][0][0]<rr:last+=1
        sub=br[start:last+1]
        assert sub[0][0][0]<=ll and rr<=sub[-1][0][1]
        header=np.max([a[0][2:] for a in sub],axis=0)
        amp=np.max([a[1] for a in sub],axis=0)*1.000001
        delta=baseDelta+11*header+1e-15
        # 81 from summing the physical Legendre coefficients of a product.
        delta+=81*2e-8*amp
        field=c[e];flat=field.reshape(320,5)
        form+=flat.T@element(mom[e],h,modes)@flat
        full+=root_primitive(mom[e],h,field)
        coef=np.einsum('ap,aik->pik',V,field);der=np.einsum('ap,aik->pik',T,field)/h
        fY=lambda a:np.sqrt(np.sum((h/(2*np.arange(5)+1))[:,None,None]*a*a,axis=(0,1)))
        # Independent absolute envelopes also bound coefficient assembly cancellation.
        vabs=np.einsum('ap,aik->pik',abs(V),abs(field));tabs=np.einsum('ap,aik->pik',abs(T),abs(field))/h
        y=fY(coef)+1e-12*fY(vabs)+1e-80;t=fY(der)+1e-12*fY(tabs)+1e-80;a=fY(coef*Q[None,:,None])+1e-12*fY(vabs*Q[None,:,None])+1e-80
        vt,tt,at=fY(vabs),fY(tabs),fY(vabs*Q[None,:,None])
        slots=lambda t,a,y:[np.outer(t,t),np.outer(t,a)+np.outer(a,t),np.outer(a,a),np.outer(y,y)]
        for k,xy in enumerate(slots(t,a,y)):err+=delta[k]*xy;absNorm[k]+=xy
        for k,xy in enumerate(slots(tt,at,vt)):mag+=amp[k]*xy
    # For arithmetic absolute envelope in the five temporal shape functions,
    # normalized L2 -> point bounds for a degree-four polynomial cost <=5.
    # The extra angular abs convolution is bounded by the bank's l1 coefficient envelope.
    err=1.00001*(err+1e-8*mag+1e-12)
    J=np.arange(5); pad=4e-13 if side=='south' else 4e-12
    capdef=.00015 if side=='south' else .00012
    cutnorm=np.sqrt(((np.sqrt(1+Q*Q))[:,None]*cut**2).sum(axis=0))
    err+=1.00001*(capdef*np.outer(cutnorm,cutnorm)+pad*(3.3*9*np.outer(J,J)+66))
    r=zero_radii(side,n,p,5)
    err=1.00001*(err+np.outer(r,r))+1e-95
    pos=np.array([form[i,i]-err[i,i]-sum(abs(form[i,j])+err[i,j] for j in range(1,5) if i!=j) for i in range(1,5)])
    assert np.isfinite(form).all() and np.isfinite(err).all() and np.max(abs(form-form.T))<1e-10
    assert (form[0,0]+err[0,0])<0 and min(pos)>0
    # Since the positive subspace has codimension one, its Schur inverse also controls the mean-feedback sign.
    result=dict(form=form.tolist(),entryRadius=err.tolist(),residual=r.tolist(),positiveRows=pos.tolist(),interval00=[form[0,0]-err[0,0],form[0,0]+err[0,0]], bankCells=len(br), sanity=float(np.max(abs(form-f['modelRestrictedOutwardPressure'][:5,:5]))))
    np.savez_compressed(out/(side+'-cap-trial-and-all-primitive.npz'),form=form,entryRadius=err,rootModelFreePressure=full,zeroEnergy=r)
    return result
def verify_quadrature():
    x,w=leg.leggauss(8)
    z=list(map(Fraction.from_float,x));v=list(map(Fraction.from_float,w))
    for n in range(12):
        target=Fraction(0) if n%2 else Fraction(2,n+1)
        assert abs(sum(vv*zz**n for vv,zz in zip(v,z))-target)<Fraction(1,10**14)
    for n in range(9):
        unit=np.eye(9)[n]
        assert sum(abs(leg.leg2poly(unit)))<1000
def main():
    verify_quadrature()
    p=argparse.ArgumentParser();p.add_argument('base',type=Path);p.add_argument('out',type=Path);a=p.parse_args()
    a.out.mkdir(exist_ok=True,parents=True)
    inputs={s:read(a.base,s) for s in FILES};bounds={s:(i[0]['nodes'][0],i[0]['nodes'][-1]) for s,i in inputs.items()}
    rows,hashes=bank_bounds(a.base,bounds)
    output={s:wing(a.base,a.out,s,i,rows[s],hashes) for s,i in inputs.items()}
    (a.out/'cap-bilinear-test.json').write_text(json.dumps(output,sort_keys=True,allow_nan=False)+'\n')
    print(json.dumps(output,sort_keys=True,allow_nan=False))
if __name__=='__main__':main()
