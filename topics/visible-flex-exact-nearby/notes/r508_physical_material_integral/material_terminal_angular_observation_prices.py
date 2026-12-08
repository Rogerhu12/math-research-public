"""Certify eight point and scalar observations with the eight new signed transposes."""
import argparse
import json
from pathlib import Path

import numpy as np

from material_terminal_angular_observation_adjoints import DIVISORS, MEET, NAMES, targets
from material_terminal_original_phase_gate import rows
from material_terminal_phase_pair_costs import OLD, POST, verified
from material_terminal_phase_row import digest, only
from material_two_turn_meridian_center import NODE_SHA

UP=1+3e-9
MU=4.79154174e-10
G=2.27989e-13
ORD=1.105e-17+1.349704e-8*3.99031e-10
C=2.241009e-20
XI=1.349704e-8


def checked(folder,name,sha):
    path=folder/name
    if digest(path)!=sha:
        raise ValueError(('different signed field',name))
    return np.load(path,mmap_mode='r',allow_pickle=False)


def solution(folder):
    p=only(folder,'summary.json')
    r=json.loads(p.read_text())
    if r['mesh']!=NODE_SHA or r['meet']!=MEET:
        raise ValueError('different material clock')
    return r,checked(p.parent,'values.npy',r['files']['values.npy']),checked(p.parent,'parameters.npy',r['files']['parameters.npy'])


def trial(root,obs,ports):
    _,v,b=solution(root/'old')
    _,w,d=solution(root/'increment')
    f=verified(root/'pulse','trace-pair.npy','eebeeaf75aeffc0d706b446adbc1dd158ac80c5b6ef31728b52e290216cb6f71')
    p=np.load(f,mmap_mode='r')[MEET,:,1:2]
    tp=np.array(json.loads(f.with_name('two-sided.json').read_text())['directPhysicalCoordinates'])[:,None]
    def value(y,z):
        return obs.T@y+ports.T@z,4e-13*(abs(obs).T@abs(y)+abs(ports).T@abs(z))+1e-140
    v0,r0=value(v[MEET,:,3:],b[:,3:])
    v1,r1=value(w[MEET],d)
    vp,rp=value(p,tp)
    vm,rm=value(v[MEET,:,:2],b[:,:2])
    mean=(abs(vm)+rm)@np.array([3.358096e-11,1.002192e-11])
    # Both signed solutions use the five-control span. The zero-height polar
    # lift lies outside this interior point and has zero scalar coordinates.
    x=np.max(abs(v0+v1)+r0+r1+4e-15*(abs(v0)+abs(v1)),axis=1)
    x[0]+=7.223e-20
    return (x+XI*((abs(vp)+rp)[:,0]+mean))*UP


def run(root,out):
    info,vs,params=solution(root/'observation')
    if info['names']!=NAMES or info['kind']!=['transpose']*8:
        raise ValueError('wrong observation rows')
    obs,ports=targets()
    p=only(root/'observation','summary.json').parent
    nodes=checked(p,'nodes.npy',NODE_SHA);h=np.diff(nodes)
    j=np.arange(355);m=np.where(j,.5,1.);omega=np.sqrt(1+9*j*j)
    with np.load(verified(root,'installed-weights.npz','3b722cd74c8817af821c1a154a2fd195e2625374f7814d920f07c919e7a15231')) as f:
        if not np.array_equal(f['nodes'],nodes): raise ValueError('different installed cells')
        W=(f['principal']/34+MU)*(1-2e-14)
    mer=verified(root,'energies.bin','68ea1b5d3d0b2afe0563ef2177f71d1d58f509f12a0ddc684b0fde71d3b6d868')
    geo=np.fromfile(mer,offset=8,dtype='<f8').reshape(-1,12)
    if not np.array_equal(geo[:,0],nodes[:-1]) or not np.array_equal(geo[:,1],nodes[1:]):
        raise ValueError('unmatched signed bank')
    E=np.zeros((4119,3,8)); edges=np.zeros((4120,355,8)); rad=np.zeros_like(edges); bub=np.zeros((4119,8))
    for idx,(side,i,k) in enumerate([('south',0,MEET),('north',MEET,4119)]):
        path=only(root/side,'part.json')
        part=json.loads(path.read_text())
        if info['parts'][idx]!=part:raise ValueError('unmatched half')
        with checked(path.parent,'weak-actions.npz',part['files']['weak-actions.npz']) as f:
            E[i:k]=f['energy'];bub[i:k]=f['bubble'];edges[i:k+1]+=f['endpoints']
            rad[i:k+1]+=5e-14*(f['endpointSum']+abs(f['endpoints']))+1e-148
    tr=np.sqrt(np.sum((m*omega)[None,:,None]*vs[[0,-1]]**2,axis=1))*UP
    R=np.sqrt(E)*UP;H=np.sqrt(E.sum(axis=(0,1)))*UP;Haug=np.hypot(H,np.linalg.norm(params,axis=0))*UP
    # The two real translated evaluations were rounded to dyadic rows once.
    delta=2e-15*np.sqrt(np.sum(obs**2/(m*omega)[:,None],axis=0))*1.00001
    delta[:6]=0
    scale=(np.r_[h,0]+np.r_[0,h])[:,None]*m*omega**2/56
    ref=np.sqrt(np.sum((abs(edges)+rad)**2/scale[:,:,None],axis=(0,1))+bub.sum(axis=0))*UP
    ref+=3e-11*(H+np.sum(abs(params),axis=0))+delta
    regular=ref+2.253431e-10*Haug+1.000001*(.000090*tr[0]+.000017*tr[1])
    Z=np.zeros((4119,8));pd=np.zeros((4119,4));done=np.zeros(4119,bool)
    for fz in (root/'zero').rglob('eight-radial-complements.npz'):
        with np.load(fz) as f:
            a,b=int(f['first']),int(f['end'])
            if np.any(done[a:b]) or list(f['names'])!=NAMES or f['derivativeSquared'].shape!=(b-a,355,8):
                raise ValueError('overlapping or different radial experiments')
            Z[a:b]=np.sqrt(f['derivativeSquared'].sum(axis=1))*UP;pd[a:b]=f['parameterError'];done[a:b]=True
    if not np.all(done) or np.min(pd)<0 or np.min(W)<MU*(1-4e-14):raise ValueError('incomplete positive weights')
    weighted=[]; ordinary=[]; complementary=[]; border=[]
    for name,key in [('new.ndjson',OLD),('posterior.ndjson',POST)]:
        change=rows(root,name,key,nodes)
        d,s,g,v=((geo[:,8:]+change[:,:4])*UP+1e-140).T
        coef=np.stack((d[:,None]*R[:,0]+s[:,None]*R[:,1],s[:,None]*R[:,0]+g[:,None]*R[:,1],v[:,None]*R[:,2]),axis=1)*UP
        weighted.append(np.sqrt(np.sum(coef**2/W[:,:,None],axis=(0,1)))*UP)
        ordinary.append(np.sqrt(np.sum(coef**2,axis=(0,1)))*UP)
        geom=coef[:,0]+h[:,None]*(1062*coef[:,1]+coef[:,2])/11
        complementary.append(np.sqrt(np.sum((Z+geom)**2,axis=0))*UP+1.533*2.253431e-10*Haug)
        fd,fv,kl,kh=(pd*UP).T;rt=np.sqrt(h)[:,None]*UP
        ep=np.sum(rt*((fd+change[:,4])[:,None]*R[:,0]+(fv+change[:,5])[:,None]*R[:,2]),axis=0)*UP
        kp=np.sum(rt*(kl[:,None]*R[:,2]+kh[:,None]*np.minimum(R[:,2],R[:,1]/291)),axis=0)*UP
        border.append([ep+8e-6*tr[1]+(1.6e-7+3e-11)*H,kp+3e-11*H])
    w=np.max(weighted,axis=0)+regular/np.sqrt(MU)
    ordinary=np.max(ordinary,axis=0)+regular
    z=np.max(complementary,axis=0)
    gamma=np.hypot(w,np.sqrt(306/.0998)*z)*UP
    B=(np.max(border,axis=0)+abs(np.array(info['borderResidual'])))*UP
    base=trial(root,obs,ports)
    NW=1.742861e-13+XI*3.479143e-6
    test_weight=np.sqrt(np.sum(E*(W*(1+1e-8))[:,:,None],axis=(0,1)))*UP
    direct=np.minimum(ORD*H,NW*test_weight)+C*np.linalg.norm(params,axis=0)
    cost=(direct+G*gamma+4094536292*C*(2.533*ordinary+z))*UP
    # The original and new parameter adjoints bound the two components of
    # B^-1 r. Their own explicitly returned trial coordinates are added last.
    eta=((ORD+C)*532.702421 + G*123.475515 + 4094536292*C*(2.533*.004485442+.000421891))*UP
    metric=frozen=2.75817e-8+1.66906e-13
    for _ in range(20):
        metric=min(metric,(eta+2.394974e-6*frozen)/.99489962*UP)
        if B[1,0]<1:
            frozen=min(frozen,(cost[0]+B[0,0]*metric)/(1-B[1,0])*UP)
    selected=(base+cost+B[0]*metric+B[1]*frozen)*np.asarray(DIVISORS)*UP
    selected[0]=min(selected[0],(base[0]+frozen)*UP)
    selected+=delta*1.66906e-13*np.asarray(DIVISORS)*UP
    report=dict(names=NAMES,divisors=DIVISORS,ordinary=ordinary.tolist(),radialDerivative=z.tolist(),
             common=gamma.tolist(),scalarDefects=B.tolist(),trial=(base*np.asarray(DIVISORS)).tolist(),
             scaledMetricResidual=metric,frozenResidual=frozen,completeObservations=selected.tolist())
    if not np.all(np.isfinite(selected)):
        raise ValueError('invalid observation estimates')
    out.mkdir(exist_ok=True,parents=True)
    (out/'actual-angular-observations.json').write_text(json.dumps(report)+'\n')
    print('ACTUAL_MERIDIAN_ADJOINT_OBSERVATIONS',json.dumps(report),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('root',type=Path);p.add_argument('out',type=Path)
    args=p.parse_args();run(args.root,args.out)
