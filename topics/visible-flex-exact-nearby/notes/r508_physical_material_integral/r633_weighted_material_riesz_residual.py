"""Certify the ordinary material residual with the complete weighted P6 Riesz matrix."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import solveh_banded

from r607_south_physical_dtn import digest
from r623_native_reference_material_defects import MASS,MODE,RAYS,WEIGHTS,only
from r623_two_material_responses import VOLUME
from r633_closed_scalar_response_posterior import (AFILES,CAP,FLAT,NEG,POS,LABEL,LFILES,HFILES,INTERNAL_RETAINED,
                                                    loc,weights)
D=np.longdouble
UP=D('1.000001')
TINY=D('1e-85')
PREV='632f48b7bbe35560818b76a4ab2a723dcaac8af4dd0effdb8f6763c154bec680'
BODY='2b44a7ab737a74cf4cdbfb218c93ebd96276bf0dbfe693acf584b6b53d3d6f53'
MESH='83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff'

def put(x):return np.asarray(x,dtype=float).tolist()

def global_nodes(a):
    return np.r_[a[0,0,None],a[:-1,1]+a[1:,0],a[-1,1,None]]

def trid(diag,off,rhs):
    a=np.zeros((2,len(diag)),dtype=float);a[0]=diag;a[1,:-1]=off
    return solveh_banded(a,np.asarray(rhs,dtype=float),lower=True,check_finite=True).astype(D)

def lower_node_cost(h,w,rhs):
    # Scalar discrete modulus of an angular L2 vector is 1-Lipschitz between
    # nodes. The retained P6 both-end evaluation price is h*b/56; the radial
    # P1 contribution is exact and orthogonal to all five bubble derivatives.
    g=w[:,0]/h;d=global_nodes(np.tile((h*w[:,2]/56)[:,None],(1,2)))
    center=trid(d+global_nodes(np.tile(g[:,None],(1,2))),-g,rhs)
    v=g[:,None]*np.diff(center,axis=0)
    action=d[:,None]*center
    action[:-1]-=v;action[1:]+=v
    err=D('2e-12')*(abs(d[:,None]*center)+global_nodes(np.stack((abs(v),abs(v)),axis=1)))+TINY
    res=abs(rhs-action)+err
    en=np.sum(d[:,None]*center**2,axis=0)+np.sum(g[:,None]*np.diff(center,axis=0)**2,axis=0)
    return (np.sqrt(en)+np.sqrt(np.sum(res**2/d[:,None],axis=0)))*UP+TINY

def shape_matrices():
    C=np.zeros((7,7),dtype=D);C[0,:2]=.5;C[1,:2]=[-.5,.5]
    for k in range(2,7):C[k,k]=1/D(2*k-1);C[k-2,k]=-C[k,k]
    inv=1/(2*np.arange(7,dtype=D)+1);b=4/np.arange(3,12,2,dtype=D)
    return C,inv,b,C.T@(C*inv[:,None])

def exact_riesz(h,w,slots,j,basis):
    # Candidate solve uses binary64. Its full residual and energy are priced
    # against the original Gram in extended precision below.
    C,inv,b,M=basis
    f=np.asarray(slots,dtype=D)/np.sqrt(MASS[j])
    t=w[:,0]/h;v=h*(w[:,2]+MODE[j]**2*w[:,1])
    ab=np.asarray(v[:,None,None]*M[None,2:,2:],dtype=float)
    jj=np.arange(5);ab[:,jj,jj]+=np.asarray(t[:,None]*b[None,:],dtype=float)
    abn=v[:,None,None]*M[None,2:,:2]
    tail=np.linalg.solve(ab,np.asarray(np.concatenate((abn,f[:,2:]),axis=2),dtype=float)).astype(D)
    diag=v[:,None,None]*M[None,:2,:2]-np.einsum('ein,eim->enm',abn,tail[:,:,:2])
    diag[:,0,0]+=t;diag[:,1,1]+=t;diag[:,0,1]-=t;diag[:,1,0]-=t
    fr=f[:,:2]-np.einsum('ein,eic->enc',abn,tail[:,:,2:])
    yn=trid(global_nodes(np.diagonal(diag,axis1=1,axis2=2)),(diag[:,0,1]+diag[:,1,0])/2,global_nodes(fr))
    end=np.stack((yn[:-1],yn[1:]),axis=1)
    y=np.concatenate((end,tail[:,:,2:]-np.einsum('ein,enc->eic',tail[:,:,:2],end)),axis=1)
    leg=np.einsum('js,esc->ejc',C,y);dy=y[:,1]-y[:,0]
    energy=np.sum(v[:,None]*np.einsum('ejc,j,ejc->ec',leg,inv,leg),axis=0)
    energy+=np.sum(t[:,None]*(dy*dy+np.einsum('eic,i,eic->ec',y[:,2:],b,y[:,2:])),axis=0)
    q0=v[:,None,None]*np.einsum('ij,ejc->eic',M,y)
    absq=v[:,None,None]*np.einsum('ij,ejc->eic',abs(M),abs(y))
    # Stable signed derivative difference uses the exact common node value.
    q0[:,0]-=t[:,None]*dy;q0[:,1]+=t[:,None]*dy
    q0[:,2:]+=t[:,None,None]*b[None,:,None]*y[:,2:]
    absq[:,:2]+=t[:,None,None]*(abs(y[:,0])+abs(y[:,1]))[:,None,:]
    absq[:,2:]+=t[:,None,None]*b[None,:,None]*abs(y[:,2:])
    storage=D('2e-13')*(absq+abs(f))+TINY
    defect=f-q0
    nodes=abs(global_nodes(defect[:,:2]))+global_nodes(storage[:,:2])+TINY
    de=global_nodes(np.tile(v[:,None]/56,(1,2)))
    rb=abs(defect[:,2:])+storage[:,2:]
    num=np.sum(nodes**2/de[:,None],axis=0)+np.sum(rb**2/(t[:,None,None]*b[None,:,None]),axis=(0,1))
    # Sum squared norms across physical Fourier modes only after this step.
    return ((np.sqrt(np.maximum(0,energy))+np.sqrt(num))*UP+TINY)**2,num

def ref_radii(root,side,g,start,end):
    i=int(side=='north')
    manifest=json.loads(only(root/'bk','manifest.json').read_text())
    a=np.load(only(root/'bk','assembly-radius.npy',manifest['files']['assembly-radius.npy']),mmap_mode='r')[start:end].astype(D)
    with loc(root/'volume','two-negative-material-loads.npz',VOLUME) as f:a+=f['coefficientMomentRadius'][start:end]
    for folder,s,hh,k in [('flat','-closed-positive-seven-and-forms.npz',FLAT[i],'momentRadius'),
                 ('pos','-joined-positive-change.npz',POS[i],'arithmetic'),('neg','-cross-group-endpoint-forms.npz',NEG[i],'radius'+LABEL)]:
        with loc(root/folder,side+s,hh) as f:a[f['cells']-start]+=f[k]
    return np.sqrt(D(709))*a*UP+TINY

def start(root):
    prev=json.loads(only(root/'prev','physical-closed-scalar-posterior.json',PREV).read_text())
    with loc(root/'weights','installed-weights.npz',WEIGHTS) as f:nodes=f['nodes']
    h=np.diff(nodes.astype(D));nn=len(h)
    high=np.zeros((nn,7,355,2));low=np.empty((nn,7,355,4));active=np.empty_like(high)
    body=np.load(only(root/'bk','body.npy',BODY),mmap_mode='r')
    sh=np.zeros((nn,7,4));bh=np.empty((nn,7,2));parts=[]
    for i,di in enumerate(('sn','ns')):
        with loc(root/'high',di+'-closed-material-flux.npz',HFILES[i]) as f:
            if not np.array_equal(nodes,f['nodes']):raise ValueError('high meridian mesh')
            high[:,:,:,i]=f['fieldRows']
    for i,(a,b) in enumerate(((0,2032),(2032,4119))):
        s=('south','north')[i]
        if (prev['parts'][i]['first'],prev['parts'][i]['end'])!=(a,b):raise ValueError('turn and original anchor indexing')
        with loc(root/'active',s+'-two-active-native-rows.npz',AFILES[i]) as f:
            active[a:b]=f['rows']
            if not np.array_equal(nodes,f['nodes']):raise ValueError('physical parameter mesh')
        with loc(root/'low',f'closed-response-{a}-{b}.npz',LFILES[i]) as f:
            low[a:b]=f['rawRows'];sh[a:b]=f['shapeError']
            parts.append({k:f[k].astype(D) for k in ('physicalOuterHalfNorm','actualCoefficient2','nativeArithmetic2','selfArithmetic','componentEnergy2')})
        bh[a:b]=ref_radii(root,s,nodes,a,b)
    print('PRIOR_ORDINARY_AND_Z_DETAIL',json.dumps([dict(side=x['side'],prices={k:[{t:a[t] for t in ('referenceRetained','coefficientAndArithmetic','internalGeometry','physicalCut','alternativeVolume','referenceDerivative','trueCoefficientDerivative','worstDerivativeCells')} for a in v] for k,v in x['prices'].items()}) for x in prev['parts']],sort_keys=True),flush=True)
    return prev,nodes,h,high,low,active,body,sh,bh,parts

def run(root,dest):
    prev,nodes,h,hh,lo,ac,body,sh,bh,parts=start(root)
    cc=np.asarray(prev['parameterCoordinates'],dtype=D)
    basis=shape_matrices();result={}
    for key,ray,v,w0 in weights(root,nodes):
        # A represented positive lower choice of all three published weights.
        w=np.nextafter(np.asarray(w0,dtype=float),0).astype(D)
        av=abs(v);nrm=np.sum(v*v);lc=cc[:,:2]@v;beta=cc[:,2:]@v
        v64=np.asarray(v,dtype=float);p64=np.asarray(lc,dtype=float)
        sq=np.zeros(4,dtype=D);num=sq.copy();rad=np.zeros((len(h),7,4),dtype=D)
        for j in range(355):
            hw=hh[:,:,j]@v64;ref=body[:,:,j]@v64
            x=lo[:,:,j,:2]@v64;y=lo[:,:,j,2:]@v64;par=ac[:,:,j]@p64
            gauge=np.zeros_like(y)
            if not j:gauge[0,0]+=beta[0];gauge[-1,1]-=beta[0]
            if j:gauge[2031,1]+=float(beta[1]*(1-D(.43)**2)*j*D(.43)**(j-1))
            rows=np.stack((hw-x-par,hw-y-gauge,ref-x-par,ref-y-gauge),axis=2)
            mass=abs(hh[:,:,j])@av;rmass=abs(body[:,:,j])@av
            X=abs(lo[:,:,j,:2])@av;Y=abs(lo[:,:,j,2:])@av;P=abs(ac[:,:,j])@abs(lc)
            mag=np.stack((mass+X+P,mass+Y+abs(gauge),rmass+X+P,rmass+Y+abs(gauge)),axis=2)
            rad+=(D('4e-13')*mag+TINY)**2/MASS[j]
            vals,res=exact_riesz(h,w,rows,j,basis);sq+=vals;num+=res
        rad=np.sqrt(rad)
        rad[:,:,0]+=sh[:,:,:2]@av;rad[:,:,1]+=sh[:,:,2:]@av
        rad[:,:,2]+=sh[:,:,:2]@av+bh@av;rad[:,:,3]+=sh[:,:,2:]@av+bh@av
        # Include .43 as both an exact decimal and the original binary input.
        rad[2031,1,[1,3]]+=D('1e-12')*abs(beta[1])
        rn=global_nodes(rad[:,:2]);nc=lower_node_cost(h,w,rn)
        bc=np.sum(rad[:,2:]**2*h[:,None,None]*np.arange(3,12,2)[None,:,None]/(4*w[:,0,None,None]),axis=(0,1))
        ar=np.sqrt(nc**2+bc)*UP+TINY
        direct=[];alternate=[];prices=[]
        rayerrs=[];selfDetails=[]
        for i,q in enumerate(prev['parts']):
            group=q['prices'][key];direct.append([v0['directVolume'] for v0 in group]);alternate.append([v0['alternativeVolume'] for v0 in group])
            u=parts[i];L=np.sqrt(u['actualCoefficient2'])+np.sqrt(u['nativeArithmetic2']);en=np.sqrt(u['componentEnergy2'])
            error=np.einsum('esi,esk->ik',L[:,:,:4],en[:,:,:4])
            norms=u['physicalOuterHalfNorm'][i]
            oldfull=np.minimum(error,error.T)+u['selfArithmetic']+CAP[i]*np.outer(norms[:4],norms[:4])
            old=av@oldfull[2:,:2]@av
            # Both new direction energies were measured directly on the coupled
            # field before absolute values. No pulse or phase is in this scalar.
            ia=4+ray;ib=6+ray
            new=min(np.sum(L[:,:,ia]*en[:,:,ib]),np.sum(L[:,:,ib]*en[:,:,ia]))
            new+=av@u['selfArithmetic'][2:,:2]@av+CAP[i]*norms[ia]*norms[ib]
            # old is a positive literal debit from the earlier exact same
            # source and positive arrays. Subtract its lower rounding only.
            prior=D(q['rayK'][key]['error'])
            rest=max(D(0),prior-old*(1-D('2e-8')))
            selfDetails.append(dict(oldSelf=put(old),directionalSelf=put(new),otherDirectional=put(rest)))
            rayerrs.append(rest+new*UP+TINY)
        vol=np.sqrt(np.sum(np.asarray(direct,dtype=D)**2,axis=0))
        alt=np.sqrt(np.sum(np.asarray(alternate,dtype=D)**2,axis=0))
        totals=np.sqrt(sq)+ar+np.r_[vol,alt+D(INTERNAL_RETAINED[key])]
        for i in range(2):
            pri=prev['rows'][key]['twoSources'][i];oo=min(D(pri['ordinary']),totals[i]*UP,totals[i+2]*UP)
            z=D(pri['derivative'])
            prices.append(dict(direction=pri['direction'],ordinary=float(oo),derivative=float(z),
                normalizedCharge=float((oo**2+18*(1+1/D('.065'))/.0998*z*z)/nrm*UP+TINY)))
        oldError=D(prev['rows'][key]['referenceTrialError']);debit=sum(D(q['rayK'][key]['error']) for q in prev['parts'])
        newError=max(D(0),oldError-debit*(1-D('2e-8')))+sum(rayerrs)
        from r633_closed_scalar_response_posterior import GG
        center=v@np.mean(GG,axis=2)@v+D(prev['rows'][key]['referenceTrial'])
        radius=av@((GG[:,:,1]-GG[:,:,0])/2)@av+newError
        oldbox=prev['rows'][key]['normalizedTrial']
        box=[max(oldbox[0],float((center-radius)/nrm-D('1e-13'))),min(oldbox[1],float((center+radius)/nrm+D('1e-13')))]
        if box[0]>box[1]:raise ArithmeticError('incompatible directional trial forms')
        result[key]=dict(rieszCenterUpper=put(np.sqrt(sq)*UP),candidateResidual=put(np.sqrt(num)*UP),
            inputMomentArithmetic=put(ar),sourceFees=put(np.r_[vol,alt]),completeOrdinary=put(totals*UP),charges=prices,
            unchangedPhysicalRows=prev['rows'][key]['originalBorders'],normalizedTrial=box,directionalContributions=selfDetails,referenceTrialError=float(newError*UP))
    rules=[json.loads(s) for p in (root.parent/'bk-rules').glob('*.jsonl') for s in p.read_text().splitlines()]
    ans=dict(rows=result,rules=rules,previous=PREV)
    dest.mkdir(exist_ok=True,parents=True);p=dest/'complete-weighted-material-riesz.json'
    p.write_text(json.dumps(ans,sort_keys=True,allow_nan=False)+'\n')
    print('COMPLETE_WEIGHTED_MATERIAL_RIESZ',json.dumps(ans,sort_keys=True),digest(p),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('dest',type=Path)
    a=p.parse_args();run(a.root,a.dest)
