"""Read the two original passive turning columns in their native weak rows and signed pivot corners."""
import argparse
import ctypes
from fractions import Fraction as Q
import json
import math
from pathlib import Path
import numpy as np
from material_terminal_matched_source_merge import conditional
from material_terminal_merge_backward import inertia
from r607_south_physical_dtn import CollarBank,digest
from r623_adaptive_cap_wave import BANK_SHA
from r623_adaptive_reference_residual import Synthesis
from r623_native_reference_material_defects import (MASS,MODE,NORMS,RAYS,TURN_SHA,WEIGHTS,EXTRA,
    bank_slice,correction,dual_polynomials,gauss,ld,momnorm,native_coeff,only,tenor,vnorm,weak_densities)
from r623_ordered_turn_material_reactions import basis
from r623_physical_correction_and_passive_differences import ORDER,interval,qform,upper
from r623_two_material_responses import TURN

LD=np.longdouble
UP=LD('1.0000005')
TINY=LD('1e-100')

def terminal_form(base,doc):
    # Rebuild the former six active coordinates so the new principal margin
    # is charged before eliminating the two original exceptional witnesses.
    from material_terminal_matched_source_merge import conditional,physical_budgets
    from material_terminal_merge_backward import inertia
    ends=[]
    for k,s in enumerate((-1,1)):
        p=only(base/('terminal'+str(s)),'ordered-terminal-'+str(s)+'.json',doc['emittance'][k])
        ends.append(json.loads(p.read_text()))
    L,H=[[[Q(x) for x in row] for row in d['matrix']] for d in ends]
    if [d['negative'] for d in ends]!=[50588,50585]:raise ArithmeticError('different physical inertia')
    li=[0,1,14,15,3,5]+list(range(10,14))+[None]*4
    ui=[0,1,6,7,None,None]+[None]*4+list(range(2,6));sign=[1,1,-1,-1,0,0]+[0]*4+[-1]*4
    A=[[Q(0) for _ in li] for _ in li]
    for i,(l,u) in enumerate(zip(li,ui)):
        for j,(m,n) in enumerate(zip(li,ui)):
            if l is not None and m is not None:A[i][j]+=L[l][m]
            if u is not None and n is not None:A[i][j]-=sign[i]*sign[j]*H[u][n]
        if l is not None:A[i][i]-=Q(float(ends[0]['portCharges'][l]))
        if u is not None:A[i][i]-=Q(float(ends[1]['portCharges'][u]))
    for i,b in enumerate(physical_budgets()):A[i][i]-=2*b
    for i,wi in enumerate((1,3),4):
        A[i][i]-=Q('1e-10')+Q('1e-16')
        for j,wj in enumerate((1,3),4):A[i][j]-=Q(6,35)*Q(float(ends[0]['gram'][wi][wj]))
    e11=(Q('5.73401e-7')+Q('1.648946e-8'))/35
    e13=(Q('5.60167e-7')+Q('1.601156e-8'))/35+Q('1e-16')
    e33=(Q('5.47765e-7')+Q('1.557460e-8'))/35
    A[4][4]-=e11+e13;A[5][5]-=e33+e13
    A=[[(A[i][j]+A[j][i])/2 for j in range(14)] for i in range(14)]

    return A

def both_corners(base,doc):
    A=terminal_form(base,doc)
    P,T=conditional(A,4);E,S=conditional(T,2)
    if inertia(P)!=1 or inertia(E)!=0:raise ValueError('incorrect ordered material inertia')
    if [[-x for x in row] for row in S]!=[[Q(x) for x in row] for row in doc['passiveInverseUpper']]:
        raise ArithmeticError('physical terminal differs from original 8D passive comparison')
    e13=(Q('5.60167e-7')+Q('1.601156e-8'))/35+Q('1e-16')
    result={}
    basepairs=[[Q(33,64),Q(1)],[Q(1),Q(-5,8)]]
    D=[[-a,-b,a,b] for a,b in basepairs];norm=[a*a+b*b for a,b in basepairs]
    for cap in (Q('2.1e-6'),Q('1.9e-6'),Q('1e-6'),Q(0)):
        stages=[];uppers=[];full=[]
        for sign in (-1,1):
            z=[row.copy() for row in A]
            for i in (4,5):z[i][i]+=e13-cap/35
            z[4][5]+=sign*e13;z[5][4]+=sign*e13
            P,T=conditional(z,4);E,S=conditional(T,2)
            det=E[0][0]*E[1][1]-E[0][1]*E[1][0]
            good=E[0][0]>0 and E[1][1]>0 and det>0
            stages.append(dict(sign=sign,passes=good,detLower=math.nextafter(float(det),-math.inf),
                 first=math.nextafter(float(E[0][0]),-math.inf),second=math.nextafter(float(E[1][1]),-math.inf)))
            if good:
                uppers.append([[-s for s in row] for row in S])
                full.append([[str(x) for x in row] for row in z])
        box=None
        if len(uppers)==2:
            box=[]
            for w,n in zip(D,norm):
                box.append(interval(-max(qform(u,[0]*4+w) for u in uppers)/n,
                                      max(qform(u,w+[0]*4) for u in uppers)/n))
        result[str(cap)]=dict(stages=stages,normalizedDifferenceSelf=box,
                terminalCorners=full if box is not None else None)
    return result


def encoded_delta(data,nodes,e,k):
    with np.load(data,allow_pickle=False) as f:
        p=f['ports'];change=f['weakMomentChange']
    a,b=map(Q,nodes[e:e+2])
    ph=basis(a,Q(TURN[k][1-k]),b)
    lo=Q(math.nextafter(math.sqrt(.5),0.));hi=Q(math.nextafter(math.sqrt(.5),1.))
    if not lo*lo<Q(1,2)<hi*hi:raise ArithmeticError('cosine mass rounding')
    # Reproduce both exact dyadic columns which were independently rounded
    # at the time of the signed condensation. Subtract their stored centers.
    out=np.zeros((7,2,355),dtype=LD)
    for i in range(7):
        for j in range(355):
            mass=Q(1) if j==0 else (lo+hi)/2
            for h in (0,1):
                atom=ph[i]*Q(float(p[j,h]))*mass
                orig=float(atom);corr=float(atom+Q(float(change[i,j,h])))
                out[i,h,j]=LD(corr)-LD(orig)
    return np.einsum('ihj,wh->iwj',out,RAYS,dtype=LD)


def retained_weight(nodes,w,e,center,row_err,dens):
    h=np.diff(nodes).astype(LD)
    md=h[:,None]*MASS[None]*(w[:,2,None]+MODE[None]**2*w[:,1,None])/56
    nodes_den=np.stack((md[e-1]+md[e],md[e]+md[e+1]))
    ns=np.sum((np.sqrt(np.sum(center[:2]**2/nodes_den,axis=1))+row_err[:2]/np.sqrt(nodes_den[:,0]))**2)
    bs=np.sum((momnorm(center[2:])+row_err[2:])**2*h[e]*np.arange(3,12,2)/(4*w[e,0]))
    ds=np.sum(dens/w[e])
    return (np.sqrt(ns+bs)+np.sqrt(ds))**2*UP+TINY


def measure_root(base,nodes,side,fft,gw,allw):
    k=int(side=='north')
    corr=correction(base/side,nodes,side)
    e=corr['e'];a,b=map(Q,nodes[e:e+2]);h=ld(b-a)
    if e!=(1216,3159)[k]:raise ValueError('incorrect physical turning element')
    bank=CollarBank(base/'bank',float(a),float(b))
    if set(bank.files.values())!=set(BANK_SHA) or len(bank.files)!=24:raise ValueError('different signed cubic bank')
    encoded=encoded_delta(only(base/side,side+'-continuous-turn-residuals.npz',TURN_SHA[k]),nodes,e,k)
    z=np.zeros((7,4,355),dtype=LD);rows=np.zeros((7,2,355),dtype=LD)
    density=np.zeros((3,2),dtype=LD);shape=np.zeros((7,2),dtype=LD)
    x,w,_=gw
    dmax=np.array([1,1,2,2,2,2,2],dtype=LD)/h
    for seg,(L,R) in enumerate(zip(corr['X'],corr['X'][1:])):
        ac=np.einsum('a,awj->wj',np.sum(abs(corr['H'][seg]),axis=1),abs(corr['V']))[:2]
        bc=np.einsum('a,awj->wj',np.sum(abs(corr['D'][seg]),axis=1),abs(corr['V']))[:2]
        cv,cp,ca=vnorm(ac),vnorm(bc),vnorm(ac*MODE)
        for j,l,r in bank_slice(bank,L,R):
            dx=ld(r-l);wr=w*dx
            ph,dp,_,_,_,pair=dual_polynomials(a,b,l,r,x,z,corr)
            v,t=pair
            cn,am=native_coeff(fft,bank,j)
            l0,r0=map(Q,bank.rows[j][0][:2])
            y=ld((2*l-l0-r0)/(r0-l0))+ld(2*(r-l)/(r0-l0))*x
            powr=np.stack((np.ones_like(y),y,y*y,y*y*y),axis=1).astype(float)
            D,S,G,V=np.einsum('ctj,qt->cqj',cn,powr,optimize=True)
            P,A,B=weak_densities(fft,tenor(fft,v[:,:2],t[:,:2]),D,S,G,V)
            q=B-A*MODE
            # Encoded difference is negative action of the model on z.
            rows-=np.einsum('qi,q,qwj->iwj',dp,wr,P)+np.einsum('qi,q,qwj->iwj',ph,wr,q)
            prop=np.stack((am[0]*cp+am[1]*ca,am[1]*cp+am[2]*ca,am[3]*cv))
            # Same enclosed twiddles, local exact Legendre primitive basis,
            # Gauss coordinate conversion and physical-mass operator bound
            # as in the original fully measured native cubic calculation.
            density+=dx*(LD('2e-11')*prop+TINY)**2
            shape+=LD('2e-14')*dx*(dmax[:,None]*prop[0]+1062*prop[1]+prop[2])+TINY
    residual=rows-encoded
    shape+=LD('4e-16')*(momnorm(rows)+momnorm(encoded))+TINY
    records={}
    for (rho,kcap,i),ww in allw.items():
        val=retained_weight(nodes,ww,e,residual[:,i],shape[:,i],density[:,i])
        records[f'{rho}:{kcap}:{i}']=float(val*UP+TINY)
    return dict(side=side,element=e,exactlyRepresentedMax=float(np.max(abs(encoded))),
                maxSignedDifference=float(np.max(abs(residual))),squared=records)


def run(base,lib,out):
    doc=json.loads(only(base/'order','encoded-two-turn-ordered-reactions.json',ORDER).read_text())
    corners=both_corners(base,doc)
    with np.load(only(base/'weights','installed-weights.npz',WEIGHTS)) as f:
        nodes=f['nodes'];principal=f['principal'].astype(LD)
    with np.load(only(base/'extra','extra-physical-principal-weights.npz',EXTRA)) as f:
        keys=f['key'].tolist();extra=f['extra'].astype(LD)
        if not np.array_equal(f['nodes'],nodes):raise ValueError('different additional principal')
    allw={}
    for rho in (4.79154174e-10,2.43e-10):
        for i,k in enumerate((4,9)):
            for cap in (2.1e-6,1.9e-6,1e-6,0.):
                wt=(principal/(2*(1+1/LD('.90')))+rho)*(1-LD('2e-12'))
                if cap:
                    key='%g:%g:%d:%g:%g'%(rho,cap,k,.90,.065)
                    wt[:,:2]+=LD('.25')*extra[keys.index(key)]*LD('.99999999')
                allw[rho,cap,i]=wt*(1-LD('1e-10'))
    fft=Synthesis(ctypes.CDLL(str(lib.resolve())),2048);gw=gauss()
    roots=[measure_root(base,nodes,s,fft,gw,allw) for s in ('south','north')]
    charge={}
    for rho,cap,i in allw:
        key=f'{rho}:{cap}:{i}'
        charge[key]=float(sum(k['squared'][key] for k in roots)*UP/NORMS[i]+TINY)
    out.mkdir(exist_ok=True,parents=True);path=out/'native-two-root-source-and-witness-corners.json'
    result=dict(corners=corners,roots=roots,normalizedNativeSourceError=charge)
    path.write_text(json.dumps(result,sort_keys=True,allow_nan=False)+'\n')
    short={k:{n:x for n,x in o.items() if n!='terminalCorners'} for k,o in corners.items()}
    print('R623_PAIR_CORNERS',digest(path),json.dumps(dict(corners=short,roots=roots,charges=charge),sort_keys=True))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('base',type=Path)
    p.add_argument('lib',type=Path);p.add_argument('out',type=Path)
    run(**vars(p.parse_args()))
