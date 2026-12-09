"""Reprice the stored material Gram using the physical clock and normalized Fourier arithmetic."""
import argparse
import json
import math
from pathlib import Path
import numpy as np

from r607_negative_wave_trials import NORTH,SOUTH
from r607_south_physical_dtn import CollarBank,digest
from r623_actual_body_transfer import FIELD_SHA,compression
from r623_adaptive_cap_wave import BANK_SHA
from r623_correlated_material_tests import DIRECTIONS,HZ,M,SMALL,UP,energies,mode_bounds,rows
from r623_material_probe_borders import q,plus,point,pm,times,hull,value
from r623_negative_material_bilinears import PAIRS
from r623_positive_material_fields import RAYS

KEYS=('half-forward-plus-reverse','forward-minus-reverse')
CLOCK='9853c13e4af2018597cddcc8c2f3003112e8ac9ac4ff19b9be42dcd249002f3e'
NEG={'south':'bb8e34a20ece686f4c0644fb5103a0cc9d98497c89ca21dd403f489a4e75ed9a',
     'north':'569e3d68fc209f2b1125816086ba75c74bd111de3da737e6252192439f45f812'}
NATIVE={'south':'42e534aee1549e74a3733ae7e81784877439925fc7ed233247291138f7959c23',
        'north':'b580e29513ec53e65c4f73b7bfb529b4d8907bb329aa3095a2891decd92b14c6'}
SS=4.671418214845624;NN=6.230920331077979
def one(base,name):
    p=list(base.rglob(name))
    if len(p)!=1:raise ValueError(('nonunique',name,len(p)))
    return p[0]
def total(v):return math.fsum(map(float,np.ravel(v)))*UP+SMALL
def sq(v):return np.linalg.norm(v,axis=0)*UP+SMALL
def cross(a,b):
    v,p,t=a;z,r,s=b
    return np.stack((p*r,p*s+t*r,t*s,v*z))

def geometry(tape,clock,root):
    if digest(tape)!=FIELD_SHA or digest(clock)!=CLOCK:raise ValueError('changed Gauss source or physical clock')
    with np.load(tape,allow_pickle=False) as z:
        A=z['left'];B=z['right'];t=z['terms'][0];pulse=z['physicalSupport']
    c=json.loads(clock.read_text());zs=json.loads(root.read_text())
    a=np.array([i['l'] for i in c]);b=np.array([i['r'] for i in c])
    if len(c)!=20726 or not np.array_equal(a[1:],b[:-1]) or len(t)!=12877 or not np.array_equal(B[:-1],A[1:]):
        raise ValueError('incomplete true radial cover')
    # Maximum on any enclosed subrow is a lower bound on the constant
    # old-clock upper coefficient that multiplied dW on its full Gauss row.
    cell=np.searchsorted(B,a,'right')
    if np.any(a<A[cell]) or np.any(b>B[cell]):raise ValueError('different Gauss/clock alignment')
    kfloor=np.zeros(len(A));qlo=np.maximum(0.,-np.array([r['k'][1] for r in c]))/(1.726**2*UP)
    np.maximum.at(kfloor,cell,qlo)
    # Independent actual first-jet comparison, as in the complete body
    # transfer. Include the larger of the whole interval and root jet bounds
    # at the .0009 boundary and retain the global R608 .000002 fallback.
    v=np.full(len(A),3.672288e-10);p=np.full(len(A),1.216776e-8*1.726);ang=np.full(len(A),2.150871e-9*1.726)
    for j,(anchor,sign) in enumerate(((SS,1.),(NN,-1.))):
        left=np.minimum(sign*(A-anchor),sign*(B-anchor));right=np.maximum(sign*(A-anchor),sign*(B-anchor))
        for i in np.flatnonzero((left<=.00090000003)&(right>=-3e-11)):
            lo=max(0.,left[i]-3e-11);hi=max(lo,right[i]+3e-11)
            rr=[y for y in zs[j] if y['l']<=hi and y['r']>=lo]
            if not rr or rr[0]['l']>lo+1e-15 or rr[-1]['r']<min(hi,.0009)-1e-15:
                v[i]=p[i]=ang[i]=1.
                continue
            m=np.max([y['jet'] for y in rr],axis=0)*UP
            v[i]=max(v[i],m[0,0]);p[i]=max(p[i],m[1,0]);ang[i]=max(ang[i],m[0,1])
    xi=1.699863e-7;eta=8.449e-13;d=7/2048
    gamma=1.2351*eta+pulse*xi*d*d
    v=(v+pulse*xi*d*d*2.32)*UP;p=(p+pulse*xi*d*2.32)*UP;ang=(ang+pulse*xi*d*d*.789)*UP
    kinetic=((1.517*1.726)**2+(.517*1.726)**2)/.898**2
    dw=(2*v+(2*1.517*1.726*p+p*p+2*.517*1.726*ang+ang*ang)/.898**2+
        2*gamma/(1-2*gamma)*(kinetic+(2*1.517*1.726*p+p*p+2*.517*1.726*ang+ang*ang)/.898**2))*UP+SMALL
    dw=np.minimum(dw,2.00001e-6);ok=kfloor>0;dw[ok]=np.minimum(dw[ok],t[ok,4]*UP/kfloor[ok])
    dJ=1.5*dw/.612**2.5*UP;J=2.09
    dC=t[:,1]/8.154*UP;dM=t[:,2]/(2*1.145)*UP
    dG=(t[:,[1,2,4,5]].sum(axis=1)+1.885e-9)*UP/.242
    # On any transition, the coefficient is a convex combination of X
    # and X-F/C. A separated denominator is used only on compact support.
    dG=np.maximum(dG,t[:,0]/7.61*UP)
    dClock=(2501*1.726**2*eta+xi*pulse)*UP
    # Global R608 real/analytic base bounds cover the tiny turning windows.
    diff=np.stack((J*dC+12.251*dJ,J*dM+1.475*dJ,J*dG+8.206*dJ,
           2*(14.64*dJ+dClock*J)+3*1.726**2*J*(t.sum(axis=1)+1.885e-9)/.612),axis=1)*UP+SMALL
    return A,B,diff

def price(side,fields,measurements,models,clock_path,gauss,roots,out):
    original=one(measurements,side+'-material-negative-bilinears.npz')
    native=one(measurements,side+'-native-flux-tests.npz')
    if digest(original)!=NEG[side] or digest(native)!=NATIVE[side]:raise ValueError('changed previous complete measurement')
    with np.load(original,allow_pickle=False) as z:
        raw=z['center'];old=z['coefficient'];oldround=z['arithmetic'];oldpad=z['pads'];mesh=z['nodes']
    with np.load(native,allow_pickle=False) as z:
        na=z['selfCoefficientFees'][:,:,0];wi=z['directions']
    if not np.array_equal(wi,DIRECTIONS):raise ValueError('different physical ray order')
    doc,clock,ends,ins=rows(fields);A,B,delta=geometry(gauss,clock_path,roots)
    bank=CollarBank(models,SOUTH[1],NORTH[0])
    if len(bank.rows)!=3930 or set(bank.files.values())!=set(BANK_SHA):raise ValueError('different signed field')
    kt=len(DIRECTIONS);ne=len(mesh)-1;nr=np.zeros((ne,3,4));fresh=np.zeros((ne,kt,4));pi=np.zeros(kt)
    native_charge=np.zeros_like(fresh);clock_charge=np.zeros_like(fresh)
    cs={};weights=np.asarray([RAYS[k] for k in KEYS]);which=[list(map(tuple,DIRECTIONS)).index(tuple(a)) for a in weights]
    for ix,(l,r) in enumerate(zip(mesh,mesh[1:])):
        i=clock.searchsorted((l+r)*.5,'right')-1;a,b=clock[i:i+2];h=b-a
        if not a<=l<r<=b:raise ValueError('different response element')
        modes=np.concatenate((ends[i:i+2,:,:2],ins[i,:,:,:2]),axis=0)
        f=modes@DIRECTIONS.T;mag=(abs(modes)@abs(DIRECTIONS.T)).sum(axis=0)*M[:,None]
        # L2 in physical time and angle, in the order height, radial, angular.
        energy=energies(f,h)[[2,0,1]];rootE=np.sqrt(energy)*UP+SMALL
        ev=6e-12*sq(mag);ed=1.2e-11*sq(mag)/h;ea=6e-12*sq(HZ[:,None]*mag)
        er=np.stack((ev,ed,ea))*math.sqrt(h)*UP+SMALL
        vm,tm=mode_bounds(f,h);sup=np.stack((sq(M[:,None]*vm),sq(M[:,None]*tm),sq(HZ[:,None]*M[:,None]*vm)))+er/math.sqrt(h)
        n0=A.searchsorted(l,'right')-1;n1=B.searchsorted(r,'left')+1
        if n0<0 or n1>len(A):raise ValueError('missing actual negative Gauss cell')
        intervals=np.maximum(0.,np.minimum(r,B[n0:n1])-np.maximum(l,A[n0:n1]))
        intD=intervals@delta[n0:n1]*UP+SMALL
        m0=max(0,bank.starts.searchsorted(l,'right')-1);cm=np.zeros(4);ordinary=np.zeros(4)
        for j in range(m0,len(bank.rows)):
            hdr=bank.rows[j][0]
            if hdr[0]>=r:break
            if hdr[1]<=l:continue
            if j not in cs:cs[j]=2*abs(bank.coeff(j)[:,:,:709]).sum(axis=(1,2))*UP+SMALL,compression(hdr)[0]
            cij,err=cs[j];cm=np.maximum(cm,cij);ordinary=np.maximum(ordinary,err)
        dx=r-l
        coef=((intD+dx*ordinary)[:,None]*cross(sup,sup)).T*UP+SMALL
        # The native sheets contain the actual integrated coefficient upper
        # charges for the complete meridian wave. Either incident direction
        # supplies an independent estimate on every material element and slot.
        native_charge[ix]=np.minimum(na[i,0],na[i,1]).T*UP+SMALL
        clock_charge[ix]=coef
        fresh[ix]=np.minimum(coef,native_charge[ix])*UP+SMALL
        for k,(aa,bb) in enumerate(PAIRS):
            li,ri=which[aa],which[bb];u=rootE[:,li];v=rootE[:,ri];e=er[:,li];g=er[:,ri]
            # Normwise butterfly stability in normalized physical L2. The
            # model coefficient has uniform arithmetic price times its l1 cap.
            nr[ix,k]=cm*(cross(e,v+g)+cross(u+e,g)+2.e-11*cross(u+e,v+g))*UP+SMALL
        if (side=='south' and ix==0) or (side=='north' and ix==ne-1):
            lo,hi=SOUTH if side=='south' else NORTH
            pi=(hi-lo+5e-14)*np.array([26.,3.1,21.3,65.1])@cross(sup,sup)*UP+SMALL
    rr=np.minimum(oldround,nr)*UP+SMALL
    result=[]
    for j,(aa,bb) in enumerate(DIRECTIONS):
        u,v=2*(aa+bb)/3,(2*aa-bb)/3;coeff=np.array([u*u,2*u*v,v*v])
        ref=np.einsum('i,eij->ej',coeff,raw);center=math.fsum(map(float,ref.ravel()))
        oldForRay=np.einsum('i,eij->ej',abs(coeff),old)*UP+SMALL
        g=total(np.minimum(oldForRay,fresh[:,j]))
        rounding=total(np.einsum('i,eij->ej',abs(coeff),rr))+5e-13*total(np.einsum('i,eij->ej',abs(coeff),abs(raw)))+SMALL
        pd=min(pi[j],float(abs(coeff)@oldpad)*UP)+SMALL
        result.append(dict(ray=[aa,bb],center=center,geometry=g,rounding=rounding,pad=float(pd),
              radius=(g+rounding+pd)*UP+SMALL,oldCoefficient=total(oldForRay),nativeOnly=total(native_charge[:,j]),clockOnly=total(clock_charge[:,j]),
              perSlot=[total(np.minimum(oldForRay,fresh[:,j])[:,k]) for k in range(4)],
              largestCells=np.argsort(np.minimum(oldForRay,fresh[:,j]).sum(axis=1))[-8:][::-1].tolist()))
    out.mkdir(parents=True,exist_ok=True);file=out/(side+'-repriced-negative-material-gram.json')
    np.savez_compressed(out/(side+'-material-gram-contributions.npz'),nodes=mesh,directions=DIRECTIONS,
         center=raw,signedCenterRounding=rr,clockCoefficient=clock_charge,nativeCoefficient=native_charge,
         previousCoefficient=old,rootPadUncertainty=pi)
    file.write_text(json.dumps(result,sort_keys=True)+'\n')
    print('REPRICE_NEGATIVE_TRUE_GRAM',side,digest(file),json.dumps(result),flush=True)

def physical_interval(value_pair):
    l,r=map(q,value_pair)
    if l>r:raise ValueError('unordered signed enclosure')
    return l,r

def assemble(root,out):
    from r623_material_probe_borders import read,apply
    observations=read(root,'complete-physical-rows-on-two-sided-rays.json')
    original=read(root,'complete-true-scalar-material-actions.json')
    norms=read(root,'two-correlated-material-directions.json')
    positive=[point(0) for i in range(3)]
    halves=[]
    for side in ('south','north'):
        halves.append(read(root,side+'-repriced-negative-material-gram.json'))
        records=[read(root,side+'-'+name+'-positive-material-observations.json') for name in KEYS]
        if any(d['side']!=side or d['ray']!=key for d,key in zip(records,KEYS,strict=True)):
            raise ValueError('different true positive domain')
        for k,v in enumerate((records[0]['lowPhysicalSelf'],records[0]['lowPhysicalCross'],records[1]['lowPhysicalSelf'])):
            positive[k]=plus(positive[k],hull(v['center'],v['radius']))
    pars=np.asarray(original['parameters'])
    if pars.shape!=(2,8):raise ValueError('different original two parameter/gauge borders')
    results=[]
    for wc,pos,n,s,north in zip(DIRECTIONS,observations,norms,*halves,strict=True):
        w=list(map(q,wc.tolist()))
        if any(list(map(q,t['ray']))!=w for t in (pos,n,s,north)):raise ValueError('inconsistent absolute direction')
        d=w[0]**2+w[1]**2
        u,v=(2*(w[0]+w[1])/3,(2*w[0]-w[1])/3)
        low=apply(positive,list(map(point,(u*u,2*u*v,v*v))))
        for h in (s,north):low=plus(low,hull(h['center'],h['radius']))
        high=physical_interval(pos['exactHigh'])
        cx=apply(list(map(physical_interval,pos['physicalActionsOnUnborderedNormal'])),list(map(point,w)))
        scalar=times(plus(high,plus(low,times(point(-2),cx))),point(1/d))
        raw=q(n['normal']['rawH1']);delta=q(n['normal']['normalTransposeDifferenceH1'])
        c=abs(w[0])*q('.221400')+abs(w[1])*q('.142606')
        eta=abs(w[0])*q('.00008548550')+abs(w[1])*q('.00006777758')
        kap=abs(w[0])*q('.00003268784')+abs(w[1])*q('.00004013333')
        g=abs(w[0])*q('.000336809')+abs(w[1])*q('.000531610')
        h=(abs(w[0])+abs(w[1]))*q('.00000000000000000208')
        def direction(k,off):return abs(w[0]*q(float(pars[k,off]))+w[1]*q(float(pars[k,off+1])))
        eps=[(66*raw+c)*delta,(q('652.242')*(raw+delta)+eta)*direction(0,0),
                (q('4.330')*(raw+delta)+kap)*direction(1,0),
                (q('2.001')*raw+g)*direction(0,2),(q('1.71')*raw+h)*direction(1,2)]
        first=plus(scalar,pm(sum(eps)/d))
        results.append(dict(ray=wc.tolist(),high=value(high),trueUnborderedScalarLow=value(low),signedHighOnLow=value(cx),
            scalarOnFullLiteralDifference=value(scalar),borderedDoubleTrialBeforeInverseRemainder=value(first),
            normalizedBorderResidualComponents=[value(point(z/d))[1] for z in eps],
            remaining='(C-YJ) J^-1 (F-JX), with the full original phase and both gauges'))
    out.mkdir(parents=True,exist_ok=True);f=out/'signed-material-double-trial-enclosures.json'
    f.write_text(json.dumps(results,sort_keys=True)+'\n')
    print('PHYSICAL_DOUBLE_TRIAL_BEFORE_RESOLVENT',digest(f),json.dumps(results,sort_keys=True),flush=True)

if __name__=='__main__':
    import sys
    if sys.argv[1]=='join':assemble(Path(sys.argv[2]),Path(sys.argv[3]))
    else:
        p=argparse.ArgumentParser();p.add_argument('side',choices=['south','north'])
        for k in ('fields','measurements','models','clock_path','gauss','roots','out'):p.add_argument(k,type=Path)
        price(**vars(p.parse_args()))
