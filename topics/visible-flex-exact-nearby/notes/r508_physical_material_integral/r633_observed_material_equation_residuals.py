"""Price the two signed error equations after removing their four measured observations."""
import argparse
import json
from fractions import Fraction as F
from pathlib import Path

import numpy as np

from r633_common_wave_equation_posterior import (C,D,DIRECTIONS,GRID,MASS,MODE,SIGMA,TINY,UP,
    BETA,exact_riesz,global_nodes,lower_node_cost,one,prepare,rational,shape_matrices,weighted_modes)
from r633_distributed_adjoint_material_responses import Loads
from r633_weighted_material_riesz_residual import trid
from r633_reprice_common_signed_material_errors import flat,hull,up,vertices

TARGETS = DIRECTIONS + [tuple(F(int(x),2048) for x in C[:,k]) for k in (2,3)]


def columns(rows,loads,j):
    z=np.zeros((len(rows),7,12),dtype=D)
    original=weighted_modes(rows,j)
    z[:,:,:6]=original[:,:,:6]
    z[:,:,6:8]=loads.q[:,:,j]
    z[:,0,8:10]=loads.nodal[:-1,j]
    z[-1,1,8:10]=loads.nodal[-1,j]
    z[:,:,10:]=original[:,:,6:]
    return z


def candidate_gram(h,w,loads,rows,basis):
    # Every solve here selects coefficients for independent certified tests below.
    _,_,b,M=basis
    gram=np.zeros((12,12))
    for j in range(355):
        f=np.asarray(columns(rows,loads,j),dtype=float)/np.sqrt(float(MASS[j]))
        t=np.asarray(w[:,0]/h,dtype=float)
        v=np.asarray(h*(w[:,2]+MODE[j]**2*w[:,1]),dtype=float)
        full=v[:,None,None]*np.asarray(M,dtype=float)
        full[:,0,0]+=t;full[:,1,1]+=t;full[:,0,1]-=t;full[:,1,0]-=t
        k=np.arange(5);full[:,k+2,k+2]+=t[:,None]*np.asarray(b,dtype=float)
        tail=np.linalg.solve(full[:,2:,2:],np.concatenate((full[:,2:,:2],f[:,2:]),axis=2))
        reduced=full[:,:2,:2]-full[:,:2,2:]@tail[:,:,:2]
        rhs=f[:,:2]-full[:,:2,2:]@tail[:,:,2:]
        x=np.asarray(trid(global_nodes(np.diagonal(reduced,axis1=1,axis2=2)),
                          (reduced[:,0,1]+reduced[:,1,0])/2,global_nodes(rhs)),dtype=float)
        ends=np.stack((x[:-1],x[1:]),axis=1)
        y=np.concatenate((ends,tail[:,:,2:]-tail[:,:,:2]@ends),axis=1)
        gram+=f.reshape(-1,12).T@y.reshape(-1,12)
    return (gram+gram.T)/2


def select(gram,d,other,vmodel,source):
    # Variables u and v multiply -B*Y+R and B*QC-R. Two gauges are free.
    lift=np.zeros((12,10))
    lift[2:6,:4]=-np.eye(4);lift[6:10,:4]=np.eye(4)
    lift[:2,4:8]=C;lift[6:10,4:8]=-np.eye(4)
    lift[10:,8:]=np.eye(2)
    d0=np.zeros(12);d0[:2]=list(map(float,d))
    loss=lift.T@gram@lift
    # Estimate already paid positive fees in the selection metric only.
    k=np.diag(other/float(SIGMA))
    pen=np.zeros((12,10))
    pen[:4,:4]=np.diag(vmodel/float(SIGMA))
    pen[4:8,4:8]=np.diag(source/float(SIGMA))
    pen[8:,:4]=-k;pen[8:,4:8]=k
    yield np.zeros(4,dtype=np.int64),np.zeros(4,dtype=np.int64),np.zeros(2)
    for factor in (0.,1.,8.):
        cur=loss+factor*(pen.T@pen)
        norm=np.sqrt(np.maximum(1e-120,np.diag(cur)))
        rhs=(lift.T@gram@d0)/norm
        guess=-np.linalg.pinv(cur/(norm[:,None]*norm[None,:]),rcond=1e-13)@rhs/norm
        if not np.isfinite(guess).all() or max(abs(guess[:8]))>.125 or max(abs(guess[8:]))>1e6:continue
        yield np.rint(GRID*guess[:4]).astype(np.int64),np.rint(GRID*guess[4:8]).astype(np.int64),guess[8:]


def run(root,out):
    out.mkdir(parents=True,exist_ok=True)
    rows,sr,native,zq,pc,pr,w,h,_,_,gi,orig,mix,old,_=prepare(root,out)
    if np.finfo(D).nmant < 63:
        raise ValueError('extended arithmetic requires a 64-bit significand')
    with np.load(one(root/'weights','installed-weights.npz')) as installed:
        loads=Loads(one(root/'loads','manifest.json').parent,installed['nodes'])
    reference=one(root,'four-original-correlated-source-actions.json')
    correlated=json.loads(reference.read_text())
    import hashlib
    if hashlib.sha256(reference.read_bytes()).hexdigest()!='444d8808b9c63b582c5c0a626b47bb37f0db02b0cb0b5c0a961190c7c9f30cad' or correlated['coefficientMatrix']!=C.tolist():
        raise ValueError('different four subtracted material actions')
    rc=np.asarray(correlated['center'],dtype=D);rw=np.asarray(correlated['radius'],dtype=D)
    beta=np.sqrt(BETA)
    kz=D('.061151')*np.max(h)*np.sqrt(1+D(1062)**2)*UP
    ez=D('6.147493e-10')
    ep=(ez+kz*beta*SIGMA)*UP
    # Keep the original flat norm in the denominator of every stored comparison.
    # Only the input radius belongs to the improved quarter-reserve result.
    e0=F('7.082200e-10')
    enew=F('6.147493e-10')
    zadd=F('1.000002')*F('.061151')*F('.011979894')*up(F(1+1062**2))*up(F(18)*(1+1/F('.065'))/F('.0998'))*F('6.035906e-14')
    ratio=(enew+zadd)/(e0+zadd)
    prior=list(map(F,mix['residualYOnOriginal']))
    used=[min(p,min(up(1-F(j,32)+F(j,32)*ratio**2)*F(row[k]) for j,row in enumerate(mix['sourceWeights']))) for k,p in enumerate(prior)]
    fix=[min(F(r),F(r)-max(F(0),p/F('1.000004')-F('1e-94')-c)) for r,p,c in zip(mix['remaining'],prior,used,strict=True)]
    cap=np.array([rational(x) for x in used],dtype=D)*UP+TINY
    fixed=np.array([rational(x) for x in fix],dtype=D)*UP+TINY
    P=np.asarray(old['componentControls'],dtype=D)*UP
    zy=np.asarray(old['zeroDerivative'],dtype=D)*UP
    basis=shape_matrices()
    results=[]
    for lam in (D(0),D('.75'),D(1)):
        weight=((1-lam)*w+lam*(SIGMA/ep)**2)*(1-D('3e-12'))
        gram=candidate_gram(h,weight,loads,rows,basis)
        meta=[];vec=[]
        for m,d in enumerate(TARGETS):
            for ui,vi,gauge in select(gram,d,np.asarray(fixed,float),np.asarray(cap,float),np.asarray(rw.max(axis=0),float)):
                af=[F(x)+sum(F(int(c)*int(y),GRID) for c,y in zip(row,vi,strict=True)) for x,row in zip(d,C,strict=True)]
                if any(a.numerator.bit_length()>62 for a in af):continue
                alpha=np.array([rational(a) for a in af],dtype=D)
                u=ui.astype(D)/GRID;v=vi.astype(D)/GRID
                meta.append((m,ui,vi,alpha))
                vec.append(np.r_[alpha,-u,u-v,gauge])
        if not vec:continue
        X=np.stack(vec,axis=1).astype(D);sx=abs(X)
        square=np.zeros(X.shape[1],dtype=D)
        radii=np.zeros((len(h),7,X.shape[1]),dtype=D)
        for j in range(355):
            B=columns(rows,loads,j)
            rhs=np.einsum('esc,cm->esm',B,X)
            ar=D('2e-13')*np.einsum('esc,cm->esm',abs(B),sx)+TINY
            ar+=np.einsum('esc,cm->esm',loads.rad[:,:,j].astype(D),sx[6:8])
            radii+=ar**2/MASS[j]
            cost,_=exact_riesz(h,weight,rhs,j,basis);square+=cost
        rad=np.sqrt(radii)+np.einsum('esc,cm->esm',sr,sx[:6])
        rad[2031,1]+=D('1e-12')*sx[11]
        end=lower_node_cost(h,weight,global_nodes(rad[:,:2]))
        bubble=np.sum(rad[:,2:]**2*h[:,None,None]*np.arange(3,12,2)[None,:,None]/(4*weight[:,0,None,None]),axis=(0,1))
        er=np.einsum('esc,cm->esm',native,sx[:6])
        bank=np.sqrt(np.sum(er**2/weight[:,:,None],axis=(0,1)))
        p6=(np.sqrt(square)+np.sqrt(end**2+bubble)+bank)*SIGMA*UP+TINY
        for j,(m,ui,vi,a) in enumerate(meta):
            u=ui.astype(D)/GRID;v=vi.astype(D)/GRID
            k=int(np.argmax(abs(a)));lo=min(abs(a));sg=2 if a[0]*a[1]>=0 else 3
            qz=(max(abs(a))-lo)*zq[:,k]+lo*zq[:,sg]
            # The stored four zY costs dominate (A*Y-R)|Z. Both nodal
            # observations have zero restriction to the real continuous Z.
            z=SIGMA*beta*(np.linalg.norm(qz)+zy@abs(u)+np.sqrt(D('5.073e-14'))*sum(abs(v[:2])))*UP+TINY
            av=np.r_[a,-u]
            par=P@(abs(pc@av)+(pr+D('2e-13')*abs(pc))@abs(av))*UP+TINY
            vu=(cap@abs(u))*UP+TINY
            rem=(fixed@abs(v-u))*UP+TINY
            center=rc@v
            total=(rw@abs(v)+D('2e-13')*abs(rc)@abs(v)+p6[j]+z+par+vu+rem)*UP+TINY
            intervals=[[str(F(float(x))-F(float(y*UP+abs(x)*D('2e-14')+TINY))),
                        str(F(float(x))+F(float(y*UP+abs(x)*D('2e-14')+TINY)))] for x,y in zip(center,total)]
            results.append(dict(direction=m,lambdaValue=float(lam),u=ui.tolist(),v=vi.tolist(),den=GRID,
                                gauges=X[10:,j].astype(float).tolist(),p6=float(p6[j]),zero=float(z),parameters=float(par),
                                deltaV=float(vu),remaining=float(rem),sourceUpper=((rw@abs(v))*UP+TINY).astype(float).tolist(),intervals=intervals))
    boxes=[]
    for b,mb in zip(orig['boxes'],mix['boxes'],strict=True):
        boxes.append([(max(-F(n),F(x)-F(y)),min(F(n),F(x)+F(y))) for x,y,n in zip(b['center'],b['radii'],mb['observation'],strict=True)])
    errors=hull([[(F(float(x))-F(float(y+f))*F('1.000001')-F('1e-94'),F(float(x))+F(float(y+f))*F('1.000001')+F('1e-94'))
                  for x,y,f in zip(a,b,fixed,strict=True)] for a,b in zip(rc,rw,strict=True)])
    strips=[]
    for m,d in enumerate(TARGETS):
        entries=[[(F(a),F(b)) for a,b in row['intervals']] for row in results if row['direction']==m]
        if entries: strips.append((d,max(min(p[0] for p in vals) for vals in entries),min(max(p[1] for p in vals) for vals in entries)))
    # A previously measured row also gives an s strip with v=u. Reprice
    # it at the same new radius and shift its source before intersecting.
    prior_file=one(root,'two-actual-signed-wave-errors.json')
    if hashlib.sha256(prior_file.read_bytes()).hexdigest()!='41f4db2b854bc7b7c3ab1d1cdac41190120728a3d1a17b119b349be5ce86d713':
        raise ValueError('different original signed equations')
    measured=json.loads(prior_file.read_text())
    for m,d in enumerate(measured['signedDirections']):
        ds=tuple(F(x) for x in d)
        vals=[]
        for row in measured['controls']:
            if row['direction']!=m:continue
            u=[F(n,row['den']) for n in row['u']]
            lam=F(row['lambdaValue'])
            sc=up(1-lam+lam*ratio**2)
            base=(sc*F(row['p6'])+F(row['zero'])+F(row['twoParameters'])+min(F(row['differenceOfV']),sum(abs(x)*c for x,c in zip(u,used,strict=True))))*F('1.000000001')+F('1e-93')
            zz=[sum(F(x)*v for x,v in zip(c,u,strict=True)) for c in correlated['center']]
            hh=[base+sum(F(x)*abs(v) for x,v in zip(c,u,strict=True)) for c in correlated['radius']]
            vals.append((min(x-e for x,e in zip(zz,hh)),max(x+e for x,e in zip(zz,hh))))
        strips.append((ds,max(x[0] for x in vals),min(x[1] for x in vals)))
    y,n=vertices(gi,hull(boxes),errors,strips)
    record=dict(source='444d8808b9c63b582c5c0a626b47bb37f0db02b0cb0b5c0a961190c7c9f30cad',directions=[[str(x) for x in d] for d in TARGETS],
                strips=[([str(x) for x in d],str(l),str(h)) for d,l,h in strips],tests=results,y=str(y),
                fullUnheld=str(min(enew,flat(y))+F('1.870001e-14')),vertices=n)
    path=out/'observed-native-material-equations.json'
    path.write_text(json.dumps(record,sort_keys=True,allow_nan=False)+'\n')
    print('OBSERVED_SIGNED_EQUATIONS',json.dumps({k:v for k,v in record.items() if k!='tests'},sort_keys=True),
          hashlib.sha256(path.read_bytes()).hexdigest(),flush=True)
    del rows
    (out/'two-equation-rows.npy').unlink()


if __name__ == '__main__':
    p=argparse.ArgumentParser()
    p.add_argument('root',type=Path);p.add_argument('out',type=Path)
    args=p.parse_args()
    run(args.root,args.out)
