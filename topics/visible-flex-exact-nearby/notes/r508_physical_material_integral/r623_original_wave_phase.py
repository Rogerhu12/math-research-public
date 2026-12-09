"""Pair each complete P7 height with the true scalar phase row at the R607 lock."""
import argparse
import bisect
import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path

import numpy as np
from material_terminal_real_label_density import (
    ARAD, I, N, RI, digest, inverse_grid, mesh, only, radial_file, spatial_coefficients)
from material_terminal_actual_field_phase import REV, RT, projected
from r607_negative_wave_reference_residual import bernstein, gauss
from r607_negative_wave_trials import NORTH, SOUTH
from r623_adaptive_reference_residual import ENDPOINT, signature
from r623_adaptive_cap_wave import BANK_SHA
from r623_negative_material_loads import cuts, mesh_from

UP=1.00000001
ZERO=1e-100
PINS=['436076e486dfcfb9dac36d5bbfbecaf46f0cebdae8ccf8cde2eb9c0f809f5eba',
      '3b3102b086271179e7ef9b145fdc6652d928f2b80a3b3abc9396a900a2a3452f',
      '190b7d0cfc024362df284ec480879af75bc80d0c120d17fb5c4d21a94f9b7566',
      '24b158aa7dac77feae8f62e493099037af60ada7767d394339ba9c4817dd9f74']
BANDS=np.array([0,8,47,97,256,355,709,1025,2049,3073,4097])

def sinc(n):
    q=np.arange(n)*3.141592653589793/N
    a=np.ones(n);v=a.copy()
    for k in range(1,22):
        v*=-q*q/((2*k)*(2*k+1));a+=v
    a[np.arange(n)%N==0]=0.;a[0]=1.
    return a

def spectrum(mid):
    # Exactly the R618 forward convention, now retaining the full discrete period.
    z=np.array(mid[:,REV],dtype=np.complex128,order='C')
    for lev in range(1,13):
        m=1<<lev;y=z.reshape((len(z),-1,m))
        left=y[:,:,:m//2].copy();right=y[:,:,m//2:]*RT[::N//m][:m//2].conj()
        y[:,:,:m//2]=left+right;y[:,:,m//2:]=left-right
    a=np.stack((z[0,:N//2+1].real,z[1,:N//2+1].imag,z[2,:N//2+1].real))/N
    a[1,[0,-1]]=0.
    # One common physical angular L2 fee for compression and all FFT operations.
    omit=abs(a)<3e-13
    lost=np.sqrt(2*np.sum((a*omit)**2,axis=1))
    err=UP*(lost+7e-10*np.max(abs(mid),axis=1))+ZERO
    a[omit]=0.
    return a,err

def centers(inputs,weights,label,ledger,part,out):
    f,ts,bank,bc,cg,mt,cm,grid=mesh(inputs)
    nodes,_=mesh_from(weights)
    originals=list((inputs/'banks').rglob('rows.bin'))
    if len(originals)!=24 or {digest(p) for p in originals}!=set(BANK_SHA):raise ValueError('changed signed coefficient bank')
    rd=radial_file(only(inputs,'penalties.bin'))
    if not np.array_equal(np.r_[rd[:,0],rd[-1,1]],nodes):raise ValueError('wrong meridian')
    lb=label.read_bytes()
    if hashlib.sha1(b'blob '+str(len(lb)).encode()+b'\0'+lb).hexdigest()!='d0db2a1c37be000451ba94a42602060570dc381b':raise ValueError('different label')
    lcoef=np.asarray(json.loads(lb)['phase']['physicalOutputLabel'])
    cal=1+inverse_grid(np.r_[0.,1.5*np.arange(1,77)*lcoef])
    state=({k:f[k] for k in ('p','l','r')},ts,bank,bc,cg,mt,cm,grid)
    if digest(ledger)!=PINS[part]:raise ValueError('different true two-foot error ledger')
    with np.load(ledger,allow_pickle=False) as z:
        first,end=map(int,(z['first'],z['end']));E=z['coefficientL2Squared']
        if not np.array_equal(z['nodes'],nodes[first:end+1]):raise ValueError('different rectangle boundaries')
    bounds=[];coefs=[];errs=[];cells=[];s=sinc(355)
    for e in range(first,end):
        l,r=nodes[e:e+2];br=np.r_[l,grid[(grid>l)&(grid<r)],r]
        for a,b in zip(br[:-1],br[1:]):
            if not grid[0]<=a<b<=grid[-1]:continue
            physical=spatial_coefficients(a,b,state,cal,RI,ARAD,I(.966,1.034))
            mid=np.stack([v.c for v in physical])
            spec,err=spectrum(mid)
            if len(bounds)%101==0:
                P,V,_=projected(*physical)
                if max(abs(s*spec[0,:355]-P.c))>=3e-10*(1+max(abs(P.c))):raise ValueError('cosine projection')
                old=s*(spec[2,:355]+3*np.arange(355)*spec[1,:355])
                if max(abs(old-V.c))>=3e-9*(1+max(abs(V.c))):raise ValueError('sine orientation')
            bounds.append((a,b));cells.append(e);coefs.append(spec);errs.append(err)
    out.mkdir(parents=True,exist_ok=True)
    file=out/('phase-piece-%d.npz'%part)
    np.savez_compressed(file,interval=np.asarray(bounds),physicalCell=cells,spectrum=coefs,
                         compression=errs,densitySquare=E,first=first,end=end,nodes=nodes)
    print('WHOLE_PHASE_CENTERS',part,digest(file),len(bounds),flush=True)

def extended(a,k):
    j=np.arange(k);fold=j%N;ij=np.where(fold<=N//2,fold,N-fold)
    sf=sinc(k);sf[1:]*=math.sqrt(2.)
    angular=np.where(fold>N//2,-1.,1.)
    return sf*a[0,ij],sf*angular*a[1,ij],sf*a[2,ij]

def wave_fields(B,frac0,frac1,step,x):
    co=B[:,:,0,0]
    tau=float(frac0)+float(frac1-frac0)*x
    v=bernstein(7,tau)@co;dt=bernstein(6,tau)@(7*np.diff(co,axis=0)/float(step))
    return dt,v

def packet(keys,tape,ckdir,weights,out):
    nt,nodes=mesh_from(only(weights.parent,'installed-weights.npz'))
    ck=json.loads((ckdir/'checkpoint.json').read_text());ep=ckdir/'endpoints.npz'
    direct=ck['identity']['direction'];sn=direct=='south-to-north'
    if ck['end']!=3930 or digest(ep)!=ENDPOINT[direct] or ck['endpointSHA256']!=ENDPOINT[direct]:raise ValueError('wrong wave')
    manifest=tape/'blocks.json';me=json.loads(manifest.read_text())
    pin=[v for v in ck['ledger'] if (v['first'],v['end'])==(me['first'],me['end'])]
    if (len(pin)!=1 or pin[0]['manifestSHA256']!=digest(manifest) or me['identity']!=ck['identity']
           or len(ck['identity']['bank'])!=24 or set(ck['identity']['bank'].values())!=set(BANK_SHA)):raise ValueError('packet identity')
    phase=[]
    for part in range(4):
        p=only(keys,'phase-piece-%d.npz'%part)
        with np.load(p,allow_pickle=False) as z:
            if not np.array_equal(z['nodes'],nt):raise ValueError('different material mesh')
            phase.append((z['interval'],z['spectrum'],z['compression'],z['physicalCell']))
    ts,spec,fees,ids=(np.concatenate([p[k] for p in phase]) for k in range(4))
    if np.any(ts[1:,0]!=ts[:-1,1]):raise ValueError('incomplete phase centers')
    kr=[Fraction(v) for v in np.r_[ts[:,0],ts[-1,1]]]
    x,w=gauss(8);X=np.zeros((4119,3));charge=np.zeros(3);partial=np.zeros(len(BANDS)-1)
    accepted=0;abs_terms=0.;prev=None;first_sig=None
    for item in me['blocks']:
        blob=tape/item['name']
        if digest(blob)!=item['sha256']:raise ValueError('invalid P7 polynomial')
        with np.load(blob,allow_pickle=False) as z:
            for ir,tt,loc,B in zip(z['native'],z['interval'],z['local'],z['bernstein']):
                if B.shape!=(8,item['K']+1,1,2) or not 1<B.shape[1]<=4097:raise ValueError('wave size')
                a,b=map(Fraction,tt);lo,hi=(a+(b-a)*Fraction(t) for t in loc)
                l,r,t0,t1=(lo,hi,B[0],B[-1]) if sn else (hi,lo,B[-1],B[0])
                head=signature(l,t0)
                if prev is not None and prev!=head:raise ValueError('wave jump')
                if first_sig is None:first_sig=head
                prev=signature(r,t1)
                k=B.shape[1];j=3*np.arange(k)
                # H^1 component squares and roundoff enclosures on the entire native step.
                vmax=np.max(abs(B[:,:,0,0]),axis=0)*UP+ZERO
                pmax=np.max(abs(np.diff(B[:,:,0,0],axis=0)),axis=0)*(7/float(hi-lo))*UP+ZERO
                amp=np.array([np.linalg.norm(pmax),np.linalg.norm(j*vmax),np.linalg.norm(vmax)])*UP+ZERO
                for e,L,R in cuts(nodes,lo,hi):
                    ix=bisect.bisect_right(kr,L)-1
                    while L<R:
                        end=min(R,kr[ix+1]) if ix<len(kr)-1 else R
                        if not L<end:raise ValueError('empty phase interval')
                        u,v=wave_fields(B,(L-lo)/(hi-lo),(end-lo)/(hi-lo),hi-lo,x)
                        dt=float(end-L);vs=np.stack([u,v*j,v])
                        sq=(vs*vs).sum(axis=2)@w
                        err=2e-10*amp
                        X[e]+=dt*(np.sqrt(sq)*UP+err)**2+ZERO
                        if 0<=ix<len(spec):
                            if ids[ix]!=e:raise ValueError('phase-atom assigned to different material element')
                            P,A,V=extended(spec[ix],k)
                            U=w@u;H=w@v
                            prod=P*U+(A*j+V)*H
                            for band,(i0,i1) in enumerate(zip(BANDS[:-1],BANDS[1:])):
                                partial[band]+=dt*np.sum(prod[i0:i1])
                            # Fourier-bin spectrum is compressed in discrete L2.
                            charge+=dt*fees[ix]*(np.sqrt(sq)*UP+err)
                            abs_terms+=dt*(np.dot(abs(P),abs(U))+np.dot(abs(A*j)+abs(V),abs(H)))
                            charge+=dt*err*(np.linalg.norm(P),np.linalg.norm(A),np.linalg.norm(V))
                        L=end;ix+=1
                accepted+=1
    with np.load(ep,allow_pickle=False) as wv:
        a,b=map(Fraction,(SOUTH[1],NORTH[0]))
        if not sn:a,b=b,a
        for isfirst,t,jj,isbound,tag in [(True,a,'initial',me['first']==0,first_sig),
                                        (False,b,'terminal',me['end']==3930,prev)]:
            if not isbound:continue
            if signature(t,wv[jj])!=tag:raise ValueError('terminal hash')
            h=wv[jj][:,0,0];n=3*np.arange(len(h))
            e=bisect.bisect_right(nodes,t)-1
            delta=1.31e-11
            X[e]+=delta*np.array([0.,np.dot(n*h,n*h),np.dot(h,h)])*UP+ZERO
    out.mkdir(parents=True,exist_ok=True);target=out/('phase-%04d.npz'%me['first'])
    np.savez_compressed(target,cellNormSquared=X*UP+ZERO,signedByBand=partial,
                        arithmetic=UP*(sum(charge)+2e-10*abs_terms)+ZERO)
    rec=dict(first=me['first'],end=me['end'],direction=direct,firstTrace=first_sig,lastTrace=prev,
             steps=accepted,output=digest(target),pin=pin[0])
    target.with_suffix('.json').write_text(json.dumps(rec,sort_keys=True)+'\n')
    print('WHOLE_PHASE_PACKET',json.dumps(rec),flush=True)

def join(keys,observed,out):
    E=np.zeros((4119,3));pos=1216
    for part in range(4):
        with np.load(only(keys,'phase-piece-%d.npz'%part),allow_pickle=False) as z:
            a,b=int(z['first']),int(z['end'])
            if a!=pos:raise ValueError('missing true error ledger')
            E[a:b]=z['densitySquare'];pos=b
    if pos!=3160:raise ValueError('missing northern true phase pieces')
    reports={}
    for direction in ('south-to-north','north-to-south'):
        items=[]
        for j in observed.rglob('phase-*.json'):
            d=json.loads(j.read_text())
            if d['direction']==direction:items.append((d,j.with_suffix('.npz')))
        items.sort(key=lambda z:z[0]['first'])
        X=np.zeros_like(E);Y=np.zeros(len(BANDS)-1);err=0.;n=0;last=None
        for d,p in items:
            if digest(p)!=d['output'] or n!=d['first'] or (last is not None and last!=d['firstTrace']):
                raise ValueError('disconnected recorded P7 path')
            with np.load(p,allow_pickle=False) as z:
                X+=z['cellNormSquared'];Y+=z['signedByBand'];err+=z['arithmetic']
            last=d['lastTrace'];n=d['end']
        if n!=3930:raise ValueError('incomplete entire negative path')
        local=np.sqrt(X*E)*UP+ZERO
        charge=UP*local.sum(axis=0)+ZERO
        center=float(Y.sum());radius=UP*(err+sum(charge)+1e-11*sum(abs(Y)))+ZERO
        target=out/(direction+'-full-scalar-phase.npz')
        np.savez_compressed(target,fieldComponentSquares=X,phaseDifferenceSquares=E,
                            localError=local,signedByBand=Y,bands=BANDS,arithmetic=err)
        reports[direction]=dict(center=center,error=radius,lower=math.nextafter(center-radius,-math.inf),
            upper=math.nextafter(center+radius,math.inf),componentError=charge.tolist(),arithmetic=err,
            signedByBand=Y.tolist(),fieldNorm=np.sqrt(X.sum(axis=0)).tolist(),output=digest(target))
    (out/'both-pure-scalar-phase-rows.json').write_text(json.dumps(reports,sort_keys=True)+'\n')
    print('BOTH_COMPLETE_SCALAR_PHASE_ROWS',json.dumps(reports,sort_keys=True),flush=True)

if __name__=='__main__':
    ap=argparse.ArgumentParser();s=ap.add_subparsers(dest='action',required=True)
    kw={'centers':('inputs','weights','label','ledger','out'),
        'packet':('keys','tape','ckdir','weights','out'),
        'join':('keys','observed','out')}
    for action,ls in kw.items():
        q=s.add_parser(action)
        if action=='centers':q.add_argument('part',type=int,choices=range(4))
        for name in ls:q.add_argument(name,type=Path)
    o=vars(ap.parse_args());action=o.pop('action');o['out'].mkdir(parents=True,exist_ok=True)
    {'centers':centers,'packet':packet,'join':join}[action](**o)
