"""Original physical rows on the two C2 meridian directions defined in R602."""
import ctypes
import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np

from r508_material_scalar import Ball
from r602_c2_meridian_frames import center_jets, hermite_delta, derivative, power_legendre
from r623_material_probe_phase import cards
from r623_native_reference_material_defects import (
    BANK_SHA, CollarBank, Synthesis, bank_slice, dual_polynomials, gauss, ld, native_coeff, tenor)
from r628_complete_original_source_tests import NODE, RAW, arr, one, parts, modal_energy, digest
from r628_full_cauchy_response import load_input
from r633_meridional_harmonic_couplings import changes

LD=np.longdouble
UP=1.0000008
TINY=1e-140
N=3*np.arange(355)
MASS=np.where(N==0,1.,.5)
ORDER=(1,3)
QQ=np.array([[5.73401e-7,5.60167e-7],[5.60167e-7,5.47765e-7]])+np.array([[1.648946e-8,1.601156e-8],[1.601156e-8,1.557460e-8]])

def field_inputs(root,receipt):
    rv=json.loads(receipt.read_text())
    nodes=arr(one(root,'nodes.npy'),NODE)
    v=arr(one(root,'values.npy'),RAW)
    cols=parts((p for p in root.rglob('summary.json') if p.with_name('interiors.npy').exists()),'interiorSha256',8)
    if [(a,b,digest(Path(x.filename))) for a,b,x in cols]!=[(r['first'],r['end'],r['sha256']) for r in rv['inputs']['interiors']]:
        raise ValueError('original C2 trial digests')
    pt=np.zeros_like(v);at=np.zeros_like(v)
    for a,b,z in cols:
        for i in range(a,b):
            raw=np.concatenate((v[i:i+2],z[i-a]),axis=0)
            p,q,s,t=center_jets(raw,nodes[i+1]-nodes[i])
            if i:pt[i]=(pt[i]+p)*.5;at[i]=(at[i]+s)*.5
            pt[i+1]=q;at[i+1]=t
    pt[0]=pt[-1]=0;at[0]=at[-1]=0
    targets={k:hashlib.sha256(x.tobytes(order='C')).hexdigest() for k,x in [('p',pt),('a',at)]}
    if targets!=rv['targetCOrderByteSha256']:raise ValueError(('different closed-surface directions',targets))
    return nodes,v,cols,pt[:,:,ORDER],at[:,:,ORDER]

def delta_shapes(z,left,right,pt,at,first,last):
    # Endpoint changes and Legendre coefficients of the time derivative determine all seven shapes.
    h=Ball(float(right))-float(left)
    d=hermite_delta(Ball(z),h,pt,at,first,last)
    q=power_legendre(derivative(d))
    zz=Ball(np.zeros_like(z[0]))
    entries=[(-Ball(z[0]) if first else zz),(-Ball(z[1]) if last else zz)]+[f/2 for f in q[1:]]+[zz]
    c=Ball(np.stack([b.c for b in entries]),np.stack([np.broadcast_to(b.r,b.c.shape) for b in entries]))
    if c.c.shape!=z.shape:raise ValueError('incorrect P6 coordinates')
    return c.c,c.r

def height_slope_bounds(c,h):
    # Shape bound for every angular order throughout the radial element.
    v=np.maximum(abs(c[0]),abs(c[1]))+np.sum(2*abs(c[2:])/np.arange(3,12,2)[:,None,None],axis=0)
    p=(abs(c[1]-c[0])+2*np.sum(abs(c[2:]),axis=0))/h
    return np.sqrt(np.einsum('k,skj->sj',MASS,np.stack((p*p,(N[:,None]*v)**2,v*v))))*UP+TINY

def radius_bounds(c,h):
    cc=c.copy();cc[0]*=-1
    return height_slope_bounds(cc,h)

def en(c,h):
    p,v=modal_energy(c.astype(LD),LD(h))
    return UP*np.sqrt(np.stack([np.sum(p,axis=0),np.sum(N[:,None]**2*v,axis=0),np.sum(v,axis=0)]))+TINY

def energy_matrix(q,d,coeff):
    a,s,g,v=coeff
    return (a*np.outer(q[0],d[0])+s*(np.outer(q[1],d[0])+np.outer(q[0],d[1]))+
            g*np.outer(q[1],d[1])+v*np.outer(q[2],d[2]))*UP+TINY

def transformed_test(raw,smooth,radius,h,row):
    # The two R628 multipliers at fixed metric reduce to chi h_theta q_theta/(w^2 C).
    # A bounded H1 test with this compact support is accepted by the full unprojected raw row.
    G=row['G'];iw=G['iw']**2*UP;u=G['u'];ic=1/.242
    rt=(1.476/.005+u*(row['B']['X']+.010301+row['B']['C']+.00001001)+G['K']*1.54*G['w'])*ic**2*UP
    va=np.maximum(abs(smooth[0])+radius[0],abs(smooth[1])+radius[1])
    va+=np.sum(2*(abs(smooth[2:])+radius[2:])/np.arange(3,12,2)[:,None,None],axis=0)
    vp=(abs(smooth[1]-smooth[0])+radius[0]+radius[1]+2*np.sum(abs(smooth[2:])+radius[2:],axis=0))/h
    A=UP*iw*np.sum(N[:,None]*va,axis=0)
    At=UP*iw*(np.sum(N[:,None]*vp,axis=0)+2*u*np.sum(N[:,None]*va,axis=0))
    Aang=UP*iw*np.sum(N[:,None]**2*va,axis=0)
    der,val=modal_energy(raw.astype(LD),LD(h))
    pa=np.sqrt(np.sum(N[:,None]**2*val,axis=0))*UP
    ta=np.sqrt(np.sum(N[:,None]**2*der,axis=0))*UP
    aa=np.sqrt(np.sum(N[:,None]**4*val,axis=0))*UP
    z=ic*np.outer(pa,A)
    tz=np.outer(pa,(8*ic+rt)*A+ic*At)+ic*np.outer(ta,A)
    az=np.outer(pa,A/(.005*.242)+ic*Aang)+ic*np.outer(aa,A)
    return (z*z+tz*tz+az*az)*UP+TINY

def native(e,nodes,raw,delta,unc,bank,fft,gw,cache):
    left,right=map(Fraction,nodes[e:e+2]);h=ld(right-left)
    z=np.concatenate((raw,delta),axis=2).transpose(0,2,1).astype(LD)
    xx,ww,_=gw
    result=np.zeros((2,2,2),dtype=LD);cost=np.zeros_like(result);er=np.zeros((2,2))
    l0=height_slope_bounds(raw,h);l1=height_slope_bounds(delta,h);dr=radius_bounds(unc,h)
    for j,l,r in bank_slice(bank,left,right):
        if j!=cache['j']:
            cache['grid'],cache['mag']=native_coeff(fft,bank,j);cache['j']=j
        bl,br=map(Fraction,bank.rows[j][0][:2])
        y=ld((2*l-bl-br)/(br-bl))+ld(2*(r-l)/(br-bl))*xx
        pow4=np.stack((np.ones_like(y),y,y*y,y*y*y),axis=1).astype(float)
        field=np.einsum('cpn,qp->cqn',cache['grid'],pow4,optimize=True)
        _,_,_,v,p,_=dual_polynomials(left,right,l,r,xx,z,None)
        f=tenor(fft,v,p).transpose(1,0,2,3)
        fv,fp,fa=f
        rows=np.stack((-(field[0,:,None]*fp+field[1,:,None]*fa),
                        -(field[1,:,None]*fp+field[2,:,None]*fa),-field[3,:,None]*fv))
        dx=ld(r-l)
        for t in range(2):
            vj=slice(2*t,2*t+2)
            for n1,n2 in [(rows[0],fp),(rows[1],fa),(rows[2],fv)]:
                result[t]+=np.einsum('q,qin,qjn->ij',np.asarray(ww*dx/fft.n,float),n2[:,:2],n1[:,vj],optimize=True).astype(LD)
            # 3e-11 covers both fixed butterfly transforms, three products, grid sum,
            # twelve signed degree-exact Gauss summands and evaluation of the cubic.
            cost[t]+=dx*3e-11*energy_matrix(l0,l1 if t else l0,cache['mag'])
        er+=dx*energy_matrix(l0,dr,cache['mag'])*UP
        er+=dx*energy_matrix(l0,l1+dr,np.array(bank.rows[j][0][2:6],dtype=LD))*UP
    return result,cost,er

def phase_data(root,n):
    rows=[]
    prior=cards(root,'actual-field-phase.npz');fine=cards(root,'recentered-phase-squares.npz')
    for a,(b,old) in sorted(prior.items()):
        c,new=fine[a]
        if b!=c:raise ValueError('phase dissection')
        with np.load(old) as f,np.load(new) as s:
            for ar in (f,s):
                nodes=ar['nodes']
                if not (np.array_equal(n,nodes) or np.array_equal(n[a:b+1],nodes)):raise ValueError('phase times')
            rr,ee=f['body'],f['arithmetic'];m=np.minimum(f['coefficientL2Squared'],s['coefficientL2Squared'])
            if m.shape!=(b-a,3) or rr.shape!=ee.shape or rr.shape!=(b-a,7,355) or np.min(m)<0 or np.min(ee)<0:raise ValueError('phase rows')
            rows.append((a,b,rr,ee,m,digest(old),digest(new)))
    return rows

def run(root,library,out):
    if np.finfo(LD).nmant<63:raise ValueError('native extended arithmetic unavailable')
    note=Path(__file__).resolve().parents[1]/'2026-12-08-e68bc6c3-R602-c2-meridian-frames-receipt.json'
    n,v,cols,pt,at=field_inputs(root/'waves',note)
    ng,_,prices=load_input(one(root/'geo','all-material-real-jets.npz'),one(root/'geo','full-material-coefficient-budgets.json.gz'))
    if not np.array_equal(ng,n):raise ValueError('R607 support')
    arc=phase_data(root/'phase',n)
    bank=CollarBank(root/'bank',float(n[0]),float(n[-1]))
    if len(bank.files)!=24 or set(bank.files.values())!=set(BANK_SHA):raise ValueError('24 physical banks required')
    fft=Synthesis(ctypes.CDLL(str(library.resolve())),2048);gw=gauss();cache={'j':-1}
    kk=np.zeros((4119,2,2,2));rounds=np.zeros_like(kk)
    error=np.zeros((4119,3,2,2));ph=np.zeros((4119,5,2))
    sh=np.zeros((4119,3,2));absolute=np.zeros_like(sh);testSquares=np.zeros((4119,2,2))
    for a,b,x in cols:
        for i in range(a,b):
            r=np.concatenate((v[i:i+2],x[i-a]),axis=0)[:,:,ORDER]
            dc,rad=delta_shapes(r,n[i],n[i+1],pt[i:i+2],at[i:i+2],i==0,i==4118)
            h=n[i+1]-n[i]
            kk[i],rounds[i],error[i,0]=native(i,n,r,dc,rad,bank,fft,gw,cache)
            eq=en(r,h);ed=en(dc,h)+np.sqrt(h)*radius_bounds(rad,h)
            extra,_=changes(prices[i],n[i],n[i+1])
            error[i,1]=energy_matrix(eq,ed,extra)
            full=r+dc
            cr=(rad+4e-16*(abs(r)+abs(dc)))*UP+TINY
            sh[i]=en(full,h)+np.sqrt(h)*radius_bounds(cr,h)
            if n[i]<7.11 and n[i+1]>4.29:
                row=prices[i];gb=row['G'];B=row['B']
                # On the support of chi, -C_A>.242. Use full scalar raw/type difference.
                chiF=row['F'][1]*gb['J']/.242
                error[i,2]=chiF*np.outer(eq[1],sh[i,1])*UP
                testSquares[i]=transformed_test(r,full,cr,h,row)
            for l,t,pr,ee,md,_,_ in arc:
                if l<=i<t:
                    z=i-l
                    ph[i,0]=np.einsum('sk,skj->j',pr[z],full)
                    ph[i,1]=np.einsum('sk,skj->j',abs(pr[z]),cr+5.e-11*abs(full))+np.einsum('sk,skj->j',ee[z],abs(full)+cr)
                    ph[i,2:]=np.sqrt(md[z,:,None])*sh[i]*UP
            absolute[i]=en(r,h)
        print('C2_MERIDIAN_BLOCK',a,b,flush=True)
    core=kk.sum(axis=(0,1));rc=(rounds.sum(axis=(0,1))+abs(kk).sum(axis=(0,1))*3e-11)*UP
    # QQ is the complete old symmetric signed perturbation on the two raw waves.
    # The old diagonal polar model and physical polar discrepancy for q,q cancel when
    # q+delta has zero cut trace. Remove both with the directed full trace upper bounds.
    oldtrace=np.zeros((2,2))
    for m,charge in ((0,.226),(len(n)-1,.144)):
        endpoint=np.asarray(v[m])[:,ORDER];H=np.sqrt(np.einsum('k,kj->j',MASS*np.sqrt(1+N*N),endpoint**2))*UP+TINY
        oldtrace+=2*charge*np.outer(H,H)*UP
    fee=(QQ+oldtrace+error[:,:2].sum(axis=(0,1))+rc)*UP+TINY
    rawType=np.minimum(error[:,2].sum(axis=0),1.220e-15*np.sqrt(testSquares.sum(axis=0)))*UP+TINY
    rawfee=fee+rawType*UP+TINY
    ps=ph.sum(axis=0);pfee=(ps[1:].sum(axis=0)+np.abs(ph[:,0]).sum(axis=0)*4e-11)*UP+TINY
    anchor=(n==5.244888502563817).nonzero()[0]
    if anchor.tolist()!=[2032]:raise ValueError('original amplitude mark')
    from fractions import Fraction as Q
    q=Q('.43');gauge=[sum((1-q*q)*j*q**(j-1)*Q(float(v[2032,j,k])) for j in range(1,355)) for k in ORDER]
    q0=Q(float(.43));g0=[sum((1-q0*q0)*j*q0**(j-1)*Q(float(v[2032,j,k])) for j in range(1,355)) for k in ORDER]
    info=dict(test='two unnormalized original P6 rows; columns are the original R602 exact C2 Hermite directions',
        signedK=core.tolist(),trueRadius=fee.tolist(),rawRadius=rawfee.tolist(),KQQnominal=kk[:,0].sum(axis=0).tolist(),
        KdeltaNominal=kk[:,1].sum(axis=0).tolist(),oldSignedPhysical=QQ.tolist(),nativeArithmetic=rc.tolist(),
        hermiteAndBank=error[:,0].sum(axis=0).tolist(),physicalHermite=error[:,1].sum(axis=0).tolist(),
        rawTypePrincipal=rawType.tolist(),angularDensityPrice=error[:,2].sum(axis=0).tolist(),caps=oldtrace.tolist(),physicalPhase=ps[0].tolist(),
        phaseRadii=pfee.tolist(),amplitudeGauge=[float(c) for c in gauge],amplitudeGaugeRadius=[
        float((abs(c-d)+abs(c-Q(float(c)))+Q(1,10**110))*Q(1000000001,1000000000)) for c,d in zip(gauge,g0)],
        centeringGauge=[0,0],fieldParameterInput=[0,0,0],phaseArcs=[[s[0],s[1],s[-2],s[-1]] for s in arc])
    out.mkdir(parents=True,exist_ok=True);p=out/'c2-meridian-signed-linear-data.npz'
    np.savez_compressed(p,nodes=n,cubicCenter=kk,cubicArithmetic=rounds,changes=error,rawTestSquares=testSquares,phase=ph,
                        originalComponentNorm=absolute,smoothComponentNorm=sh)
    info['dataSHA']=digest(p);j=out/'c2-meridian-signed-linear.json'
    j.write_text(json.dumps(info,allow_nan=False,indent=2)+'\n')
    print('ACTUAL_C2_MERIDIAN_ROWS',json.dumps(info,allow_nan=False,sort_keys=True),flush=True)

if __name__=='__main__':run(*(Path(k) for k in sys.argv[1:]))
