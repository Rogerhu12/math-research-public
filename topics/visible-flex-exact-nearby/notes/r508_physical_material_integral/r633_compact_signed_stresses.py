"""Price both signed compact metric multipliers on four original field responses."""
import argparse
import hashlib
import json
import gzip
from pathlib import Path
from decimal import Decimal

import numpy as np

from r596_refined_compact_control import DensityMoments,density
from r623_native_reference_material_defects import MASS,WEIGHTS,gauss,only
from r633_closed_scalar_response_posterior import loc,weights
from r633_full_closed_field_projections import HEAD
from r633_closed_principal_operator_prices import held_jets
from r633_weak_gauss_on_closed_responses import GEOMETRY
from r633_new_meridian_native_actions import inputs
from r633_signed_closed_combinations import low_polynomial
from r633_weighted_material_riesz_residual import exact_riesz,shape_matrices

D=np.longdouble
UP=D("1.000008")
TINY=D("1e-70")
XI=D("1.699864e-7")
NORTH=D(6.230920331077978)
BASE=3141
END=3161
N=END-BASE
MODE=3*np.arange(HEAD)
HINGES=((2,1),(9,-2),(23,2),(30,-1))
RAYS=np.array([[33/64,1],[1,-5/8]],dtype=D)
PROFILE_RADIUS=D('2e-6')


class Pulse:
    """The R596 normalized compact pulse sampled on the original meridian."""
    def __init__(self):
        self.K=DensityMoments()
        x,w,_=gauss()
        self.x=x;self.w=w
        p=np.polynomial.legendre.legvander(2*x-1,12)
        a=np.zeros_like(p[:,:12]);a[:,0]=x
        for k in range(1,12):
            a[:,k]=(p[:,k+1]-p[:,k-1])/(2*(2*k+1))
        self.integral=(a*(2*np.arange(12)+1))@(p[:,:12].T*w)

    def sample(self,t):
        y=np.zeros_like(t);dy=np.zeros_like(t)
        for corner,jump in HINGES:
            q=np.clip((NORTH-t)*2048-corner,0,1)
            m=self.K.evaluate(q)
            y+=jump*m[:,0]
            ix=np.flatnonzero((q>0)&(q<1))
            if len(ix):
                fv=np.asarray([density(Decimal(str(float(r))))[0] for r in q[ix]],dtype=D)
                dy[ix]-=jump*2048*fv/self.K.mass
        return y,dy

    def moments(self,a,b,L,R):
        # The R596 CDF error for d1'' is <6e-10. Its differentiated
        # cubic at a density knot has the same mass and the already
        # certified envelope for d1''' is 8e-5. Uniformly on each
        # subinterval cubic Hermite interpolation has additional error
        # <=3e18*(length)^4/384 for d1'' (R596 bounds |d1^(6)|).
        # Use the larger 2e-6 total for all operations on the pulse.
        count=max(1,int(np.ceil((b-a)*2**19)))
        e=a+(b-a)*np.arange(count+1,dtype=D)/count;e[0]=a;e[-1]=b
        h=np.diff(e);y,p=self.sample(e);v=y[1:]-y[:-1]
        p0=h*p[:-1];p1=h*p[1:]
        x=self.x[None,:]
        d=y[:-1,None]+x*(p0[:,None]+x*((3*v-2*p0-p1)[:,None]+x*(-2*v+p0+p1)[:,None]))
        t=e[:-1,None]+h[:,None]*x
        poly=np.polynomial.legendre.legvander((2*t-L-R)/(R-L),6)
        wp=h[:,None]*self.w[None,:]
        dp=d[:,:,None]*poly
        m=np.einsum('tq,tqi,tqj->ij',wp,dp,poly)
        end=np.einsum('q,tqi,t->ti',self.w,dp,h)
        pr=np.einsum('ab,tbi,t->tai',self.integral,dp,h)
        pr+=np.vstack((np.zeros((1,7),dtype=D),np.cumsum(end[:-1],axis=0)))[:,None,:]
        js=np.einsum('tq,tqi->i',wp,pr)
        j2=np.einsum('tq,tqi,tqj->ij',wp,pr,pr)
        pj=np.einsum('tq,tqk,tqi->ki',wp,poly[:,:,:6],pr)
        pm=np.einsum('tq,tqk->k',wp,poly[:,:,:6])
        return m,end.sum(axis=0),js,j2,pj,pm


def matrix(coef):
    # Positive-mode multiplier takes a0+2 sum a_m cos(m x);
    # row/column zero in the normalized cosine basis has the sqrt(2) factor.
    j=np.arange(355)[:,None];k=np.arange(HEAD)[None,:]
    a,v=np.pad(coef,((0,0),(0,355+HEAD-coef.shape[1])))
    P=v[abs(j-k)]+v[j+k]
    P[0,:]/=np.sqrt(2.);P[:,0]/=np.sqrt(2.)
    return P+(3*j)*(3*k)*(a[abs(j-k)]-a[j+k])


def fields(root,nodes):
    out=np.zeros((N,7,HEAD,6));rec=[];error=[];full=[]
    for i,name in enumerate(('sn','ns')):
        m=json.loads(only(root/'proj',name+'-full-signed-projections.json').read_text())
        with loc(root/'proj',name+'-full-signed-projections.npz',m['sha']) as f:
            if not np.array_equal(f['nodes'],nodes):raise ValueError('different projection mesh')
            out[:,:,:,i]=f['projection'][BASE:END,1]
            error.append(f['headTimeComplement'][BASE:END]+f['projectionRadius'][BASE:END])
            full.append(f['fullNorm'][BASE:END])
        rec.append(m['sha'])
    md,raw=inputs(root/'north','north')
    if md['first']!=2032 or not np.array_equal(raw['nodes.npy'],nodes[2032:]):
        raise ValueError('different four-field mesh')
    trial=[]
    for i,e in enumerate(range(BASE,END)):
        k=e-2032;h=D(nodes[e+1])-D(nodes[e])
        z=np.concatenate((raw['values.npy'][k:k+2],raw['interiors.npy'][k])).astype(D)
        trial.append(z)
        for k in range(4):out[i,:,:,k+2]=low_polynomial(z[:,:,k],h)[1]
    return out,np.stack(trial),np.stack(error,axis=-1),np.stack(full,axis=-1),rec


def scalar_rows(profile,nodes,heads):
    transform=np.zeros((6,6))
    for j,v in enumerate(RAYS):
        for k in range(3):transform[:2,3*j+k]=v
        transform[2:4,3*j]=-v;transform[4:6,3*j+1]=-v
    combined=heads@transform
    C=shape_matrices()[0]
    rows=np.zeros((N,7,355,6),dtype=D)
    square=np.zeros((N,355,6),dtype=D)
    moment=np.zeros((N,6,355,6),dtype=D)
    total=np.zeros((N,355,6),dtype=D)
    rad=np.zeros((N,2));mag=np.zeros_like(rad)
    pulse=Pulse()
    for i,(a,b) in enumerate(zip(profile['edges'][:-1],profile['edges'][1:])):
        e=np.searchsorted(nodes,a,'right')-1;k=e-BASE
        if not 0<=k<N or b>nodes[e+1]:raise ValueError('profile crosses a material node')
        L,R=map(D,nodes[e:e+2]);a,b=D(a),D(b)
        q=(matrix(profile['coefficient'][i])@combined[k].transpose(1,0,2).reshape(HEAD,-1))
        q=q.reshape(355,7,6).transpose(1,0,2).astype(D)
        m,end,j1,j2,pj,pm=pulse.moments(a,b,L,R)
        u=total[k].copy()
        rows[k]+=np.einsum('pi,ij,jmc->pmc',C.T,m,q)
        square[k]+=(b-a)*u*u+2*u*np.einsum('i,imc->mc',j1,q)+np.einsum('ij,imc,jmc->mc',j2,q,q)
        moment[k]+=pm[:,None,None]*u+np.einsum('ki,imc->kmc',pj,q)
        total[k]+=np.einsum('i,imc->mc',end,q)
        rad[k]=np.maximum(rad[k],profile['radius'][i])
        mag[k]=np.maximum(mag[k],profile['l1'][i])
    b=D(profile['edges'][-1]);e=np.searchsorted(nodes,float(b),'right')-1;k=e-BASE
    L,R=map(D,nodes[e:e+2])
    if b<R:
        square[k]+=(R-b)*total[k]**2
        z=(2*((b-L)+(R-b)*pulse.x)/(R-L))-1
        p=np.polynomial.legendre.legvander(z,5)
        moment[k]+=(R-b)*(pulse.w@p)[:,None,None]*total[k]
    h=np.diff(nodes[BASE:END+1].astype(D))
    sub=np.einsum('ekmc,k,ekmc->emc',moment,np.arange(6)*2+1,moment)/h[:,None,None]
    value=np.sum(np.maximum(0,square-sub)+D('1e-10')*(abs(square)+sub),axis=1)
    return rows*np.sqrt(MASS)[None,None,:,None],np.sqrt(value)*UP+TINY,rad,mag


def reduced_coefficients(root,nodes,h,reg,wm,W,c,gp,sh,pulse_edges,bare_force=None):
    # Keep the original weak selector. On the actual compact support the
    # measure of the reduced determinant is entirely in the strong branch.
    with gzip.open(only(root/'geo','full-material-coefficient-budgets.json.gz',GEOMETRY),'rt') as f:
        data=json.load(f)
    p=only(root/'clock','clock.json','9853c13e4af2018597cddcc8c2f3003112e8ac9ac4ff19b9be42dcd249002f3e')
    clock=sorted(json.loads(p.read_text()),key=lambda x:x['l'])
    l=np.array([x['l'] for x in clock]);r=np.array([x['r'] for x in clock])
    g2=np.array([max(map(abs,x['eta'][1])) for x in clock],dtype=D)
    if len(clock)!=20726 or not np.array_equal(l[1:],r[:-1]):raise ValueError('different analytic metric chart')
    # The parameter basis g'' is eta[1] in the R549 actual amplitude chart.
    # Where that chart ends, retain the previously certified entire bound.
    if np.any((sh!=0)&(sh!=1)):
        raise ValueError('selector is not binary')
    out=gp.copy()
    val=np.sum(reg,axis=1)
    for e,row in enumerate(data['rows']):
        L,R=nodes[e:e+2];B,G=row['B'],row['G']
        on=L>=4.54 and R<=6.86
        pulse=(L<pulse_edges[-1] and R>pulse_edges[0])
        if not on or sh[e]!=0:
            if pulse:raise ValueError('compact principal must use the determinant on its whole support')
            continue
        if not(l[0]<=L and R<=r[-1]):
            if not pulse:continue
            direct=2502*max(D(G['w']),D(B['w']))**2
        else:
            i=np.searchsorted(r,L,'right');j=np.searchsorted(l,R)
            direct=max(g2[i:j])*UP+TINY
        iw=D(max(B['iw'],G['iw']));ds=D(G['ds']);du=D(G['du'])
        gd=dict(G,iw=float(iw),u=max(G['u'],B['u']))
        vals=(np.asarray(row['jets'],dtype=D)+held_jets(0.,gd,1.715475e-7)[:6])*UP+TINY
        vv,p,x,ss,st,aa=vals
        dw=min(D('2.001e-6'),(2*vv+ds*(D('1.54')**2+D('.72')**2)+(1+ds)*((D('3.08')+p)*p+(D('1.44')+x)*x))*UP+TINY)
        dc=min(D('1.001e-5'),(ds*(D(B['C'])+1)+(1+ds)*(aa+du*iw*(D('1.54')+p)))*UP+TINY)
        dm=min(D('1.801e-5'),(ds*D(B['M'])+(1+ds)*(st+du*iw*(D('.72')+x)))*UP+TINY)
        J=min(D('2.090'),D(G['J'])*UP);Jb=D(B['J'])*UP
        dj=D('1.501')*dw/min(W[e],max(D('.612'),D(B['Wmin'])/UP))**D('2.5')
        inv=min(1/D('.242'),D(G['J'])/D(G['amin'])*UP)
        invb=min(1/D('.242'),D(B['J'])/D(B['Amin'])*UP)
        wb=D(B['w'])*UP;kb=D(B['K']);eta=D('8.450e-13')*int(G['active'])
        # K_A=e^{-2gamma} K_b-(eta g''+xi d1'')/w_A^2.
        dk=ds*kb+(1+ds)*min(D(2502),direct*iw*iw*UP)*eta
        dkfull=dk+(1+ds)*iw*iw*XI*int(G['shell'])
        M=D(B['M']);X=D(B['X'])
        fb=D('1.886e-9') if bare_force is None else min(D('1.886e-9'),bare_force[e])
        a0=X*dj+J*inv*((2*M+dm)*dm+(kb+dkfull)*dw+dk*D('7.278')+X*dc+fb)
        v0=2*J*min(D(2502)*max(wb,wm[e])**2,direct)*eta+reg[e,1]+reg[e,2]
        if pulse:
            # The model kernels are J_b W_b/(w_b^2 C_b), 2J_b. Their
            # recorded sup radii belong only to the separately measured load.
            # Pay migration of both rational kernels across the complete
            # true coefficient tube. The xi d1'' * deltaW term is in dkfull.
            drift=D('7.278')*iw**2*((1+ds)*inv*dj+(1+ds)*Jb*inv*invb*dc+ds*Jb*invb)
            out[e]=(a0+XI*drift)*UP+TINY
            val[e]=(v0+2*XI*dj)*UP+TINY
        else:
            # The true d1'' has compact support, including the shell cells
            # that meet it. On every disjoint physical element its value is 0.
            out[e]=min(out[e],a0*UP+TINY)
            val[e]=min(val[e],v0*UP+TINY)
    return out,val


def run(root,profilep,out):
    with loc(root/'weights','installed-weights.npz',WEIGHTS) as f:nodes=f['nodes']
    h=np.diff(nodes[BASE:END+1].astype(D))
    heads,fields4,loss,full,hashes=fields(root,nodes)
    with np.load(profilep) as profile:
        rows,zd,crad,l1=scalar_rows(profile,nodes,heads)
    # Norms of the exact retained time/angular polynomials and individual
    # sum-of-moduli bounds for all ordinary arithmetic. The casts and any
    # cancellation in the seven shape reconstruction are paid independently.
    outputs={};basis=shape_matrices()
    for key,j,ray,wfull in weights(root,nodes):
        if np.any(np.asarray(ray)!=RAYS[j]):raise ValueError('different physical ray')
        w=np.nextafter(np.asarray(wfull[BASE:END],dtype=float),0).astype(D)
        v=np.asarray(ray,dtype=D);av=abs(v)
        r=rows[:,:,:,3*j:3*j+3]
        ds=[]
        for k in range(355):
            vals,err=exact_riesz(h,w,r[:,:,k],k,basis)
            ds.append(vals)
        riesz=np.sqrt(np.sum(ds,axis=0))*UP+TINY
        low=[];lowenergy=[];absenergy=[]
        for i in (0,2):
            z=fields4[:,:,:,i:i+2]@v
            low.append(z)
            absolute=abs(fields4[:,:,:,i:i+2])@av
            safe=(np.sqrt(MASS)[None,:]*np.sum(absolute,axis=1))
            # Since |shape_l|<=1, these are sup-in-time coefficient L2
            # bounds. They protect the raw input scale when subtracting
            # potentially very large left and right endpoint ordinates.
            absenergy.append(np.stack([np.linalg.norm(safe*MODE[:355],axis=1),np.linalg.norm(safe,axis=1)],axis=1)*np.sqrt(h[:,None]))
            cl=heads[:,:,:,i+2:i+4].astype(D)@v
            wt=h[:,None,None]/(1+2*np.arange(7))[None,:,None]
            lowenergy.append(np.sqrt(np.stack([np.sum(wt*(cl*MODE)**2,axis=(1,2)),np.sum(wt*cl**2,axis=(1,2))],axis=1))+
                             D('1e-11')*absenergy[-1]+TINY)
        projected=heads[:,:,:,:2].astype(D)@v
        headerr=(loss@av)[:,1:3].astype(D)*UP+TINY
        high=(full@av)[:,1:3].astype(D)*UP+TINY
        # Tight polynomial part and the separately retained high angular
        # tail: for the degree-158 candidate, all true frequencies >512
        # vanish against every retained test. Its coefficient envelope crad,
        # however, multiplies the FULL uncut field error/energy.
        errors=[];whole=[];poly=[];ar=[]
        for i in range(3):
            p=projected-(heads[:,:,:,2*i+2:2*i+4].astype(D)@v if i<2 else 0)
            wt=h[:,None,None]/(1+2*np.arange(7))[None,:,None]
            pn=np.sqrt(np.stack([np.sum(wt*(p*MODE)**2,axis=(1,2)),np.sum(wt*p**2,axis=(1,2))],axis=1))
            fullbound=high+(lowenergy[i] if i<2 else 0)
            # Voluntary extra absolute 5e-8 of original time-angular scale.
            # Each real dot is length <=513, with normalized Toeplitz plus
            # Hankel modulus bound <=2*L1. Two transposes/row foldings,
            # <=1200 time panels, seven Legendre rows, and integrated
            # 12-point interpolation are covered prior to material weighting.
            # This debit also covers the signed primitive norm where direct
            # subtraction is done in extended precision.
            sc=high+(absenergy[i] if i<2 else 0)
            fee=crad*fullbound+l1*(headerr+PROFILE_RADIUS*pn+D('5e-8')*sc)
            errors.append(fee*UP+TINY)
            whole.append(fullbound);poly.append(pn)
            ar.append((5e-8*l1*sc+TINY)*UP)
        ordinary=[];derivative=[]
        for k,fee in enumerate(errors):
            e=np.sqrt(np.sum(fee**2/w[:,[1,2]]))*UP+TINY
            zeta=D('.061151')*h*(1062*fee[:,0]+fee[:,1])
            # In cellwise P5-perp radial derivative norm, add within
            # each element before taking the Euclidean sum across elements.
            zz=np.linalg.norm(zd[:,3*j+k]+zeta)*UP+TINY
            # Pure ordinary and pure derivative are unit-pulse values.
            ordinary.append(float((riesz[k]+e)*XI*UP+TINY))
            derivative.append(float(zz*XI*UP+TINY))
        # The two algebraic orderings give the same physical mixed term
        # before directed arithmetic. All physical signs and the single
        # unknown xi are shared across all seventeen load elements.
        pair=[]
        for k in range(2):
            vals=np.einsum('eij,eij->e',r[:,:,:,k],low[1-k])+np.einsum('eij,eij->e',r[:,:,:,2],low[k])
            er=np.sum(errors[k]*lowenergy[1-k]+errors[2]*lowenergy[k])
            absraw=np.sum(abs(r[:,:,:,k])*abs(low[1-k])+abs(r[:,:,:,2])*abs(low[k]))
            er+=D('1e-11')*(absraw+1)+TINY
            val=np.sum(vals);price=(abs(val)+er)*XI*UP+TINY
            pair.append(dict(unitSignedCenter=float(val),unitRadius=float(er*UP),fullMagnitude=float(price)))
        outputs[key]=dict(ordinary=ordinary,radialDerivative=derivative,mixed=pair,
            referenceUnitRiesz=np.asarray(riesz,dtype=float).tolist(),geometryWidth=np.max(crad,axis=0).tolist(),
            headTimeError=np.sqrt(np.sum(headerr**2,axis=0)).astype(float).tolist())
    rules=[json.loads(x) for p in (root.parent/'bk-rules').glob('*.jsonl') for x in p.read_text().splitlines()]
    out.mkdir(exist_ok=True,parents=True)
    p=out/'compact-signed-closed-stresses.json'
    p.write_text(json.dumps(dict(rows=outputs,directions=hashes,profile=hashlib.file_digest(profilep.open('rb'),'sha256').hexdigest(),
                                 rules=rules),sort_keys=True,allow_nan=False)+'\n')
    print('COMPACT_SIGNED_STRESSES',p.read_text().strip(),hashlib.file_digest(p.open('rb'),'sha256').hexdigest(),flush=True)
    from r633_signed_closed_combinations import run as joint
    with np.load(profilep) as envelope:
        joint(root,out,dict(rows=outputs,edges=envelope['edges']))

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for k in ('root','profilep','out'):parser.add_argument(k,type=Path)
    args=parser.parse_args()
    checkpoint=Path(__file__).with_name('r633-compact-stress-receipt.json')
    if checkpoint.exists():
        saved=checkpoint.read_bytes()
        if hashlib.sha256(saved).hexdigest()!='a4ba14c980c0419cff927213776c184c35ae84a532a077038809742d5a44dccb':
            raise ValueError('changed first native compact measurement')
        audit=json.loads(saved)
        if audit['profile']!=hashlib.file_digest(args.profilep.open('rb'),'sha256').hexdigest():
            raise ValueError('different physical compact profile')
        args.out.mkdir(exist_ok=True,parents=True)
        (args.out/'compact-signed-closed-stresses.json').write_bytes(saved)
        from r633_signed_closed_combinations import run as joint
        with np.load(args.profilep) as f:joint(args.root,args.out,dict(rows=audit['rows'],rules=audit['rules'],edges=f['edges']))
    else:
        run(**vars(args))
