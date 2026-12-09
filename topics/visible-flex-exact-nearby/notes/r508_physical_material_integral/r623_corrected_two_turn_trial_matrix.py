"""Change the two actual local turning trials in the trial matrix and the material residuals."""
import argparse
import json
from pathlib import Path
import numpy as np

from r623_native_reference_material_defects import (EXTRA,MASS,MODE,NORMS,RAYS,SOURCES,TURN_SHA,
    WEIGHTS,digest,only)

LD=np.longdouble
UP=LD('1.0000005')
SMALL=LD('1e-100')
NATIVE='c9ccb179ce57cba118b7f2d6366263566b3d8eeb2db3abb4979daab6f42978bb'
NEGATIVE='9bc9004f43bea2ee75404746de8c0fcbf484cdf04a841c96344e429dc1ec6276'
L2_TO_Z=LD('.061151')


def pos(x):
    return np.asarray(np.asarray(x,dtype=LD)*UP+SMALL,dtype=float).tolist()


def shared_row(nodes,w,e,m,r):
    h=np.diff(nodes).astype(LD)
    ng=3*np.arange(355,dtype=LD)
    tw=(h[:,None]/56)*MASS[None]*(w[:,2,None]+w[:,1,None]*ng[None,:]**2)
    fw=np.stack((tw[e-1]+tw[e],tw[e]+tw[e+1]))
    n=np.sum((abs(m[:2])+r[:2])**2/fw)
    b=np.sum((abs(m[2:])+r[2:])**2*h[e]*np.arange(3,12,2)[:,None]/(4*w[e,0]*MASS[None]))
    return (n+b)*UP+SMALL


def run(base,out):
    path=only(base,'native-reference-and-pressure-defects.json',NATIVE)
    native=json.loads(path.read_text())
    aux=only(base,'native-reference-defect-squares.npz',native['memberSHA'])
    with np.load(aux,allow_pickle=False) as f:
        nodes=f['nodes']; ex=f['fieldComponentSquared'].astype(LD)
        if not np.array_equal(NORMS,f['normalizedRays']):raise ValueError('changed rays')
    with np.load(only(base,'installed-weights.npz',WEIGHTS),allow_pickle=False) as f:
        principal=f['principal']
        if not np.array_equal(f['nodes'],nodes):raise ValueError('mismatched material nodes')
    with np.load(only(base,'extra-physical-principal-weights.npz',EXTRA),allow_pickle=False) as f:
        keys=f['key'].tolist();extra=f['extra']
        if not np.array_equal(f['nodes'],nodes):raise ValueError('mismatched additional principal')
    nominal=json.loads(only(base,'two-meridians.json').read_text())
    if nominal['files']['two-body.npy']!=SOURCES:raise ValueError('different source')
    src=np.load(only(base,'two-negative-material-loads.npz',NEGATIVE),allow_pickle=False)
    if not np.array_equal(src['nodes'],nodes):raise ValueError('mismatched negative source')
    if ex.shape!=(4119,3,4):raise ValueError('incomplete literal material fields')
    # Source in ordinary physical H1 dual, including both full true pressures
    # and their shift to the fixed representative latitudes. The componentwise
    # coefficient and pad integrals are read separately below.
    sf=nominal['physicalSource']
    port=np.array([np.asarray([sf[d]['bothPortUncertainties'],sf[d]['rootShift']],dtype=LD)
                   for d in ('sn','ns')]).T@abs(RAYS.T)
    eta=abs(RAYS)@np.array([9.395519e-12,6.939823e-12],dtype=LD)
    kappa=abs(RAYS)@np.array([3.348250e-14,2.021529e-14],dtype=LD)
    qcenter=np.zeros((2,2),dtype=LD);qfee=np.zeros((2,2),dtype=LD)
    leaves=[];p6={};geom={};zz={};rz={};trace={};h1={}
    for rho in (4.79154174e-10,2.43e-10):
        p6[str(rho)]=np.zeros(2,dtype=LD);geom[str(rho)]=np.zeros(2,dtype=LD)
    for side,idx in [('south',0),('north',1)]:
        item=only(base,side+'-continuous-turn-residuals.npz',TURN_SHA[idx])
        with np.load(item,allow_pickle=False) as f:
            e=int(f['element']);dh=LD(nodes[e+1])-LD(nodes[e])
            if e!=(1216,3159)[idx]:raise ValueError('different turning element')
            # Existing component and coefficient-change squares are authenticated,
            # with component order (v,t,angle) and (radial,angular,value).
            en=abs(RAYS)@np.sqrt(f['fieldSquares'].astype(LD))
            cb=abs(RAYS)@f['coefficientTransfer'].astype(LD)
            m=np.einsum('sjk,wk->wsj',f['weakMomentChange'].astype(LD),RAYS)
            er=np.einsum('sjk,wk->wsj',f['weakMomentArithmetic'].astype(LD),abs(RAYS))
        row=next(v for v in native['singularTrialPairing'] if v['element']==e)
        b,p,atom=np.asarray(row['center'],dtype=LD)
        br,pr,ar=np.asarray(row['radius'],dtype=LD)
        cent=b[:2,:2]+b[:2,2:].T+p[:2,:2]-atom[:2,:2]-atom[:2,:2].T
        arith=br[:2,:2]+br[:2,2:].T+pr[:2,:2]+ar[:2,:2]+ar[:2,:2].T
        # z_i tests X_j in the first term and z_j tests the transpose Y_i
        # in the second. The root-supported corrector has identically zero
        # height at either outer cut and at the original amplitude node.
        nx=np.sqrt(ex[e, [1,2,0],:]).T
        zrad=en[:,[1,2,0]]
        trueForm=cb@nx[:2].T+(cb@nx[2:].T).T+cb@zrad.T
        param=np.sqrt(dh)*(np.outer(1.934145*en[:,1]+188.511490*en[:,0],eta)+
                           np.outer(66.00001*en[:,0],kappa))
        g,R=np.sqrt(src['referenceDensitySquares'][e]).astype(LD)
        nominalZ=(g+L2_TO_Z*dh*R)@abs(RAYS.T)
        geomN=(np.sqrt(src['physicalCoefficientSquares'][e])+np.sqrt(src['rootPadSquares'][e])).astype(LD)
        localForcing=np.outer(en[:,1],nominalZ)+zrad@geomN@abs(RAYS.T)
        # For this one root the whole-column published port bound, repeated on
        # the root correction under test, is always a valid upper bound.
        boundary=np.outer(np.sqrt(np.sum(en*en,axis=1)),port[0])+np.outer(en[:,1],port[1])
        fees=arith+trueForm+param+localForcing+localForcing.T+boundary+boundary.T
        fees+=LD('2e-12')*(abs(b[:2,:2])+abs(b[:2,2:].T)+abs(p[:2,:2])+
                             abs(atom[:2,:2])+abs(atom[:2,:2].T))
        qcenter+=cent;qfee+=fees*UP+SMALL
        zz[side]=pos(cb[:,0]+1062*L2_TO_Z*dh*cb[:,1]+L2_TO_Z*dh*cb[:,2])
        rz[side]=pos(cb[:,0]+min(1,1062*L2_TO_Z*dh)*cb[:,1]+L2_TO_Z*dh*cb[:,2])
        trace[side]=pos(boundary);h1[side]=pos(en)
        for rho in (4.79154174e-10,2.43e-10):
            for i,k in enumerate((4,9)):
                key='%g:%g:%d:%g:%g'%(rho,2.1e-6,k,.90,.065)
                w=(principal/(2*(1+1/.90))+rho)*(1-2e-12)
                w[:,:2]+=.25*extra[keys.index(key)]*.99999999
                w=w.astype(LD)*(1-1e-10)
                p6[str(rho)][i]+=shared_row(nodes,w,e,m[i],er[i])
                geom[str(rho)][i]+=np.sum(cb[i]*cb[i]/w[e])
        leaves.append(dict(side=side,center=np.array(cent,dtype=float).tolist(),arithmetic=pos(arith),
                           modelChange=pos(trueForm),parameters=pos(param),smooth=pos(localForcing),
                           capAndMovingRoot=pos(boundary)))
    scales=np.sqrt(np.outer(NORMS[:2],NORMS[:2]))
    qlo=np.array((qcenter-qfee*UP-SMALL)/scales,dtype=float)
    qhi=np.array((qcenter+qfee*UP+SMALL)/scales,dtype=float)
    qlo=np.nextafter(qlo,-np.inf);qhi=np.nextafter(qhi,np.inf)
    old=np.array([['.00017447153110','.00022704743343'],['-.00213134912913','-.00080491385500']],dtype=LD)
    actual=np.column_stack((np.nextafter(np.array(old[:,0]+qlo.diagonal()-1e-19,dtype=float),-np.inf),
                            np.nextafter(np.array(old[:,1]+qhi.diagonal()+1e-19,dtype=float),np.inf)))
    if not np.all(np.isfinite(actual)):raise ArithmeticError('nonfinite trial change')
    price={}
    for tag in p6:
        price[tag]=dict(correctorRetainedReferenceSquared=pos(p6[tag]/NORMS[:2]),
                         correctorRetainedPhysicalDifferenceSquared=pos(geom[tag]/NORMS[:2]))
    doc=dict(normalizedChangeLower=qlo.tolist(),normalizedChangeUpper=qhi.tolist(),
             normalizedNewTrialRayDiagonals=actual.tolist(),leafPrices=leaves,
             correctionRetained=price,zeroDerivativeTransfer=zz,zeroH1Transfer=rz,
             fullCropEnergyNorms=h1,source=NATIVE,
             scope='Actual change in the same trial matrix, signed in the nonorthogonal ray basis. The inverse reaction on the remaining two updated residuals is separate.')
    out.mkdir(exist_ok=True,parents=True);path=out/'two-corrected-material-trial-directions.json'
    path.write_text(json.dumps(doc,sort_keys=True,allow_nan=False)+'\n')
    print('CORRECTED_MATERIAL_TRIAL',digest(path),json.dumps(doc,sort_keys=True),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('base',type=Path);p.add_argument('out',type=Path)
    run(**vars(p.parse_args()))
