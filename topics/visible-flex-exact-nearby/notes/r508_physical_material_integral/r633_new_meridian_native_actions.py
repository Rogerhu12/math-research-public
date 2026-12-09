"""Native scalar action of the four new normal and transposed material responses."""
import argparse
import ctypes
import gzip
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

from r607_south_physical_dtn import CollarBank,digest
from r623_adaptive_cap_wave import BANK_SHA
from r623_adaptive_reference_residual import Synthesis
from r623_native_reference_material_defects import MASS,MODE,RAYS,WEIGHTS,cell,fields,gauss,momnorm,only
from material_terminal_all_radial_recovery import held_jets
from r633_closed_four_meridian_responses import KIND,NAMES

LD=np.longdouble
UP=LD('1.000001')
TINY=LD('1e-90')
SOURCE='2b44a7ab737a74cf4cdbfb218c93ebd96276bf0dbfe693acf584b6b53d3d6f53'
FULL='fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec'


def inputs(root,side):
    d=json.loads(only(root/'traces','part.json').read_text())
    if d['side']!=side or d['names']!=NAMES or d['kind']!=KIND:
        raise ValueError('four physical responses and orientations required')
    data={}
    for name,loc in [('values.npy','traces'),('nodes.npy','traces'),('parameters.npy','traces'),('interiors.npy','bubbles')]:
        data[name]=np.load(only(root/loc,name,d['files'][name]),mmap_mode='r',allow_pickle=False)
    q=json.loads(only(root/'traces','signed-native-reactions.json').read_text())
    if q['source']!=SOURCE:raise ValueError('different two-direction input')
    return d,data


def squared_upper(a):
    return np.asarray(np.maximum(0,a)*UP+TINY,dtype=float)


def full_rates(path,nodes):
    with gzip.open(path,'rt') as f:data=json.load(f)
    if len(data['rows'])!=4119 or not np.array_equal(np.asarray(data['nodes'],dtype=float),nodes):
        raise ValueError('different material source ledger')
    output=[]
    for i,row in enumerate(data['rows']):
        B=row['B'];G=row['G']
        b=np.array([G['dA'],G['dE'],G['dD']],dtype=LD)
        l,r=nodes[i:i+2];h=LD(r)-LD(l)
        area,peak=map(LD,row['F'][:2])
        if min(area,peak)<0 or min(b)<0:raise ValueError('invalid physical bounds')
        F=min(peak,7*np.sqrt(peak*area/h))*UP+TINY
        # Every value and angular component of the response is P6. A
        # normalized Legendre endpoint bound controls its time supremum by
        # 7/sqrt(h) times its complete element norm, including angular mass.
        # Raw angular compared to the typed entry. The ratio expression applies
        # only where the physical cutoff is identically one. In either
        # transition region a convex interpolation requires both bounds.
        off=r<=4.29 or l>=7.11
        on=l>=4.54 and r<=6.86
        W0=max(LD('.612'),LD(G['W']))
        J=min(LD('2.090'),LD(G['J'])*UP)
        metricSecond=2502*LD('8.450e-13')*int(G['active'])
        shellSecond=LD('1.715475e-7')*int(G['shell'])
        Wb=LD('7.278');Xb=LD('8.206');Mb=LD('1.475')
        dw=LD('2.001e-6');dc=LD('1.001e-5');dm=LD('1.801e-5');dx=LD('.010301')
        ds,du,iw=map(LD,(G['ds'],G['du'],max(G['iw'],B['iw'])))
        if l>=nodes[0]+2.**-16 and r<=nodes[-1]-2.**-16:
            # The two short outer platforms contain non-finite polar data. Use
            # the published global bounds there. Every other field includes
            # the true compact pulse as well as the stored six physical jets.
            gd=dict(G,iw=float(iw),u=max(G['u'],B['u']))
            v,p,ang,ss,mix,ath=(np.asarray(row['jets'],dtype=LD)
                              +np.asarray(held_jets(0.,gd,1.715475e-7)[:6],dtype=LD))*UP+TINY
            dw=min(dw,(2*v+ds*(LD('1.54')**2+LD('.72')**2)
                   +(1+ds)*((LD('3.08')+p)*p+(LD('1.44')+ang)*ang))*UP+TINY)
            dc=min(dc,(ds*(LD(B['C'])+1)+(1+ds)*(ath+du*iw*(LD('1.54')+p)))*UP+TINY)
            dx=min(dx,(ds*(LD(B['X'])+1)+(1+ds)*(ss+du*iw*(LD('1.54')+p)))*UP+TINY)
            dm=min(dm,(ds*LD(B['M'])+(1+ds)*(mix+du*iw*(LD('.72')+ang)))*UP+TINY)
        # Both physical W and the unperturbed W have the indicated floor.
        dj=LD('1.501')*dw/min(W0,max(LD('.612'),LD(B['Wmin'])))**LD('2.5')
        w0=min(LD('1.726'),LD(B['w'])*UP)
        w1=min(LD('1.726'),LD(G['w'])*UP)
        kb=LD(B['K']);k0=min(LD('14.641'),w0**2*kb*UP)
        dkk=metricSecond*max(w0,w1)**2+shellSecond
        dK=(1+ds)*(metricSecond+iw**2*shellSecond)+ds*kb
        b=np.minimum(b,np.array([J*dc+LD(B['C'])*dj,J*dm+LD(B['M'])*dj,J*dx+LD(B['X'])*dj])*UP+TINY)
        typed=Xb*dj+J/LD('.242')*((2*Mb+dm)*dm+(kb+dK)*dw+dK*Wb+Xb*dc+LD('1.886e-9'))
        direct=b[2]+J*F/LD('.242')
        dg=b[2] if off else min(direct,typed if on else max(b[2],typed))
        dv=2*(J*dkk+k0*dj)+3*w1**2*J*F/W0
        output.append(np.array([b[0],b[1],dg,dv])*UP+TINY)
    return np.array(output,dtype=LD)


def run(root,out,side,piece,count,library):
    if np.finfo(LD).nmant<63:raise ArithmeticError("extended mantissa required")
    d,ar=inputs(root,side)
    with np.load(only(root/'mesh','installed-weights.npz',WEIGHTS)) as f:nodes=f['nodes']
    a0,b0=d['first'],d['end']
    if not np.array_equal(ar['nodes.npy'],nodes[a0:b0+1]):
        raise ValueError('incorrect connected node range')
    first=a0+(b0-a0)*piece//count;end=a0+(b0-a0)*(piece+1)//count
    h=ar['values.npy'];bubbles=ar['interiors.npy']
    n=end-first
    rates=full_rates(only(root/'geo','full-material-coefficient-budgets.json.gz',FULL),nodes)
    bank=CollarBank(root/'model',float(nodes[first]),float(nodes[end]))
    if len(bank.files)!=24 or set(bank.files.values())!=set(BANK_SHA):raise ValueError('wrong original coefficients')
    fft=Synthesis(ctypes.CDLL(str(library.resolve())),2048);gw=gauss();cache={'j':-1}
    report=dict(rawRows=np.zeros((n,7,355,4)),shapeError=np.zeros((n,7,4)),componentEnergy2=np.zeros((n,3,8)),
                nativeArithmetic2=np.zeros((n,3,8)),actualCoefficient2=np.zeros((n,3,8)),derivativeZero2=np.zeros((n,8)))
    selfdot=np.zeros((4,4),dtype=LD);selfrad=np.zeros_like(selfdot)
    # Compute true cap model error from the actual four boundary values. The
    # exact angular mean is included in both physical trace norms.
    polar=np.zeros((2,8),dtype=LD)
    traceWeight=MASS*np.sqrt(1+MODE*MODE)
    for ix,e in enumerate(range(first,end)):
        k=e-a0;a,b=map(Q,nodes[e:e+2])
        raw=np.concatenate((h[k:k+2],bubbles[k])).astype(LD)
        z=raw.transpose(0,2,1)
        for mix in (False,True):
            if mix:
                v=fields(raw)
                va=np.empty_like(v)
                for c in range(4):
                    p=2*(c//2)
                    va[:,c]=np.einsum('sjk,k->sj',abs(raw[:,:,p:p+2]),abs(RAYS[c%2]))
            else:v=z;va=abs(z)
            rr,er,dd,zz,en,bc,_,_=cell(e,a,b,v,va,bank,fft,gw,None,cache)
            qslice=slice(4,8) if mix else slice(4)
            if e in (0,4118):
                ep=int(e==4118);cap=LD(float((.225620999,.143429934)[ep]))*MODE*MASS*v[ep]
                rr[ep]+=cap
                qslice=slice(4,8) if mix else slice(4)
                polar[ep,qslice]=np.sqrt(np.einsum('ij,j,ij->i',v[ep],traceWeight,v[ep]))*UP+TINY
                er[ep]+=np.asarray(LD('5e-15')*(momnorm(cap)+momnorm(rr[ep]))+TINY,dtype=float)
            if not mix:
                rows=rr.transpose(0,2,1)
                report['rawRows'][ix]=rows
                report['shapeError'][ix]=er+np.asarray(LD('1e-15')*momnorm(rr)+TINY,dtype=float)
                selfdot+=np.einsum('sja,sjb->ab',rows,raw)
                selfrad+=LD('2e-12')*np.einsum('sja,sjb->ab',abs(rows),abs(raw))
                selfrad+=np.einsum('sa,sb->ab',er,np.sqrt(np.sum(raw*raw*MASS[None,:,None],axis=1)))
            vnorm,tnorm,anorm=np.sqrt(en.astype(LD))
            dr,ds,dg,dv=rates[e]
            geo=np.stack((dr*tnorm+ds*anorm,ds*tnorm+dg*anorm,dv*vnorm))+np.sqrt(bc.astype(LD))
            report['componentEnergy2'][ix,:,qslice]=en[[1,2,0]]
            report['nativeArithmetic2'][ix,:,qslice]=dd
            report['actualCoefficient2'][ix,:,qslice]=squared_upper(geo*geo)
            report['derivativeZero2'][ix,qslice]=zz[0]
    if not all(np.all(np.isfinite(y)) for y in report.values()):raise ValueError('nonfinite material action')
    out.mkdir(exist_ok=True,parents=True)
    path=out/f'closed-response-{first}-{end}.npz'
    np.savez_compressed(path,first=first,end=end,selfB=np.asarray(selfdot,dtype=float),
                        selfArithmetic=np.asarray(selfrad*UP+LD('3e-15')*abs(selfdot)+TINY,dtype=float),
                        names=NAMES,parameterCoordinates=ar['parameters.npy'],physicalOuterHalfNorm=np.asarray(polar,dtype=float),**report)
    rules=[json.loads(x) for p in sorted((root/'rules').glob('*.jsonl')) for x in p.read_text().splitlines()]
    if not rules:raise ValueError('no actual pull receipt')
    summary=dict(first=first,end=end,source=SOURCE,measured=digest(path),field=d['files'],physical=FULL,rules=rules,
                 zeroDerivativeNorm=np.sqrt(report['derivativeZero2'].sum(axis=0)).tolist())
    path.with_suffix('.json').write_text(json.dumps(summary,sort_keys=True)+'\n')
    print('CLOSED_NATIVE_P6_RESPONSE',json.dumps(summary,sort_keys=True),flush=True)


if __name__=='__main__':
    q=argparse.ArgumentParser()
    q.add_argument('side',choices=('north','south'))
    q.add_argument('piece',type=int)
    q.add_argument('count',type=int)
    for k in ('root','out','library'):q.add_argument(k,type=Path)
    run(**vars(q.parse_args()))
