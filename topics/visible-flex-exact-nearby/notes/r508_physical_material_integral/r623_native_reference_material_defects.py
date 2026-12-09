"""Full cubic-reference action on the four correlated original material fields."""
import argparse
import bisect
import ctypes
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

from r607_south_physical_dtn import CollarBank, digest
from r623_adaptive_cap_wave import BANK_SHA
from r623_adaptive_reference_residual import Synthesis
from r623_original_material_turn_correctors import affine_basis
from r623_two_material_responses import NAMES, TURN

LD=np.longdouble
MASS=np.r_[1.,np.full(354,.5)].astype(LD)
MODE=(3*np.arange(355)).astype(LD)
SQRTM=np.sqrt(MASS)
RAYS=np.array([[33/64,1.],[1.,-5/8]],dtype=LD)
NORMS=np.tile(np.sum(RAYS*RAYS,axis=1),2)
WEIGHTS='3b722cd74c8817af821c1a154a2fd195e2625374f7814d920f07c919e7a15231'
SOURCES='3bc9b378e6a56ccfd4bd8f225c9eecba1c158f638013fddfab18e57b1bee8279'
MESH='83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff'
TURN_SHA=('e5f68a866442b081f29af9bfefe2548fc904ca0d1988079b104aeb3b761f4221',
          '646b90d740e7c9e0cfdf3b58aec72effe4c71e3b3dade4d0b43d7452d1fd8ce9')
EXTRA='1565cfd18968f640b66f16a3e8f6bfced380b670fb4d16260928bb5f0fa37bd3'
UP=1.00000005
SMALL=1.e-100


def only(root,name,wanted=None):
    files=list(root.rglob(name))
    if len(files)!=1 or (wanted and digest(files[0])!=wanted):
        raise ValueError(('missing or changed member',name))
    return files[0]


def ld(x):
    return LD(str(x.numerator))/LD(str(x.denominator))


def leg(x,n):
    x=np.asarray(x,dtype=LD)
    out=np.empty(x.shape+(n+1,),dtype=LD)
    out[...,0]=1
    if n:out[...,1]=x
    for k in range(1,n):
        out[...,k+1]=((2*k+1)*x*out[...,k]-k*out[...,k-1])/(k+1)
    return out


def gauss():
    n=12
    def pair(t):
        a,b=Q(1),t
        for j in range(1,n):
            a,b=b,((2*j+1)*t*b-j*a)/(j+1)
        return a,b
    seeds=np.polynomial.legendre.leggauss(n)[0]
    x=[];w=[]
    for seed in seeds:
        mid=Q(float(seed));a,b=mid-Q(1,10**12),mid+Q(1,10**12)
        if not -1<a<b<1 or pair(a)[1]*pair(b)[1]>=0:raise ArithmeticError('Gauss signs')
        for _ in range(70):
            m=(a+b)/2
            if pair(a)[1]*pair(m)[1]<=0:b=m
            else:a=m
        m=(a+b)/2;A,B=pair(m)
        der=n*(A-m*B)/(1-m*m)
        if abs(der)<1:raise ArithmeticError('Gauss derivative')
        x.append(ld((m+1)/2));w.append(ld(1/((1-m*m)*der*der)))
    x,w=np.array(x),np.array(w)
    T=leg(2*x-1,12); ant=np.empty((12,12),dtype=LD);ant[:,0]=x
    for k in range(1,12):ant[:,k]=(T[:,k+1]-T[:,k-1])/(2*(2*k+1))
    A=(ant*(2*np.arange(12)+1))@(T[:,:12].T*w)
    if np.max(np.sum(abs(A),axis=1))>4 or np.max(abs(w.sum()-1))>2e-17:
        raise ArithmeticError('Gauss normalization')
    return x,w,A


def packed_phi(a,b,l,r,x):
    # Do not subtract rounded absolute meridional times.
    h=ld(b-a);z=ld((2*l-a-b)/(b-a))+ld(2*(r-l)/(b-a))*x
    L=leg(z,6);phi=np.empty((len(x),7),dtype=LD);dphi=phi.copy()
    phi[:,0]=(1-z)/2;phi[:,1]=(1+z)/2;dphi[:,0]=-1/h;dphi[:,1]=1/h
    for k in range(2,7):
        phi[:,k]=(L[:,k]-L[:,k-2])/(2*k-1);dphi[:,k]=2*L[:,k-1]/h
    return phi,dphi,L[:,:6]


def moments(fft,y,odd):
    n=fft.n;half=n//2
    y=np.asarray(y,dtype=float)
    a=y[...,:half].copy()
    if odd:
        a[...,0]=0.
        a[...,1:]-=y[...,:half:-1]
    else:
        a[...,1:]+=y[...,:half:-1]
    v=fft.grid(a/n,int(odd))[...,:355]
    if not odd:v+=y[...,half,None]*((-1.)**np.arange(355))/n
    return v.astype(LD)


def vnorm(a):
    return np.sqrt(np.sum(a*a*MASS,axis=-1))


def momnorm(a):
    return np.sqrt(np.sum(a*a/MASS,axis=-1))


def fields(z):
    out=[]
    for k in (0,2):
        out.extend(np.einsum('sjc,c->sj',z[:,:,k:k+2],w) for w in RAYS)
    return np.stack(out,axis=1)


def correction(root,nodes,side):
    loc=only(root,side+'-continuous-turn-residuals.npz',TURN_SHA[side=='north'])
    with np.load(loc,allow_pickle=False) as q:
        e=int(q['element']);p=q['ports'].astype(LD)
        trial=str(q['trialSHA'])
    with np.load(only(root,side+'-singular-material-correctors.npz',trial),allow_pickle=False) as z:
        V=z['parameters'].astype(LD)
        if not np.array_equal(z['nodes'],nodes[e:e+2]) or not np.array_equal(z['signedPorts'],p):
            raise ValueError('different delta correction')
    a,b=map(Q,nodes[e:e+2]);t=Q(TURN[side=='north'][side=='south'])
    X,D,H,trace=affine_basis(a,t,b)
    # The stored trial uses the orthonormal real cosine coefficients, whereas
    # the original material basis uses ordinary cosines. The pressure is dual.
    V=np.einsum('ajk,wk->awj',V,RAYS)/SQRTM
    V=np.concatenate((V,V),axis=1)
    p=np.einsum('jk,wk->wj',p,RAYS)*SQRTM
    return dict(e=e,X=X,D=np.asarray(D,dtype=LD),H=np.asarray(H,dtype=LD),V=V,
                t=t,trace=np.asarray(trace,dtype=LD),pressure=np.concatenate((p,p),axis=0))


def side_files(root,side):
    d=only(root, 'part.json').parent
    info=json.loads((d/'part.json').read_text())
    if info['side']!=side or info['names']!=NAMES or info['originalMesh']!=MESH:
        raise ValueError('incorrect original material field')
    data={}
    for name in ('nodes.npy','values.npy','interiors.npy','parameters.npy'):
        data[name]=np.load(only(root,name,info['files'][name]),mmap_mode='r',allow_pickle=False)
    return info,data


def native_coeff(fft,bank,j):
    raw=bank.coeff(j).copy()
    raw[:,:,1:]*=2
    scale=np.sum(np.abs(raw,dtype=LD),axis=(1,2))*UP+SMALL
    grid=fft.grid(raw,np.array([0,1,0,0])[:,None])
    return grid,scale


def weak_densities(fft,s,D,S,G,V):
    # s has physical time samples then (value,radial,angular), directions, angles.
    v,p,a=s[:,0],s[:,1],s[:,2]
    g=-D[:,None,:]*p-S[:,None,:]*a
    A=-S[:,None,:]*p-G[:,None,:]*a
    q=-V[:,None,:]*v
    return moments(fft,g,False),moments(fft,A,True),moments(fft,q,False)


def tenor(fft,v,p):
    return np.stack((fft.grid(v,0),fft.grid(p,0),fft.grid(-MODE*v,1)),axis=1)


def dual_polynomials(a,b,l,r,x,z,corrector):
    phi,dp,leg5=packed_phi(a,b,l,r,x)
    v=np.einsum('qs,scj->qcj',phi,z)
    # Form the endpoint difference before applying 1/h.
    p=((z[1]-z[0])[None]+np.einsum('qs,scj->qcj',2*leg5[:,1:6],z[2:]))/ld(b-a)
    corr=None
    if corrector:
        X=corrector['X'];i=bisect.bisect_right(X,l)-1
        y=ld((l-X[i])/(X[i+1]-X[i]))+ld((r-l)/(X[i+1]-X[i]))*x
        vdm=np.stack([np.ones_like(y),y,y*y,y*y*y,y*y*y*y,y*y*y*y*y,y*y*y*y*y*y],axis=1)
        vd=vdm@corrector['H'][i].T; dd=vdm[:,:6]@corrector['D'][i].T
        V=corrector['V']
        vc=np.einsum('qk,kcj->qcj',vd,V);pc=np.einsum('qk,kcj->qcj',dd,V)
        corr=(vc,pc)
    return phi,dp,leg5,v,p,corr


def bank_slice(bank,a,b):
    j=bisect.bisect_right(bank.starts,float(a))-1
    if j>=0 and Q(float(bank.rows[j][0][0]))>a:j-=1
    if j<0:raise ValueError('before original bank')
    while a<b:
        left,right=map(Q,bank.rows[j][0][:2]);end=min(b,right)
        if not left<=a<end<=right:raise ValueError('original bank coverage')
        yield j,a,end
        j+=1;a=end


def cell(e,a,b,z,zabs,bank,fft,gaussdata,corr,coeff_cache):
    x,w,intmat=gaussdata
    ne=4;n=355;h=ld(b-a)
    rows=np.zeros((7,ne,n),dtype=LD)
    true_variants=2 if corr else 1
    # 0 is the literal original P6 field; 1 adds the zero-end correction on the two root cells.
    qsum=np.zeros((true_variants,ne,n),dtype=LD)
    projection=np.zeros((true_variants,6,ne,n),dtype=LD)
    seq=[];d2=np.zeros((3,ne),dtype=LD);ez=np.zeros((true_variants,ne),dtype=LD)
    mag=np.zeros_like(d2);energy=np.zeros_like(d2);bankError=np.zeros_like(d2);state=np.zeros((4,ne),dtype=LD)
    boundV=np.maximum(abs(z[0]),abs(z[1]))+np.sum(abs(z[2:])*(
        2/np.arange(3,12,2,dtype=LD))[:,None,None],axis=0)
    boundP=(abs(z[1]-z[0])+2*np.sum(abs(z[2:]),axis=0))/h
    floor=vnorm(np.sum(zabs,axis=0))*LD('5e-16')
    v0,p0,a0=vnorm(boundV),vnorm(boundP),vnorm(MODE*boundV)
    common=np.array([v0+floor,p0+floor/h,a0+1062*floor])
    pair=np.zeros((3,ne,ne),dtype=LD);pairErr=np.zeros_like(pair)
    if corr:
        tv=np.einsum('k,kwj->wj',corr['trace'],corr['V'])
        ta=np.einsum('k,kwj->wj',abs(corr['trace']),abs(corr['V']))
        pair[2]=tv@corr['pressure'].T
        pairErr[2]=LD('2e-13')*(ta@abs(corr['pressure']).T)+SMALL
    regions=list(zip(corr['X'],corr['X'][1:])) if corr else [(a,b)]
    for L,R in regions:
        for j,l,r in bank_slice(bank,L,R):
            ph,dp,T,zv,zp,zc=dual_polynomials(a,b,l,r,x,z,corr)
            dx=ld(r-l)
            if coeff_cache['j']!=j:
                coeff_cache['grid'],coeff_cache['scale']=native_coeff(fft,bank,j)
                coeff_cache['j']=j
            c=coeff_cache['grid'];amp=coeff_cache['scale']
            bl,br=map(Q,bank.rows[j][0][:2])
            y=ld((2*l-bl-br)/(br-bl))+ld(2*(r-l)/(br-bl))*x
            powers=np.stack((np.ones_like(y),y,y*y,y*y*y),axis=1).astype(float)
            D,S,G,V=np.einsum('cpj,qp->cqj',c,powers,optimize=True)
            g,A,v=weak_densities(fft,tenor(fft,zv,zp),D,S,G,V)
            q=v-A*MODE
            wr=w*dx
            rows+=np.einsum('qi,q,qwj->iwj',dp,wr,g)+np.einsum('qi,q,qwj->iwj',ph,wr,q)
            prop=np.array([amp[0]*common[1]+amp[1]*common[2],
                           amp[1]*common[1]+amp[2]*common[2],amp[3]*common[0]])
            eps=LD('3e-12')*prop
            # The affine direction is assembled from two exact dyadic candidate fields.
            mix=np.array([amp[0]*floor/h+amp[1]*1062*floor,
                          amp[1]*floor/h+amp[2]*1062*floor,amp[3]*floor])
            err=(eps+mix)*UP+SMALL
            d2+=dx*err*err;mag+=dx*prop*prop
            # The exact squared scalar component energies have degree at most twelve.
            # Keep their actual values and the four given native operator allowances
            # separately, so later positive-wing comparisons need no cubic reevaluation.
            on=np.stack((vnorm(zv),vnorm(zp),vnorm(MODE*zv)))
            en=np.sqrt(np.einsum('q,kqw->kw',w,on*on))
            en+=LD('2e-13')*common+np.array([floor,floor/h,1062*floor])+SMALL
            energy+=dx*en*en
            dd,ds,dg,dv=np.maximum(0,np.array(bank.rows[j][0][2:6],dtype=LD))
            bb=np.array([dd*en[1]+ds*en[2],ds*en[1]+dg*en[2],dv*en[0]])
            bankError+=dx*bb*bb
            allg=[g];allq=[q];errs=[err];props=[prop]
            if zc is not None:
                vc,pc=zc
                gz,Az,vz=weak_densities(fft,tenor(fft,vc,pc),D,S,G,V)
                qz=vz-Az*MODE;allg.append(g+gz);allq.append(q+qz)
                ii=bisect.bisect_right(corr['X'],l)-1
                # Absolute coefficient majorants also cover the binary representation
                # of the exact locally projected Legendre primitives.
                ac=np.sum(abs(corr['H'][ii]),axis=1)@abs(corr['V']).reshape(len(corr['V']),-1)
                bc=np.sum(abs(corr['D'][ii]),axis=1)@abs(corr['V']).reshape(len(corr['V']),-1)
                ac=ac.reshape(ne,n);bc=bc.reshape(ne,n)
                cv,cp,ca=vnorm(ac),vnorm(bc),vnorm(ac*MODE)
                ec=np.array([amp[0]*cp+amp[1]*ca,amp[1]*cp+amp[2]*ca,amp[3]*cv])
                cn=np.array([cp,ca,cv])
                # Ordinary material coefficients are dual to g and q, including
                # their angular mass, so no second mass factor appears here.
                pair[0]+=np.einsum('q,qij,qkj->ik',wr,pc,g)+np.einsum('q,qij,qkj->ik',wr,vc,q)
                pair[1]+=np.einsum('q,qij,qkj->ik',wr,pc,gz)+np.einsum('q,qij,qkj->ik',wr,vc,qz)
                pairErr[0]+=dx*(cn.T@(err+LD('1e-11')*prop))+SMALL
                pairErr[1]+=dx*LD('2e-11')*(cn.T@ec)+SMALL
                errs.append(err+LD('6e-12')*ec+LD('1e-14')*prop+SMALL);props.append(prop+ec)
            pending=[]
            for k,(fk,qk,error,bm) in enumerate(zip(allg,allq,errs,props)):
                Vt=-fk+qsum[k][None]+dx*np.einsum('ql,lwj->qwj',intmat,qk)
                if corr and r<=corr['t']:Vt+=corr['pressure'][None]
                pending.append(Vt)
                projection[k]+=np.einsum('qk,q,qwj->kwj',T,wr/h,Vt)*(2*np.arange(6)+1)[:,None,None]
                qsum[k]+=np.einsum('q,qwj->wj',wr,qk)
                # The error of the primitive combines its accumulated full
                # subintervals and its current partial Gauss integral.
                ez[k]=np.maximum(ez[k],error[0]+4*h*(1062*error[1]+error[2])+
                         LD('1e-13')*(bm[0]+h*(1062*bm[1]+bm[2]))+SMALL)
            seq.append((T,wr,pending))
            state[0]=np.maximum(state[0],prop[0]);state[1]=np.maximum(state[1],prop[1])
            state[2]=np.maximum(state[2],prop[2]);state[3]+=1
    raw=np.zeros((true_variants,ne),dtype=LD)
    for T,wr,pending in seq:
        for k,Vt in enumerate(pending):
            vv=Vt-np.einsum('qk,kwj->qwj',T,projection[k])
            raw[k]+=np.einsum('q,qw->w',wr,momnorm(vv)**2)
    # The selected P5 coefficients are mere trial coefficients. Explicit
    # evaluation errors of that polynomial, rather than coefficient fitting
    # errors, are needed to price its actual unretained remainder.
    zcost=[]
    for k,c0 in enumerate(projection):
        pmax=np.sum(momnorm(c0),axis=0)
        atom=0 if not corr else momnorm(corr['pressure'])
        err=2*ez[k]+LD('5e-15')*(pmax+atom)+SMALL
        zcost.append((np.sqrt(raw[k])+np.sqrt(h)*err)**2*UP+SMALL)
    if len(zcost)==1:zcost.append(zcost[0].copy())
    # This is a separate allowance for material test shape/11- or 12-term
    # contractions and addition of all native angular moment vectors.
    dmax=np.array([1,1,2,2,2,2,2],dtype=LD)/h
    shape=(LD('4e-15')+LD('2e-18')*state[3])*(np.sqrt(h)*(
       dmax[:,None]*np.sqrt(mag[0])[None]+1062*np.sqrt(mag[1])[None]+np.sqrt(mag[2])[None]))+SMALL
    return rows,np.asarray(shape,dtype=float)*UP+SMALL,np.asarray(d2,dtype=float)*UP+SMALL,np.array(zcost,dtype=float)*UP+SMALL,np.array(energy,dtype=float)*UP+SMALL,np.array(bankError,dtype=float)*UP+SMALL,np.array(pair,dtype=float),np.array(pairErr+LD('1e-15')*abs(pair),dtype=float)*UP+SMALL


def packet(root,store,side,piece,count,library,out):
    if np.finfo(LD).nmant<63:raise ArithmeticError('80-bit accumulator required')
    info,rec=side_files(store,side)
    p=only(root,'installed-weights.npz',WEIGHTS)
    with np.load(p,allow_pickle=False) as f:nodes=f['nodes']
    first,end=info['first'],info['end']
    if not np.array_equal(nodes[first:end+1],rec['nodes.npy']):raise ValueError('different local grid')
    i0=first+(end-first)*piece//count;i1=first+(end-first)*(piece+1)//count
    h=rec['values.npy'];inside=rec['interiors.npy']
    body=np.load(only(root,'two-body.npy',SOURCES),mmap_mode='r',allow_pickle=False)
    if body.shape!=(4119,7,355,2):raise ValueError('different nominal pressure source')
    chosen={d['e']:d for d in (correction(root,nodes,'south'),correction(root,nodes,'north'))}
    bank=CollarBank(root/'bank',float(nodes[i0]),float(nodes[i1]))
    if len(bank.files)!=24 or set(bank.files.values())!=set(BANK_SHA):raise ValueError('changed original bank')
    fft=Synthesis(ctypes.CDLL(str(library.resolve())),2048);gw=gauss()
    cache={'j':-1}
    endpoints=np.zeros((i1-i0+1,4,355),dtype=LD)
    radEnd=np.zeros((i1-i0+1,4),dtype=LD)
    bubble=[];slot=[];zero=[];energy=[];bankAllowance=[];pairs=[]
    for i in range(i0,i1):
        k=i-first;a,b=map(Q,nodes[i:i+2])
        raw=np.concatenate((h[k:k+2,:,:4],inside[k,:,:,:4]),axis=0).astype(LD)
        z=fields(raw);za=np.zeros_like(z)
        for j,w in enumerate(RAYS):
            for s0 in (0,2):
                za[:,j+s0,:]=np.einsum('sjk,k->sj',abs(raw[:,:,s0:s0+2]),abs(w))
        rr,er,dd,zz,en,ba,pp,pe=cell(i,a,b,z,za,bank,fft,gw,chosen.get(i),cache)
        target=np.einsum('sjk,wk->swj',np.asarray(body[i],dtype=LD),RAYS)
        target=np.concatenate((target,target),axis=1)
        rr=target-rr
        # At a physical exterior use the reference natural cap multiplier. The
        # actual cap perturbation and the two physical parameter blocks are separate.
        if i in (0,4118):
            ee=(i==4118);port=LD(float((.225620999,.143429934)[ee]))
            cap=port*MODE*MASS*z[int(ee)]
            er[int(ee)]+=np.asarray(LD('2e-15')*(momnorm(cap)+momnorm(rr[int(ee)]))+SMALL,dtype=float)
            rr[int(ee)]-=cap
        # Store the difference as binary64 only after the signed field and
        # encoded source have been subtracted at extended precision.
        endpoints[i-i0:i-i0+2]+=rr[:2]
        radEnd[i-i0:i-i0+2]+=er[:2]+LD('4e-16')*(momnorm(rr[:2])+momnorm(target[:2]))+SMALL
        bs=momnorm(rr[2:])+er[2:]+LD('4e-16')*(momnorm(rr[2:])+momnorm(target[2:]))+SMALL
        bubble.append(bs);slot.append(dd);zero.append(zz);energy.append(en);bankAllowance.append(ba)
        if i in chosen:pairs.append(dict(element=i,center=pp.tolist(),radius=pe.tolist()))
    out.mkdir(exist_ok=True,parents=True)
    dest=out/f'reference-{i0}-{i1}.npz'
    np.savez_compressed(dest,first=i0,end=i1,endpoint=np.array(endpoints,dtype=float),
        endpointRadius=np.array(radEnd+LD('1e-15')*momnorm(endpoints)+SMALL,dtype=float)*UP+SMALL,
        bubble=np.array(bubble,dtype=float)*UP+SMALL,slot=np.array(slot),zero=np.array(zero),
        energy=np.array(energy),bankMultiplication=np.array(bankAllowance),singularPairing=json.dumps(pairs),
        inputChecks=[info['files'][k] for k in ('values.npy','interiors.npy','parameters.npy')])
    print('NATIVE_REFERENCE_ACTION',i0,i1,digest(dest),flush=True)

def retained(nodes,weights,ends,radius,bubble,slot,col):
    """Riesz price in the original Legendre basis, with shared nodes assembled once."""
    h=np.diff(nodes).astype(LD)
    wt,wa,wv=weights.T.astype(LD)
    local=h[:,None]/56*MASS[None,:]*(wv[:,None]+wa[:,None]*MODE[None,:]**2)
    md=np.zeros((4120,355),dtype=LD)
    md[:-1]+=local;md[1:]+=local
    if np.any(md<=0) or np.any(wt<=0):raise ValueError('nonpositive physical weight')
    shared=np.sqrt(np.sum(ends[:,col]**2/md,axis=1))+radius[:,col]/np.sqrt(md[:,0])
    ncost=np.sum(shared**2)
    # Each of the five shapes has slope 2 P_(k-1)/h in the exact material norm.
    bcost=np.sum(bubble[:,:,col]**2*h[:,None]*np.arange(3,12,2)[None,:]/(4*wt[:,None]))
    scost=np.sum(slot[:,:,col]/weights)
    total=((np.sqrt(ncost+bcost)+np.sqrt(scost))**2*UP+SMALL)/NORMS[col]
    return dict(nodeSquared=float(ncost*UP+SMALL),interiorSquared=float(bcost*UP+SMALL),
                arithmeticDensitySquared=float(scost*UP+SMALL),normalizedSquared=float(total*UP+SMALL))


def join(root,out):
    with np.load(only(root,'installed-weights.npz',WEIGHTS),allow_pickle=False) as f:
        nodes=f['nodes'];principal=f['principal']
    with np.load(only(root,'extra-physical-principal-weights.npz',EXTRA),allow_pickle=False) as f:
        if not np.array_equal(f['nodes'],nodes):raise ValueError('different principal and reserve meshes')
        keys=f['key'].tolist();extra=f['extra']
    paths=sorted((root/'pieces').rglob('reference-*.npz'),key=lambda p:int(p.stem.split('-')[1]))
    first=0;members={};pairs=[]
    ends=np.zeros((4120,4,355),dtype=LD);rad=np.zeros((4120,4),dtype=LD)
    bubble=np.zeros((4119,5,4),dtype=LD);slot=np.zeros((4119,3,4),dtype=LD)
    zero=np.zeros((4119,2,4),dtype=LD);energy=np.zeros_like(slot);bankAllowance=np.zeros_like(slot)
    for path in paths:
        with np.load(path,allow_pickle=False) as f:
            a=int(f['first']);b=int(f['end'])
            if a!=first or not a<b<=4119:raise ValueError('noncontiguous original mesh')
            q=f['endpoint'].astype(LD);ab=momnorm(q)+momnorm(ends[a:b+1])
            ends[a:b+1]+=q
            rad[a:b+1]+=f['endpointRadius']+LD('1e-16')*ab+SMALL
            bubble[a:b]=f['bubble'];slot[a:b]=f['slot'];zero[a:b]=f['zero']
            energy[a:b]=f['energy'];bankAllowance[a:b]=f['bankMultiplication']
            pairs.extend(json.loads(str(f['singularPairing'])))
            if np.any(bubble[a:b]<0) or np.any(slot[a:b]<0) or np.any(zero[a:b]<0):
                raise ValueError('negative square')
            members[path.name]=dict(sha256=digest(path),fieldInputs=f['inputChecks'].tolist());first=b
    if first!=4119 or not all(np.isfinite(v).all() for v in (ends,rad,bubble,slot,zero,energy,bankAllowance)):
        raise ValueError('incomplete original physical fields')
    if sorted(p['element'] for p in pairs)!=[1216,3159]:raise ValueError('missing a corrected turning element')
    result={}
    for rho in (4.79154174e-10,2.43e-10):
        info={}
        for col in range(4):
            ray=col%2
            wbase=(principal/34+rho)*(1.-2e-12)
            key='%g:%g:%d:%g:%g'%(rho,2.1e-6,(4,9)[ray],.90,.065)
            w=(principal/(2*(1+1/.90))+rho)*(1.-2e-12)
            w[:,:2]+=.25*extra[keys.index(key)]*.99999999
            info[str(col)]=dict(base=retained(nodes,wbase*(1-1e-10),ends,rad,bubble,slot,col),
                                principal=retained(nodes,w*(1-1e-10),ends,rad,bubble,slot,col))
        result[str(rho)]=info
    prices={}
    for label,slice_ in [('all',slice(None)),('southTurn',slice(1216,1217)),
                         ('northTurn',slice(3159,3160)),('southOutside',slice(0,1216)),
                         ('northOutside',slice(3160,None)),('strictInterior',slice(1217,3159))]:
        zz=np.sum(zero[slice_],axis=0)
        prices[label]=np.asarray((zz/NORMS[None,:])*UP+SMALL,dtype=float).tolist()
    rules=[]
    for path in sorted((root/'pieces').rglob('*.rules.jsonl'))+sorted((root/'rules').glob('*.jsonl')):
        rules.extend(json.loads(row) for row in path.read_text().splitlines() if row)
    if len(rules)<len(paths)+1:raise ValueError('incomplete actual pull table')
    out.mkdir(parents=True,exist_ok=True)
    aux=out/'native-reference-defect-squares.npz'
    np.savez_compressed(aux,nodes=nodes,normalizedRays=NORMS,zeroSquared=np.asarray(zero,dtype=float),
                        nativeOperatorAllowancesSquared=np.asarray(bankAllowance,dtype=float),
                        fieldComponentSquared=np.asarray(energy,dtype=float),
                        densitySquared=np.asarray(slot,dtype=float),bubbleDual=np.asarray(bubble,dtype=float))
    doc=dict(retainedReferenceScalar=result,zeroNormalizedDerivativeSquared=prices,
        singularTrialPairing=pairs,singularTrialRows=['B_ref(z_i,X_or_Y_j)','B_ref(z_i,z_j)','pressure_j(z_i_at_the_turn)'],
        columnOrder=['normal plus','normal minus','transpose plus','transpose minus'],
        zeroVariants=['original P6 field and the two entire pressure atoms',
                      'original P6 field plus the two stored projected zero-end corrections and the pressure atoms'],
        normalizedRays=np.asarray(NORMS,dtype=float).tolist(),memberSHA=digest(aux),pieces=members,
        rules=rules,inputs=dict(body=SOURCES,weights=WEIGHTS,extra=EXTRA,mesh=MESH,turnModels=TURN_SHA),
        scope='Literal cubic D,S,G,V scalar reference, both nominal natural caps, all 4119 original elements, and two full pressure atoms on the unretained radial tests. Parameter and gauge columns, smooth unretained forcing, physical geometry, true polar maps and control phase have independent prices.')
    dest=out/'native-reference-and-pressure-defects.json'
    dest.write_text(json.dumps(doc,sort_keys=True,allow_nan=False)+'\n')
    print('REFERENCE_AND_TURN_DEFECTS',digest(dest),json.dumps(result),json.dumps(prices),flush=True)
    print('ACTUAL_PULLS',json.dumps(rules,sort_keys=True),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest='op',required=True)
    s=sub.add_parser('piece')
    s.add_argument('root',type=Path);s.add_argument('store',type=Path);s.add_argument('side',choices=('south','north'))
    s.add_argument('piece',type=int);s.add_argument('count',type=int);s.add_argument('library',type=Path);s.add_argument('out',type=Path)
    s=sub.add_parser('join');s.add_argument('root',type=Path);s.add_argument('out',type=Path)
    args=vars(p.parse_args())
    (packet if args.pop('op')=='piece' else join)(**args)
