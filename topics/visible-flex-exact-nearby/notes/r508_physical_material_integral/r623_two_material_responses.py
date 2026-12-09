"""Restrict both R623 trial fields to the original physical spaces and separate their border data."""
import argparse
import json
import math
from fractions import Fraction
from pathlib import Path

import numpy as np

from r623_endpoint_measurements import file_sha
from r623_full_scalar_material_columns import TURN,antiderivative_complement
from r623_negative_material_loads import MASS,MESH_SHA,original_shapes

VOLUME='9bc9004f43bea2ee75404746de8c0fcbf484cdf04a841c96344e429dc1ec6276'
BEFORE='5b5ea2c432bc257a7fc75d091d6274f16d3e1afe0281fcea190ce5b1d276474d'
PORT={'south':'0334f508782e2ccc62b4a4978cad361d5850725e75a6a36ad0308018dbc2ab3f',
      'north':'20e2f201e1500cf321683346415e0e954027e0afce1cd22a7ee3ef3272277d00'}
PRICE={'south':.00004715173,'north':.000112411622}
INCIDENT={'south':.100210711,'north':.438650217}
UP=1.00000008
EPS=1.e-100
N=355
G=.501/np.sqrt(1+9*np.arange(N,dtype=float)**2)
NAMES=['normal forward','normal reverse','transpose forward','transpose reverse',
       'normal unit mean gauge','normal unit amplitude gauge','transpose unit scaled metric','transpose unit curvature']
KIND=['normal']*2+['transpose']*2+['normal']*2+['transpose']*2


def checked(d,suffix,sha):
    paths=list(Path(d).rglob(suffix))
    if len(paths)!=1 or file_sha(paths[0])!=sha:raise ValueError(('incorrect source',suffix))
    return paths[0]


def assemble(a):
    volume=checked(a.old,'two-negative-material-loads.npz',VOLUME)
    oldrows=checked(a.old,'two-full-scalar-material-columns.npz',BEFORE)
    raw={side:checked(a.new,side+'-corrected-physical-row.npz',s) for side,s in PORT.items()}
    y=np.load(volume,allow_pickle=False);previous=np.load(oldrows,allow_pickle=False)
    nodes=y['nodes'];e0=len(nodes)-1;h=np.diff(nodes)
    if e0!=4119 or np.any(h<=0) or not np.array_equal(nodes,previous['nodes']):raise ValueError('different clock')
    basis=y['negativeResidual'];prior_body=previous['body'];result=basis.copy()
    if result.shape!=(4119,7,N,2) or np.any(previous['cut']):raise ValueError('incomplete physical body')
    report={}
    # True G1 and G2 act on the domain field. The two transposed port inputs
    # represent the original scaled metric and curvature functionals instead.
    # The independent unit columns keep all unknown intervals affine in the output.
    for j,di in enumerate(('sn','ns')):
        rr=y['referenceDensitySquares'][:,:,j]
        radial=np.sqrt(rr[:,0])+h*np.sqrt(rr[:,1])
        rnd=np.copy(y['coefficientMomentRadius'][:,:,j])
        trace=shift=mass=0.;oldportcheck=np.zeros_like(result[:,:,:,j])
        for side in ('south','north'):
            north=side=='north';remote=north==(di=='sn');sgn=1 if north else -1
            key=di+'_'+side[0];record=y[key];prior=previous[key]
            if remote:
                with np.load(raw[side],allow_pickle=False) as cap:
                    if not np.array_equal(cap['rootHeight'],record[:,0]):raise ValueError('changed true turning height')
                    p=cap['signedWeakPort'].copy()
                fee=PRICE[side]
            else:
                p=prior.copy();height=record[:,0]
                if np.count_nonzero(height)!=1 or height[355]<=0:raise ValueError('noncanonical incident mode')
                # The original saved incident port has a small binary64 cast fee;
                # use the reported norm of its stored center for the extra charge.
                fee=math.sqrt(.501)*height[355]*INCIDENT[side]+1.e-13*(1.+np.linalg.norm(p))
            if p.shape!=(N,) or not np.isfinite(p).all():raise ValueError('missing conormal')
            lo,hi=TURN[int(north)];t=lo if north else hi
            e=np.searchsorted(nodes,t,'right')-1
            if not nodes[e]<lo<=hi<nodes[e+1]:raise ValueError('root straddles an element endpoint')
            l,r,tt=map(Fraction,[nodes[e],nodes[e+1],t]);x=float(2*(tt-l)/(r-l)-1)
            phi,_=original_shapes([x],float(r-l));factor=phi[0,:,None]*np.sqrt(MASS)[None,:]
            weak=factor*p[None,:];old=factor*prior[None,:]
            result[e,:,:,j]+=weak;oldportcheck[e]+=old
            rnd[e]+=4e-13*np.linalg.norm(p)+3e-15*(np.max(abs(weak),axis=1)+np.max(abs(basis[e,:,:,j]),axis=1))
            radial[e]+=antiderivative_complement(tt,l,r)*np.linalg.norm(p)
            trace+=fee
            shift+=math.sqrt(hi-lo)*np.linalg.norm(p-sgn*record[:N,1])*UP+EPS
            mass+=np.linalg.norm(np.sqrt(G)*p)*UP+EPS
        # Reconstruct the previous published body before accepting the new centers.
        discrepancy=np.max(abs(basis[:,:,:,j]+oldportcheck-prior_body[:,:,:,j]))
        if discrepancy>3e-14*(1+np.max(abs(prior_body[:,:,:,j]))):raise ArithmeticError('old signed body orientation')
        lam=np.sqrt(1+9*np.arange(N,dtype=float)**2)
        edge=math.sqrt(np.sum(1.001/(lam*MASS)))*rnd[:,:2].sum()
        bubbles=math.sqrt(np.sum(1/MASS))*np.linalg.norm(.5*np.sqrt(h)*np.sum(rnd[:,2:]*np.sqrt(np.arange(3,12,2)),axis=1))
        volumeFee=(.000039290,.000015909)[j]
        zero=UP*np.linalg.norm(radial)+EPS
        allerror=UP*(edge+bubbles+trace+shift+volumeFee+zero)+EPS
        total=UP*(math.sqrt(rr.sum())+mass+trace+shift+volumeFee)+EPS
        report[di]=dict(independentScalarDual=total,radialComplement=zero,wholeScalarUncertainty=allerror,
                        bothPortUncertainties=UP*trace+EPS,rootShift=UP*shift+EPS,
                        P6Arithmetic=UP*(edge+bubbles)+EPS,volumeAndRootPads=volumeFee,
                        previousBodyDiscrepancy=discrepancy)
    a.out.mkdir(exist_ok=True,parents=True)
    if not np.isfinite(result).all():raise ArithmeticError('nonfinite body')
    np.save(a.out/'nodes.npy',nodes,allow_pickle=False);np.save(a.out/'two-body.npy',result,allow_pickle=False)
    if file_sha(a.out/'nodes.npy')!=MESH_SHA:raise ValueError('wrong canonical material mesh')
    manifest=dict(orientation=KIND,names=NAMES,files={n:file_sha(a.out/n) for n in ('nodes.npy','two-body.npy')},
                  physicalSource=report,ports='separate affine unit columns',normalBasis='positive Gauss and original gauges',
                  transposeBasis='physical scaled metric and frozen curvature',traceWeights='.501/sqrt(1+9*j*j)')
    (a.out/'two-meridians.json').write_text(json.dumps(manifest,sort_keys=True)+'\n')
    print('RESTRICTED_MATERIAL_SOURCES',json.dumps(manifest,sort_keys=True),flush=True)


class Meridians:
    def __init__(self,path,nodes):
        meta=json.loads((path/'two-meridians.json').read_text())
        for f,sha in meta['files'].items():
            if file_sha(path/f)!=sha:raise ValueError('modified RHS')
        self.data=np.load(path/'two-body.npy',allow_pickle=False,mmap_mode='r')
        if self.data.shape!=(4119,7,N,2) or not np.array_equal(nodes,np.load(path/'nodes.npy')):raise ValueError('wrong original mesh')
        self.names=meta['names'];self.kind=meta['orientation']
        if self.names!=NAMES or self.kind!=KIND:raise ValueError('unregistered physical orientation')
        self.k=self.cols=len(self.names);self.scale=np.ones(self.k);self.normal=np.array(self.kind)=='normal'
        self.cut=np.zeros((2,N,self.k));self.ports=np.zeros((2,self.k));self.body=self
        self.ports[:,4:6]=np.eye(2);self.ports[:,6:8]=np.eye(2)

    def __getitem__(self,key):
        i,j=key if isinstance(key,tuple) else (key,slice(None))
        z=np.zeros((7,N,self.k));z[:,:,:2]=self.data[i];z[:,:,2:4]=self.data[i]
        return z[j]



def contract(a):
    candidates=np.load(a.recovered/'values.npy',mmap_mode='r',allow_pickle=False)
    bubbles=np.load(a.recovered/'interiors.npy',mmap_mode='r',allow_pickle=False)
    info=json.loads((a.recovered/'part.json').read_text())
    for filename in ('values.npy','interiors.npy','parameters.npy'):
        if file_sha(a.recovered/filename)!=info['files'][filename]:raise ValueError('changed material solution')
    first,end=info['first'],info['end'];count=end-first
    if candidates.shape!=(count+1,N,len(NAMES)) or bubbles.shape!=(count,5,N,len(NAMES)):raise ValueError('incomplete continuous trial')
    src=Meridians(a.loads,np.load(a.loads/'nodes.npy'));total=np.zeros((2,len(NAMES)));ab=np.zeros_like(total)
    for k in range(0,count,24):
        t=min(k+24,count)
        values=np.concatenate((candidates[k:t,None],candidates[k+1:t+1,None],bubbles[k:t]),axis=1)
        f=src.data[first+k:first+t]
        total+=np.einsum('ejna,ejnb->ab',f,values,optimize=True)
        ab+=np.einsum('ejna,ejnb->ab',abs(f),abs(values),optimize=True)
    fees=2e-8*ab+1e-100
    np.savez_compressed(a.recovered/'two-scalar-actions.npz',first=first,end=end,row=total,arithmetic=fees,
                        names=NAMES,orientation=KIND,sourceSHA=file_sha(a.loads/'two-body.npy'))
    print('ORIGINAL_SCALAR_CROSS',first,end,total.tolist(),flush=True)


def both(a):
    parts=[np.load(p/'two-scalar-actions.npz',allow_pickle=False) for p in (a.south,a.north)]
    l,r=parts
    if not (l['first']==0 and l['end']==r['first'] and r['end']==4119
            and l['sourceSHA']==r['sourceSHA'] and list(l['names'])==list(r['names'])==NAMES):
        raise ValueError('incompatible full-meridian cross applications')
    total=l['row']+r['row'];rounding=UP*(l['arithmetic']+r['arithmetic']+3e-15*(abs(l['row'])+abs(r['row'])))+EPS
    model=json.loads((a.out/'summary.json').read_text())
    if model['names']!=NAMES or model['kind']!=KIND:raise ValueError('wrong calibrated interface')
    result=dict(names=NAMES,kind=KIND,scalarActions=total.tolist(),floatingAssembly=rounding.tolist(),
                adjointDiscrepancy=(total[:,:2]-total[:,2:4].T).tolist(),trialParameters=model['parameters'],
                physicalReferenceBorderResidual=model['borderResidual'],fieldH1Squared=model['fieldH1SquaredUpper'],
                sourceSHA=str(l['sourceSHA']),
                scope='Original unshifted BK trial applications with four separate border directions. Actual Jacobian, parameter, phase and both true source errors are separate.')
    if not np.isfinite(total).all():raise ValueError('nonfinite cross actions')
    (a.out/'two-source-reference-actions.json').write_text(json.dumps(result,sort_keys=True)+'\n')
    print('SIGNED_MATERIAL_TRIAL_ACTIONS',json.dumps(result,sort_keys=True),flush=True)

if __name__=='__main__':
    import sys
    if len(sys.argv)>1 and sys.argv[1]=='assemble':
        p=argparse.ArgumentParser();p.add_argument('command')
        for k in ('old','new','out'):p.add_argument(k,type=Path)
        assemble(p.parse_args())
    elif len(sys.argv)>1 and sys.argv[1] in ('contract','both'):
        p=argparse.ArgumentParser();p.add_argument('command')
        for k in (('recovered','loads') if sys.argv[1]=='contract' else ('south','north','out')):p.add_argument(k,type=Path)
        a=p.parse_args();{'contract':contract,'both':both}[a.command](a)
    else:
        import material_terminal_bk_physical_responses as solver
        solver.Loads=Meridians
        parser=argparse.ArgumentParser();sub=parser.add_subparsers(dest='command',required=True)
        for mode in ('forward','backward'):
            p=sub.add_parser(mode);p.add_argument('--side',choices=['north','south'],required=True)
            names=('input','bk','loads','out')+(('solution','forward') if mode=='backward' else ())
            for name in names:p.add_argument('--'+name,type=Path,required=True)
        for mode in ('merge','join'):
            p=sub.add_parser(mode)
            for name in ('south','north','out')+(('meeting',) if mode=='join' else ()):
                p.add_argument('--'+name,type=Path,required=True)
        args=parser.parse_args()
        {'forward':solver.forward,'backward':solver.backward,'join':solver.join,'merge':solver.merge}[args.command](args)
