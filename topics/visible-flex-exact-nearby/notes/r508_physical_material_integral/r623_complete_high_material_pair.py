"""Measure both actual material conormal rows using the complete turning basis.

The northern high inputs are the 2097-mode P4 fields. The southern inputs
are the certified incident P4 and remote P2. The two original end rows
and the full Gaussian error use physical cosine coefficients including mean.
"""
import argparse
import json
import math
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import legvander

from r607_south_physical_dtn import digest
from r623_native_reference_material_defects import only,WEIGHTS
from r623_north_material_mixed_centers import form_moments,material_kernels,opnorm
from r623_north_material_turn_basis import VALUES,SLOPES,mesh as nmesh
from r623_north_tight_mixed_evaluation import physical_rows
from r623_south_material_turn_basis import mesh as smesh
from r623_two_material_responses import BEFORE,VOLUME,PORT,TURN
from r623_two_physical_turn_trace_prices import complement_trace
from r623_zero_turn_physical_pairings import Primal

UP=1.000006
TINY=1.e-90
LAM=math.sqrt(1134226)
HIGH='ba5cfc88cd9d307da96361cb9035f457f4eaebf9ca80e6162a52b4d9a2fccad8'
NENERGY='6bd6e9fbbcc1b1bb5b65de9725f17fc67b66ef06c8825989d4c474daddb646e8'
MOTHER={'north':'9a9b6113d836ee86a6c0a4b9572c9e8e8e5a6eaae53ba039b56497887fec317f',
        'south':'6422be762e4c7a698214097f0c20b979de065a9dbc38304a542e98d2685ceb48'}
MODELS={'south':('wide-trial-355.npz','south-full-coefficient-trial.npz')}
MU={'south':-.000035918233789,'north':-.000004099098897}
REMAINDER={'south':8.147e-8+6.85e-8,'north':1.235e-9+8.88e-8}
POLAR={'south':.00015,'north':.00012}
TRUE_MEAN={'south':[-1.0884496e-20,-5.5142576e-17],'north':[-4.2484210e-17,1.1201519e-20]}
MEAN_ERROR={'south':[.0000337530331,.000233997288],'north':[.000303055405,.000297611681]}
RAYS=np.array([[33/64,1.],[1.,-5/8]]*2)
ORDER=('incident','remote')


def wing_mesh(side):
    return nmesh() if side=='north' else smesh()


class NorthernHigh:
    def __init__(self,base,incident):
        k=int(incident)
        with np.load(only(base/'high','north-two-complete-high-trials.npz',HIGH)) as f:
            self.nodes=f['nodes']
            Y=f['coefficients']
            if not np.array_equal(self.nodes,nmesh()) or not np.array_equal(f['modes'],np.arange(2097)):
                raise ValueError('wrong P4 angular or radial frame')
            if not np.array_equal(Y[0,0],f['root']) or not np.array_equal(Y[:-1,1],Y[1:,0]):
                raise ValueError('nonconforming complete northern candidate')
            self.y=Y[:,:,:,k].copy()
        self.den=LAM if incident else 1.
        self.root=self.y[0,0]/self.den
        self.cut=self.y[-1,1]/self.den
        with np.load(only(base/'energy','north-high-physical-energy.npz',NENERGY)) as c:
            self.energy=float(c['allEnergy'][0,k])
        self.cell=-1

    def evaluate(self,l,r,x):
        i=np.searchsorted(self.nodes,l,side='right')-1
        a,b=self.nodes[i:i+2];h=b-a
        if not a<=l<r<=b:raise ValueError('unresolved northern P4 mesh')
        if i!=self.cell:
            self.cell=i
            c=self.y[i]/self.den
            self.cv=VALUES.T@c
            self.ct=(SLOPES.T@c)/h
            # Also encloses the final division by the irrational incident normalization.
            a0=np.sum(abs(c),axis=0)
            self.eh=4.e-13*a0+TINY
            self.et=4.e-12*a0/h+TINY
            self.hm=np.sum(abs(self.cv),axis=0)*UP+self.eh
            self.tm=np.sum(abs(self.ct),axis=0)*UP+self.et
        d=((l-a)+(l-b)+2*(r-l)*x)/h
        v=legvander(d,4)
        return v@self.cv,v@self.ct,self.hm,self.tm,self.eh,self.et


def moments(base,side,kind,library,out):
    north=side=='north'
    ns=wing_mesh(side)
    if north:
        high=NorthernHigh(base,kind=='incident')
    else:
        ix=ORDER.index(kind)
        high=Primal(side,ix==0,base/'model',base/'geometry',
                    only(base/'base','remote-positive-trial.npz'),
                    only(base/kind,MODELS[side][ix]))
    # Native products and true coefficient errors are separate integrations.
    form_moments(base,kind,library,out,side=side,high=high,nodes=ns)
    dx,gauss,count=physical_rows(base,kind,side=side,high=high,nodes=ns)
    f=out/(kind+'-positive-mixed-moments.npz')
    d=out/(kind+'-actual-coefficient-radii.npz')
    np.savez_compressed(d,ordinary=dx,weak=gauss,modelSHA=digest(f),nodes=ns)
    print('TRUE_MIXED_MOMENTS',side,kind,digest(d),count,flush=True)


def kernels(base,side):
    north=int(side=='north')
    k=material_kernels(base,north)
    with np.load(only(base/'weights','installed-weights.npz',WEIGHTS)) as w:
        nodes=w['nodes'].astype(np.longdouble)
    left,right=np.asarray(TURN[north],dtype=np.longdouble)
    e=np.searchsorted(nodes,left,'right')-1
    d,h=complement_trace(nodes,e,left,right)
    return np.vstack((k,np.asarray([d,h],dtype=float)*UP+TINY))


def low_columns(base,side,out):
    north=side=='north';ns=wing_mesh(side);cut=(-1,1) if north else (0,0)
    trace=(0,0) if north else (-1,1)
    K=kernels(base,side)
    names=('remote','incident') if north else ORDER
    rec=json.loads(only(base/'basis',side+'-material-turn-trials.json').read_text())
    if rec['mother']['sha256']!=MOTHER[side]:raise ValueError('wrong P4 family')
    moments=[];true=[]
    for name in names:
        p=only(base/'moments',name+'-positive-mixed-moments.npz')
        h=json.loads(only(base/'moments',name+'-positive-mixed-moments.json').read_text())
        if h['sha256']!=digest(p):raise ValueError('incorrect mixed moment file')
        m=np.load(p);s=np.load(only(base/'moments',name+'-actual-coefficient-radii.npz'))
        if str(s['modelSHA'])!=h['sha256'] or not np.array_equal(ns,m['nodes']) or not np.array_equal(ns,s['nodes']):
            raise ValueError('different native model or test mesh')
        moments.append(m);true.append(s)
    tent=np.zeros((2,3));pad_tent=np.zeros((2,2))
    if north:
        with np.load(only(base/'energy','north-high-physical-energy.npz',NENERGY)) as e:
            data=json.loads(str(e['rootSlopeCharges']))
            tent=np.asarray(data['fixedTent']).T/np.array([1.,LAM])[:,None]*UP
            pad_tent=np.asarray(data['padExtra']).T/np.array([1.,LAM])[:,None]*UP
    measured=np.zeros((355,2));M0=np.zeros(355)
    # slots are coefficient, node arithmetic, synthesis, cap remainder,
    # fixed-face pad, contraction roundoff, weak Gauss, optional affine extension.
    blocks=np.zeros((23,6,2,8))
    if len(rec['bands'])!=23:raise ValueError('incomplete material head')
    for n,row in enumerate(rec['bands']):
        path=only(base/'fields',f'{side}-material-turn-trials-{n:02d}.npz',row['sha256'])
        with np.load(path) as data:
            modes,J,y=data['modes'],data['launches'],data['coefficients']
            if not np.array_equal(data['nodes'],ns) or not np.array_equal(J,np.arange(16*n,min(355,16*(n+1)))):
                raise ValueError('incomplete or permuted original family')
        if not np.array_equal(y[trace],np.eye(len(modes))[:,J-modes[0]]):
            raise ValueError('test misses the true turning input')
        if modes[0]==0:M0[J]=y[cut][0]
        hz=3*modes
        ids=np.flatnonzero(modes)
        for j,m in enumerate(moments):
            measured[J,j]=np.einsum('eak,eakj->j',m['actions'][:,:,modes],y,optimize=True)
        # Load arrays from compressed NPZ once per block, outside the element loop.
        er=[m['errors'] for m in moments];delta=[s['ordinary'] for s in true]
        weak=[s['weak'] for s in true]
        rounding=[2e-9*np.einsum('eak,eakj->j',m['absolute'][:,:,modes],abs(y),optimize=True)+TINY for m in moments]
        for i,scale in enumerate(np.sqrt(K[:,J])):
            fee=blocks[n,i];ws=np.zeros(2);new=np.zeros(2)
            near=np.zeros(3)
            for e,width in enumerate(np.diff(ns)):
                z=y[e]*scale
                v=np.einsum('ad,akj->dkj',VALUES,z)
                p=np.einsum('ad,akj->dkj',SLOPES,z)/width
                hzv=hz[None,:,None]*v
                sl=np.array([sum(opnorm(vd) for vd in p),sum(opnorm(vd) for vd in hzv),sum(opnorm(vd) for vd in v)])
                def point(terms):
                    return np.linalg.norm(1.415*np.sum(abs(terms),axis=(0,1)))*UP+TINY
                pointwise=np.array([point(v),point(p),point(hzv)])
                if north and ns[e]<ns[0]+.001:near=np.maximum(near,sl)
                for j in range(2):
                    fee[j,:3]+=er[j][e]@sl
                    new[j]+=delta[j][e]@sl
                    ws[j]+=pointwise@weak[j][e]@pointwise
            for j,m in enumerate(moments):
                err=1.22e-15*math.sqrt(ws[j])*UP+TINY
                if new[j]+err<fee[j,0]:
                    fee[j,0]=new[j];fee[j,6]=err
                fee[j,2]/=10
                hcut=m['cutHeight'];hc=abs(hcut[0])
                qh=np.linalg.norm(hcut[1:]*(1+(3*np.arange(1,len(hcut)))**2)**.25)*UP+TINY
                mean=np.linalg.norm(M0[J]*scale)*UP+TINY
                qq=opnorm(y[cut][ids]*scale*(1+hz[ids,None]**2)**.25) if len(ids) else 0.
                t=REMAINDER[side]
                fee[j,3]=t*(hc+qh)*mean+(t*hc+POLAR[side]*qh)*qq
                # The signed constant part of the polar map is handled below.
                fee[j,4]=m['rootPad'][1]*max(3*J*scale)+m['rootPad'][2]*max(scale)
                fee[j,5]=np.linalg.norm(rounding[j]*scale)*UP+TINY
                fee[j,7]=tent[j]@near+pad_tent[j]@np.array([max(3*J*scale),max(scale)])
    # Positive boundary/negative native stresses have opposite incidence at the two turns.
    ref=np.empty_like(measured);nat=np.empty_like(measured)
    from r623_two_material_responses import VOLUME,BEFORE,PORT
    with np.load(only(base/'previous','two-full-scalar-material-columns.npz',BEFORE)) as p, \
         np.load(only(base/'negative','two-negative-material-loads.npz',VOLUME)) as q, \
         np.load(only(base/'ports',side+'-corrected-physical-row.npz',PORT[side])) as c:
        for j,di in enumerate(('sn','ns')):
            tag=di+'_'+side[0];remote=(north==(j==0))
            nr=q[tag]
            if remote and not np.array_equal(c['rootHeight'],nr[:,0]):raise ValueError('different remote root data')
            ref[:,j]=c['signedWeakPort'] if remote else p[tag]
            nat[:,j]=nr[:355,1]
    blocks=blocks*UP+TINY
    meanvector=MU[side]*M0
    highmean=np.array([m['cutHeight'][0] for m in moments])
    pure=measured+(1 if north else -1)*nat-ref
    direct=pure+meanvector[:,None]*highmean
    shared=pure+meanvector[:,None]*np.array(TRUE_MEAN[side])
    ar=2e-13*(1+abs(measured)+abs(nat)+abs(ref)+abs(meanvector[:,None])*np.maximum(1.,abs(highmean)))
    rounded=np.sqrt(K@(ar**2))*UP+TINY
    r0=np.sqrt(np.sum(np.sum(blocks[:,:,:,:7],axis=-1)**2,axis=0))*UP+rounded
    r1=np.sqrt(np.sum(np.sum(blocks,axis=-1)**2,axis=0))*UP+rounded
    centers=[];grams=[];rayerr=[]
    for k,w in enumerate(RAYS):
        kk=K[k];cs=[];gs=[];es=[]
        for C in (direct,shared):
            MC=C*np.sqrt(kk)[:,None];G=MC.T@MC
            gs.append(G);cs.append(np.linalg.norm(MC@w)*UP+TINY)
        for end in (7,8):
            block=np.sum(blocks[:,k,:,:end],axis=-1)@abs(w)
            es.append(np.linalg.norm(block)*UP+rounded[k]@abs(w)+TINY)
        centers.append(cs);grams.append(gs);rayerr.append(es)
    out.mkdir(parents=True,exist_ok=True);f=out/(side+'-full-high-material-pair.npz')
    np.savez_compressed(f,modes=np.arange(355),basisCutMean=M0,polarMeanVector=meanvector,kernels=K,
        coordinates=names,trialFormWithoutPolarMean=measured,trialCutMeans=highmean,nativePositiveTau=nat,
        originalEncoded=ref,regularCorrection=pure,directCorrection=direct,meanRecentered=shared,
        rowCharges=blocks,constantEvaluation=r0,affineEvaluation=r1,rayError=rayerr,
        centerNorms=centers,centerQuadraticForms=grams,meanRadius=MEAN_ERROR[side])
    result=dict(side=side,sha256=digest(f),center=centers,rayError=rayerr,
        rowConstant=r0.tolist(),rowAffine=r1.tolist(),trialCut=highmean.tolist(),
        signedMeanCost=(np.sqrt(K@(meanvector**2))*UP+TINY).tolist(),
        domain='complete 0..354 physical pressure; DWR energy product and moving representative in separate ledgers')
    (out/(side+'-full-high-material-pair.json')).write_text(json.dumps(result,sort_keys=True))
    print('COMPLETE_PHYSICAL_MIXED_PAIR',json.dumps(result,sort_keys=True),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('task',choices=('moments','columns'))
    p.add_argument('side',choices=('north','south'))
    p.add_argument('base',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--kind',choices=ORDER)
    p.add_argument('--library',type=Path)
    a=p.parse_args()
    if a.task=='moments':moments(a.base,a.side,a.kind,a.library,a.out)
    else:low_columns(a.base,a.side,a.out)
