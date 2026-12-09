"""Measure the symmetrized angular return on the actual high material gradient bands."""
import argparse
import gzip
import hashlib
import io
import json
from pathlib import Path

import numpy as np

from r633_band_returns_of_the_material_response import (
    CLOCK, ORIGINAL, SMOOTH, angular_second, legendre_cells, sample)
from r633_frozen_raw_coefficients import CELLS, FIELD, GEO, JETS, META, TINY, UP, checked, mx
from material_terminal_slab import Basis, PhysicalField, on_cell
from r508_material_scalar import Ball, Scalar

K = 64
KA = 32
KU = 32
OUT = 354 + KU
BAND = 128
REF_RAW = '4abf34c088b02738c5cc81f940294878221b609c7844274a212bf8430faf33c1'
OBS = 'e67293f1e9434f003f9fa54d621bef7fe3d1c95d783c0d3803f9fa6c17e9a528'
FLOAT_FEE = 1.0e-10

def fit(z, parity, degree, basis, first=None, second=None):
    half=basis.n//2+1
    value=np.broadcast_to(z.c,(half,))
    all_values=np.r_[value,(-1 if parity else 1)*value[-2:0:-1]]
    f=np.fft.rfft(all_values)[:degree+1]/basis.n
    coeff=(-2*f.imag if parity else 2*f.real).copy()
    coeff[0]=0. if parity else coeff[0]*.5
    j=np.arange(degree+1)
    ix=j[:,None]*np.arange(half)[None,:]%basis.n
    tab=basis.root.imag[ix] if parity else basis.root.real[ix]
    trial=coeff@tab
    error=np.max(abs(value-trial)+np.broadcast_to(z.r,(half,)))
    error+=3e-12*(1+max(abs(value))+np.sum(abs(coeff)))
    d=np.pi/basis.n
    allowances=[]
    if first is not None:allowances.append(d*(first/3+j@abs(coeff)))
    if second is not None:allowances.append(d*d*.5*(second/9+(j*j)@abs(coeff)))
    return coeff,float((error+min(allowances))*UP+TINY)

def at(c,index):
    a=np.asarray(index)
    return np.where((a>=0)&(a<len(c)),c[np.clip(a,0,len(c)-1)],0.)

def multiply(c,x,rows,cols):
    """Real physical orthonormal cosine outputs; input cosine for x=0, sine for x=1."""
    k=np.asarray(rows)[:,None];j=np.asarray(cols)[None,:]
    if x:
        m=.5*(np.sign(j-k)*at(c,abs(j-k))+at(c,k+j))
        m=np.where(k==0,at(c,j)/np.sqrt(2),m)
        return np.where(j==0,0.,m)
    m=.5*(at(c,abs(j-k))+at(c,j+k)+(k==j)*c[0])
    m=np.where(k==0,at(c,j)/np.sqrt(2),m)
    m=np.where(j==0,at(c,k)/np.sqrt(2),m)
    return np.where((k==0)&(j==0),c[0],m)

def op(a):
    return float(min(np.linalg.norm(a,'fro'),
        np.sqrt(np.linalg.norm(a,1)*np.linalg.norm(a,np.inf)))*UP+TINY)

def norm_symmetric(a):
    a=(a+a.T)*.5
    e,u=np.linalg.eigh(a)
    n=a.shape[0]
    normal=np.linalg.norm(u.T@u-np.eye(n),'fro')+FLOAT_FEE*(1+np.linalg.norm(u,'fro')**2)
    residual=np.linalg.norm(a@u-u*e,'fro')+FLOAT_FEE*(1+np.linalg.norm(a,'fro'))*(1+np.linalg.norm(u,'fro'))
    if normal>=.5:raise ValueError('eigenvector factor lost orthogonality')
    return min(op(a),float(((np.max(abs(e))*np.sqrt(1+normal)+residual)/np.sqrt(1-normal))*UP+TINY))

def complex_co(c,odd):
    z=np.asarray(c,dtype=complex)*( (-.5j) if odd else .5 )
    z[0]=0 if odd else c[0]
    return np.r_[np.conj(z[:0:-1]),z]

def real_co(z,odd):
    q=z[len(z)//2:]
    c=-2*q.imag.copy() if odd else 2*q.real.copy()
    c[0]=0 if odd else q[0].real
    return c

def vcoeff(u,t,s):
    c,b,g=[complex_co(v,i==1) for i,v in enumerate(u)]
    co=complex_co(t,False);si=complex_co(s,True)
    return (real_co(np.convolve(c,co)+np.convolve(b,si),False),
            real_co(np.convolve(b,co)+np.convolve(g,si),True))

def kernel(am, amin, amax, error_a):
    # The 64 exterior rows hit only the first 96 exterior columns through
    # a degree-32 weight, including its complete finite projection correction.
    p=np.arange(355);r=np.arange(355,355+K);w=np.arange(355,355+OUT)
    pp=multiply(am,0,p,p);rp=multiply(am,0,r,p);pw=multiply(am,0,p,w[:KA])
    assert amin>error_a
    coeff_error=FLOAT_FEE*(1+np.sum(abs(am)))
    y=np.linalg.solve(pp,pw)
    residual=np.linalg.norm(pp@y-pw,'fro')+FLOAT_FEE*(1+np.linalg.norm(pp,'fro'))*(1+np.linalg.norm(y,'fro'))
    residual+=coeff_error*(1+np.linalg.norm(y,'fro'))
    sa=multiply(am,0,r,w)
    sa[:,:KA]-=rp@y
    solve=op(rp)*residual/(amin-error_a)+FLOAT_FEE*(1+np.linalg.norm(y,'fro'))*(1+np.linalg.norm(rp,'fro'))
    solve+=coeff_error*(2+np.linalg.norm(y,'fro'))
    # Recover true weighted Schur form by its two least-square extensions.
    perturb=error_a*np.sqrt(amax/amin*(amax+error_a)/(amin-error_a))
    return sa,(perturb+solve)*UP+TINY

def local_matrix(basis,vals,second,ar,da,g,rec,prior,F,qc):
    aa,er_a=fit(ar,0,KA,basis,first=prior['A_a']);er_a=(er_a+da)*UP+TINY
    amin=g['amin']/UP;amax=g['Amax']*UP
    schur,ds=kernel(aa,amin,amax,er_a)
    coeff=[];err=[]
    for i,(z,odd,degree) in enumerate(zip(vals,[1,0,0,1,0,0,1],[K,K,KU,KU,KU,K,K])):
        c,e=fit(z,odd,degree,basis,second=second[i]);coeff.append(c);err.append(e)
    fc=(3*F/g['W']*g['J']/amin)*g['w']*UP
    er3=err[5]+1.54*fc;er4=err[6]+.72*fc
    drh=np.hypot(1062*err[0]+er3,1062*err[1]+er4)*UP+TINY
    drl=np.hypot(3*(354-BAND)*err[0]+er3,3*(354-BAND)*err[1]+er4)*UP+TINY
    jh=np.arange(355-BAND,355);jl=np.arange(355-BAND);rr=np.arange(355,355+K);kk=np.arange(355,355+OUT)
    R=np.column_stack([-multiply(coeff[0],1,rr,jh)*(3*jh)+multiply(coeff[5],0,rr,jh),
        multiply(coeff[1],0,rr,jh)*(3*jh)+multiply(coeff[6],1,rr,jh)])
    sr=R.T@schur
    r=op(R)
    # The radii include dot products and the representation of mode masses.
    prod=FLOAT_FEE*(1+np.linalg.norm(R,'fro'))*(1+np.linalg.norm(schur,'fro'))
    u=coeff[2:5];eu=(err[3]+max(err[2],err[4]))*UP
    t,s,tiny,_=qc;alpha=rec['alpha']['alphaDelta'];normu=prior['Uref'];price=[]
    for qid in range(2):
        valsq=[]
        for tb,sb in zip(t[:,:,qid],s[:,:,qid]):
            vc,vs=vcoeff(u,tb,sb)
            qnorm=np.hypot(np.sum(abs(tb)),np.sum(abs(sb)))
            dy=((eu+alpha*normu)*qnorm+(1+alpha)*(normu+eu)*tiny[qid]+
                FLOAT_FEE*(1+qnorm)*(1+sum(np.sum(abs(v)) for v in u)))*UP+TINY
            wh=np.column_stack([multiply(vc,0,kk,jh),multiply(vs,1,kk,jh)])
            wl=np.column_stack([multiply(vc,0,kk,jl),multiply(vs,1,kk,jl[1:])])
            rhh=sr@wh;rhl=sr@wl;hout=op(wh);lout=op(wl)
            # r(l) has identically zero trial when K <= BAND; error only.
            eh=amax*(drh*(hout+dy)+r*dy)+ds*r*hout
            ex=amax*(drh*(lout+dy)+r*dy+drl*(hout+dy))+ds*r*lout
            hh_round=FLOAT_FEE*(1+np.linalg.norm(sr,'fro'))*(1+np.linalg.norm(wh,'fro'))+prod*hout
            hl_round=FLOAT_FEE*(1+np.linalg.norm(sr,'fro'))*(1+np.linalg.norm(wl,'fro'))+prod*lout
            center=norm_symmetric(rhh);cross=op(rhl)
            valsq.append([center,cross,eh+hh_round,ex+hl_round,
                          amax*drl*(lout+dy),center+eh+hh_round,cross+ex+hl_round])
        price.append((np.max(valsq,axis=0)*UP+TINY).tolist())
    return dict(prices=price,weightError=er_a,schurPerturbation=ds,
                coefficientErrors=err,rHighError=drh,rLowError=drl,rCenterNorm=r)

def measure(root,cells,n,joint=None):
    checked(root/'meta.json',META);checked(root/'jets.bin',JETS)
    clock=[json.loads(r) for r in checked(root/'all-clock.ndjson',CLOCK).splitlines()]
    eclock=np.array([r['r'] for r in clock])
    geo=json.loads(gzip.decompress(checked(root/'geo.zip',GEO,'full-material-coefficient-budgets.json.gz')))
    with np.load(io.BytesIO(checked(root/'actual-r607-bivariate-jets.npz',FIELD))) as v:
        nodes,reg,slv,sl,sr,cuts,low=[v[n] for n in ('nodes','regular','sleeve','sl','sr','lowGrid','low')]
    with np.load(io.BytesIO(checked(root/'two-tests17.zip',SMOOTH,'smooth.npz'))) as v:
        fields=v['polynomials'][:,0];first=int(v['first'])
        assert np.all(v['mask']) and np.array_equal(v['nodes'],nodes[first:first+len(fields)+1])
    if not np.array_equal(nodes,geo['nodes']):raise ValueError('material mesh mismatch')
    pieces={r['cell']:r for r in map(json.loads,checked(root/'bands.zip',REF_RAW,'raw-path-all.jsonl').splitlines())}
    previous={r['cell']:r for r in map(json.loads,checked(root/'bands.zip',OBS,'two-band-material-returns.jsonl').splitlines())}
    assert sorted(pieces)==sorted(previous)==list(CELLS)
    from r633_frozen_raw_coefficients import CLOCK as TRUE_CLOCK
    from nonlinear_optical_exterior_mass import field_rows
    from p24_wave_exterior import Angular
    mw=json.loads(checked(root/'r607-wave-clock.json',TRUE_CLOCK))
    mwends=np.asarray([r['r'] for r in mw])
    Z=Scalar(root/'meta.json',root/'jets.bin')
    bs=Basis(n);half=n//2+1
    for name in ('v','dy','dyy','J','JJ'):
        v=getattr(bs,name)
        setattr(bs,name,Ball(v.c[...,:half].copy(),np.broadcast_to(v.r,v.c.shape)[...,:half].copy()))
    af=PhysicalField(Z,bs);ang=Angular(Z,256)
    for i in cells:
        if i not in CELLS:raise ValueError('not a covered patch element')
        rec=pieces[i];prior_read=previous[i]
        stored={(v['l'],v['r']):v for v in prior_read['physicalPieces']}
        g=geo['rows'][i]['G'];rows=[]
        for x,y,region,prior in rec['parts']:
            k=np.searchsorted(cuts,x,'right')-1
            e=reg[i]+low[k]
            if x<sl[i]:e=e+slv[i,0]
            if y>sr[i]:e=e+slv[i,1]
            e=e*UP+TINY
            split=np.r_[x,eclock[(x<eclock)&(eclock<y)],y]
            for l,r in zip(split,split[1:]):
                orig=stored.pop((float(l),float(r)))
                j=np.searchsorted(eclock,l,'right');w=mw[np.searchsorted(mwends,l,'right')]
                assert clock[j]['l']<=l<r<=clock[j]['r'] and w['l']<=l<r<=w['r']
                vals=sample(af,clock[j],l,r,e,g,w)
                curvature=angular_second(field_rows(ang,w['i'],l,r),e,w,g,prior,orig['force'])
                base=on_cell(af,clock[j],l,r,physical=True)
                ar=(-base[6]*base[9]).rng()
                qc=legendre_cells(fields[i-first],nodes[i],nodes[i+1],l,r)[0]
                box=(joint or local_matrix)(bs,vals,curvature,ar,g['dA']*UP,g,rec,prior,orig['force'],qc)
                rows.append(dict(l=float(l),r=float(r),region=region,**box))
        if stored:raise ValueError('unpriced physical pieces')
        if joint is not None:
            print(json.dumps(dict(cell=i,combined=[max(row['joint'][j]['complete'] for row in rows) for j in range(2)],rows=rows),separators=(',',':'),allow_nan=False),flush=True)
            continue
        price=np.max([x['prices'] for x in rows],axis=0)
        old=np.asarray(prior_read['form'][2])
        bound=np.minimum(old,price[:,[4,6,5]])
        print(json.dumps(dict(cell=i,band=BAND,sourceDegree=K,weightDegree=KA,trialDegree=KU,
            old=old.tolist(),new=price[:,[4,6,5]].tolist(),combined=bound.tolist(),rows=rows),
            separators=(',',':'),allow_nan=False),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('cells',type=int,nargs='+')
    args=p.parse_args();measure(args.root,args.cells,4096)
