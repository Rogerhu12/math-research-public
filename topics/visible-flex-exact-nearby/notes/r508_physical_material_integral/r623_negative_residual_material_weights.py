"""Price the true negative-band coefficient part of both residual loads in the installed material weights."""
import argparse
import json
import math
from pathlib import Path
import numpy as np
from r607_negative_wave_trials import NORTH,SOUTH
from r607_south_physical_dtn import CollarBank,digest
from r623_actual_body_transfer import compression
from r623_adaptive_cap_wave import BANK_SHA
from r623_correlated_material_tests import DIRECTIONS,HZ,M,SMALL,UP,energies,mode_bounds,rows
from r623_material_gram_dual_residual import geometry,one
from r623_negative_material_loads import checked_packets
from r623_typed_material_pairings import rates

WEIGHTS='3b722cd74c8817af821c1a154a2fd195e2625374f7814d920f07c919e7a15231'
# D times radial, S times angular, S times radial, G times angular, V times height.
COEF=np.array([0,1,1,2,3])
STATE=np.array([1,2,1,2,0])
RHO=(4.79154174e-10,2.43e-10)
EPS=2e-14

def t_rate(l,r,A,B,delta,err):
    j=A.searchsorted(l,'right')-1;k=B.searchsorted(r,'left')+1
    if not 0<=j<k<=len(A):raise ValueError(('missing rate',l,r))
    dt=np.maximum(0.,np.minimum(r,B[j:k])-np.maximum(l,A[j:k]))
    rate=delta[j:k]+err
    return np.max(rate,axis=0)**2*UP+SMALL,(dt@(rate*rate))*UP+SMALL

def measure(side,fields,packets,weight,bank_root,clock,tape,roots,groups,out):
    doc,nodes,end,inside=rows(fields)
    if doc['side']!=side or digest(weight)!=WEIGHTS:raise ValueError('different meridian field or weights')
    with np.load(weight,allow_pickle=False) as w:
        weights=w['principal'][doc['first']:doc['end']]
        if not np.array_equal(w['nodes'][doc['first']:doc['end']+1],nodes):raise ValueError('different local physical meridian')
    if np.min(weights)<0 or len(weights)!=len(nodes)-1:raise ValueError('invalid comparison form')
    A,B,old=geometry(tape,clock,roots);delta=rates(A,B,old,tape,groups)
    bank=CollarBank(bank_root,SOUTH[1],NORTH[0])
    if len(bank.rows)!=3930 or set(bank.files.values())!=set(BANK_SHA):raise ValueError('different cubic model')
    er=np.array([compression(row[0])[0] for row in bank.rows])
    L=max(SOUTH[1],nodes[0]);R=min(NORTH[0],nodes[-1])
    ne=len(weights);nw=len(DIRECTIONS)
    high=np.zeros((ne,2,5));low=np.zeros((ne,4,nw,5))
    for i,(a,b) in enumerate(zip(nodes,nodes[1:])):
        l,r=max(a,L),min(b,R)
        if l>=r:continue
        j=max(0,bank.starts.searchsorted(l,'right')-1)
        k=bank.starts.searchsorted(r,'left')
        if k<=j:raise ValueError('empty coefficient interval')
        mx,integ=t_rate(l,r,A,B,delta,er[j:k].max(axis=0));h=b-a
        raw=np.concatenate((end[i:i+2],inside[i]),axis=0)
        normal,adjoint=raw[:,:,:2],raw[:,:,2:4]
        for ori,(coeff,amp) in enumerate(((normal,abs(normal)),(adjoint,abs(adjoint)),
                (normal-adjoint,abs(normal)+abs(adjoint)),((normal+adjoint)/2,(abs(normal)+abs(adjoint))/2))):
            v=coeff@DIRECTIONS.T;am=amp@abs(DIRECTIONS.T)
            ev=6e-12*np.sum(am,axis=0)*M[:,None]+SMALL
            eroot=np.stack((np.linalg.norm(ev,axis=0),2*np.linalg.norm(ev,axis=0)/h,np.linalg.norm(HZ[:,None]*ev,axis=0)))*UP+SMALL
            E=(np.sqrt(energies(v,h)[[2,0,1]])+np.sqrt(h)*eroot)**2*UP+SMALL
            uv,ut=mode_bounds(v,h)
            sup=(np.stack((np.linalg.norm(M[:,None]*uv,axis=0),np.linalg.norm(M[:,None]*ut,axis=0),np.linalg.norm((M*HZ)[:,None]*uv,axis=0)))*UP+eroot)**2*UP+SMALL
            low[i,ori]=np.minimum(mx[COEF,None]*E[STATE],integ[COEF,None]*sup[STATE]).T*UP+SMALL
    counts=[]
    for di,name in enumerate(('south-to-north','north-to-south')):
        events=[]
        for meta,path in checked_packets(packets,name,False):
            with np.load(path,allow_pickle=False) as z:rr=z['rows']
            if meta['cells']!=len(rr):raise ValueError('partial original packet')
            events.extend(np.asarray(rr[:,[0,1,2,3,11,13,15]],float))
        events=np.asarray(sorted(events,key=lambda z:z[1]))
        if min(events[:,3])<=0 or np.max(abs(events[:-1,2]-events[1:,1]))>2*EPS:
            raise ValueError('noncontiguous physical polynomial steps')
        use=0
        for it,left,right,full,v,p,az in events:
            a=max(left-EPS,L);b=min(right+EPS,R)
            if b<=a:continue
            use+=1
            i0=max(0,nodes.searchsorted(a,'right')-1);i1=min(ne,nodes.searchsorted(b,'left'))
            for i in range(i0,i1):
                l=max(a,nodes[i]);r=min(b,nodes[i+1])
                if l>=r:continue
                mx,integ=t_rate(l,r,A,B,delta,er[int(it)])
                # Exact represented step RMS and Legendre evaluation for
                # degree seven give two independent costs on this intersection.
                high[i,di]+=np.minimum(full*mx[COEF],64*integ[COEF])*np.array([v,p,az])[STATE]**2*UP+SMALL
        counts.append(use)
    high=np.sqrt(high)*UP+SMALL;low=np.sqrt(low)*UP+SMALL
    # In the self-adjoint dilation the difference channel loses both
    # incident waves exactly. The sum channel uses the actual mean (X+Y)/2.
    hh=np.einsum('edp,wd->ewp',high,abs(DIRECTIONS))
    rhs=low.copy();rhs[:,0]+=hh;rhs[:,1]+=hh
    rhs[:,2]/=np.sqrt(2.);rhs[:,3]=(rhs[:,3]+hh)*np.sqrt(2.)
    rhs*=UP
    slots=np.stack((rhs[:,:,:,0]+rhs[:,:,:,1],rhs[:,:,:,2]+rhs[:,:,:,3],rhs[:,:,:,4]),axis=-1)*UP+SMALL
    answers=[]
    for rho in RHO:
        support=(weights/34+rho)*(1-2e-12)
        cost=slots**2/support[:,None,None,:]*UP+SMALL
        answers.append(dict(rho=rho,total=np.sum(cost,axis=(0,3)).tolist(),bySlot=np.sum(cost,axis=0).tolist(),
                 largestCells=(doc['first']+np.argsort(cost.sum(axis=3),axis=0)[-8:][::-1]).tolist()))
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/(side+'-negative-weak-source-energy.npz'),nodes=nodes,directions=DIRECTIONS,high=high,low=low,slotSquared=slots**2*UP+SMALL,principal=weights)
    f=out/(side+'-negative-weak-source-energy.json')
    f.write_text(json.dumps(dict(side=side,first=doc['first'],end=doc['end'],rays=DIRECTIONS.tolist(),channels=["normal","transpose","orthogonalDifference","orthogonalSum"],weights=answers,steps=counts),sort_keys=True)+'\n')
    print('NEGATIVE_WEAK_SOURCE_ENERGY',side,digest(f),counts,json.dumps([v['total'] for v in answers]),flush=True)

def join(root,out):
    halves=[json.loads(one(root,s+'-negative-weak-source-energy.json').read_text()) for s in ('south','north')]
    if halves[0]['first']!=0 or halves[0]['end']!=halves[1]['first'] or halves[1]['end']!=4119 or halves[0]['channels']!=halves[1]['channels']:
        raise ValueError('incompatible two meridian files')
    n2=np.sum(DIRECTIONS**2,axis=1)
    answer=[]
    for i,rho in enumerate(RHO):
        if any(v['weights'][i]['rho']!=rho or not np.array_equal(v['rays'],DIRECTIONS) for v in halves):raise ValueError('incorrect installed weights')
        a,b=[v['weights'][i] for v in halves]
        z=(np.asarray(a['total'])+np.asarray(b['total']))*UP+SMALL
        answer.append(dict(rho=rho,normalizedSquared=(z/n2[None,:]*UP+SMALL).tolist(),absoluteSquared=z.tolist(),
            slotSquared=((np.asarray(a['bySlot'])+np.asarray(b['bySlot']))*UP+SMALL).tolist()))
    doc=dict(rays=DIRECTIONS.tolist(),channels=halves[0]['channels'],answers=answer,
        scope='True coefficient change plus cubic compression on the fixed signed negative L-to-R interval. Polar graphs, exterior fields, true-root pads, physical parameters, signed reference defects and continuous radial complements are separate.')
    out.mkdir(parents=True,exist_ok=True);f=out/'combined-negative-weak-source-energy.json'
    f.write_text(json.dumps(doc,sort_keys=True)+'\n')
    print('BOTH_NEGATIVE_WEAK_SOURCE_ENERGIES',digest(f),json.dumps(doc,sort_keys=True),flush=True)

if __name__=='__main__':
    import sys
    if sys.argv[1]=='join':join(Path(sys.argv[2]),Path(sys.argv[3]));sys.exit(0)
    p=argparse.ArgumentParser();p.add_argument('side',choices=['north','south'])
    for name in ('fields','packets','weight','bank_root','clock','tape','roots','groups','out'):p.add_argument(name,type=Path)
    measure(**vars(p.parse_args()))
