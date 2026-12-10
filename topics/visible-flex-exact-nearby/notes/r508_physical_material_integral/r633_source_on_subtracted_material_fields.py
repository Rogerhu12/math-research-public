"""Apply the original scalar source directly to the four fields V=Y-QC."""
import argparse
import json
from pathlib import Path

import numpy as np

from r628_complete_original_source_tests import MASS, N, RHO, UP, WEIGHTS, arr, digest, field_actions, one, parts
from r633_distributed_original_source_actions import fields
from r633_signed_q_reference_primitives import QTRACE

D = np.longdouble
C = np.array([[6098764,-526766,1672,6],[-93810,1035693,2044,2623]],dtype=D)
NAMES = ['V1','V3','V0 distributed','V1 distributed']


def combined(y,q):
    return y.astype(D) - q[...,0,None].astype(D)*C[0] - q[...,1,None].astype(D)*C[1]


def form_error(y,q,h,w):
    # All input dyadics are exact. Only the two products and subtractions round.
    a = (D('2e-18')*(abs(y)+abs(q[...,0,None])*abs(C[0])+abs(q[...,1,None])*abs(C[1]))
         + D('1e-100'))*UP
    v=np.zeros_like(a)
    v[0]=(a[0]+a[1])/2
    v[1]=v[0]
    dr=(a[0]+a[1])**2/h
    for k in range(2,7):
        part=a[k]/(2*k-1)
        v[k]+=part
        v[k-2]+=part
        dr+=4*a[k]**2/(h*(2*k-1))
    val=h*np.sum(v*v/np.arange(1,14,2,dtype=D)[:,None,None],axis=0)
    return np.sum(MASS[:,None]*(w[0]*dr+(w[2]+w[1]*N[:,None]**2)*val),axis=0)*UP


def run(root,out):
    if np.finfo(D).nmant<63:
        raise ArithmeticError('extended precision required')
    err2=np.zeros(4,dtype=D)
    start=0
    def load(base,nodes):
        nonlocal start
        ytrace,_,ycell=fields(base,nodes)
        qraw=arr(one(base/'waves'/'trace','values.npy'),QTRACE)
        if qraw.shape[:2]!=(4120,355):raise ValueError('incorrect original q nodes')
        qtr=qraw[:,:,[1,3]]
        qt=parts((p for p in (base/'waves'/'interior').rglob('summary.json') if p.with_name('interiors.npy').exists()),'interiorSha256',8)
        rk=one(base/'rank','retained-cell-squares.npz')
        if digest(rk)!=WEIGHTS:raise ValueError('different reference source weights')
        with np.load(rk) as f:
            if not np.array_equal(nodes,f['nodes']) or not np.array_equal(RHO,f['reserve']):
                raise ValueError('different original reserve')
            w=(f['principal'].astype(D)/34+D(RHO[0]))*UP
        tr=combined(ytrace,qtr)
        def cell(i):
            nonlocal start
            if i!=start:raise ValueError('field source quadrature changed order')
            start+=1
            b,= [v[i-l] for l,r,v in qt if l<=i<r]
            q=np.concatenate((qtr[i:i+2],b[:,:,[1,3]])).astype(D)
            y=ycell(i).astype(D)
            v=combined(y,q)
            if not np.array_equal(v[:2],tr[i:i+2]):
                raise ValueError('discontinuous rounded endpoint')
            err2[:]+=form_error(y,q,D(nodes[i+1])-D(nodes[i]),w[i])
            return v
        return tr,np.zeros((2,4)),cell
    ids,nodes,s,ar,energy,hi,lo,ports,center,rounding,budgets=field_actions(root,NAMES,load)
    if start!=4119 or len(ids)!=512 or len(budgets)!=2:
        raise ValueError('incomplete original signed source')
    ordinary=np.minimum(*[np.asarray(v['halfWidth'],dtype=D) for v in budgets])*UP
    pulse=D('3.479143e-6')*D('1.503783e-9')*np.asarray(budgets[0]['wholeWeighted'],dtype=D)*UP
    rounding_field=D('7.082200e-14')*np.sqrt(err2)*UP+D('1e-95')
    rad=(ordinary+pulse+rounding_field)*UP+D('1e-94')
    out.mkdir(parents=True,exist_ok=True)
    p=out/'four-original-correlated-source-actions.json'
    data=dict(fields=NAMES,coefficientMatrix=C.astype(int).tolist(),sourceCells=len(ids),
              center=center.tolist(),radius=np.nextafter(rad.astype(float),np.inf).tolist(),
              ordinary=ordinary.astype(float).tolist(),pulse=pulse.astype(float).tolist(),
              fieldArithmetic=rounding_field.astype(float).tolist(),budgets=budgets,
              sourceWeight=float(RHO[0]),scope='The four actual scalar tests Y-QC of the same complete source.')
    p.write_text(json.dumps(data,sort_keys=True,allow_nan=False,default=float)+'\n')
    print('CORRELATED_ORIGINAL_MATERIAL_ACTIONS',json.dumps({k:data[k] for k in
          ('center','radius','pulse','fieldArithmetic')},sort_keys=True),digest(p),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('root',type=Path);p.add_argument('out',type=Path)
    a=p.parse_args()
    run(a.root,a.out)
