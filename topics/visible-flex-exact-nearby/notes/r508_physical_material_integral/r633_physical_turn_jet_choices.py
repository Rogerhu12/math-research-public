"""Read the signed physical jets of both original waves at either turning bracket."""
import argparse
import hashlib
import json
import io
import os
import subprocess
import zipfile
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

from r623_native_reference_material_defects import only
from r633_coalesced_negative_waves import POSITIVE, SIGMA, metric, physical
from r633_conforming_negative_waves import Cell, LD, ROUND, TINY, UP, padded
from r633_quintic_positive_extensions import OLD, controls, costs, p4_end

NEG=('a9fe6c0323a146c83a795e515939aacac6290b8e7e0c0199a451fdfcf216b7a3',
     '9a2f5e5cbcc1171c00b91a607d015076eb2e1cefe69785d5fcc04aca908a4b3b')
ROOT={'south':('4.67141821484553','4.67141821484573'),
      'north':('6.23092033107630','6.23092033107966')}
WIDTHS=('1e-5','3e-5','1e-4','3e-4','1e-3')
PAIR=('sn','ns')


def magnitude(z,e,omega):
    w=np.full(len(omega),LD('1.414213562373096'))
    w[0]=1
    p=abs(z)+e
    return {'l2':np.asarray(np.sqrt(np.sum(p*p,axis=-1))*UP,dtype=float).tolist(),
            'strong':np.asarray([(p@(w*np.cosh(omega*LD(s))))*UP for s in SIGMA],dtype=float).tolist()}


def old_jets(base,side):
    face=-1 if side=='south' else 0
    i=-1 if side=='south' else 0
    inc=int(side=='north')
    with np.load(only(base/'closed',side+'-quintic-wing-node-jets.npz',POSITIVE[side])) as f:
        t=f['nodes'];j=f['modes'];knots=f['physicalJets']
    with np.load(only(base/'design',side+'-two-complete-high-trials.npz',OLD[side])) as f:
        if not np.array_equal(f['nodes'],t) or not np.array_equal(j,f['modes']):
            raise ValueError('different physical heights')
        y=f['coefficients']
    if not inc:y=y[:,:,:,::-1].copy()
    y[:,:,:,inc]*=knots[face,0,355,inc]
    p,pe=p4_end(y[i],abs(LD(t[1 if inc else -1])-LD(t[0 if inc else -2])),not bool(inc))
    heights=[];d=[];a=[];ed=[];ea=[];edge=[]
    for tag,sha in zip(PAIR,NEG):
        with np.load(only(base/'negative',tag+'-coalesced-end-jets.npz',sha)) as f:
            hh,v,acc=(f[side+k].astype(LD) for k in ('Height','Slope','Second'))
            edge.append(float(f[side+'Node']))
        heights.append(hh);d.append(v);a.append(acc)
        ed.append(LD('3e-14')*(abs(v)+LD('1e6')*abs(hh))+TINY)
        ea.append(LD('3e-13')*(abs(acc)+LD('1e6')*abs(v)+LD('1e12')*abs(hh))+TINY)
    n=max(len(j),*(len(x) for x in heights))
    pack=lambda cols: np.stack([padded(v,n) for v in cols])
    H=pack(heights)
    if not np.array_equal(H,padded(knots[face,0].T,n)) or edge[0]!=edge[1]:
        raise ValueError('the original four turning heights disagree')
    v=np.stack((pack(d),padded(p[1].T,n)))
    acc=np.stack((pack(a),padded(p[2].T,n)))
    ve=np.stack((pack(ed),padded(pe[1].T,n)))
    ae=np.stack((pack(ea),padded(pe[2].T,n)))
    return t,knots,y,H,v,acc,ve,ae,np.array([edge[0],float(t[face])]),3*np.arange(n,dtype=LD)


def endpoint_controls(hc,s,c,ec,es,ea,length,orient):
    d=LD(length)
    b=np.stack((hc,hc+orient*d*s/7,hc+2*orient*d*s/7+d*d*c/42))
    e=np.stack((ec,ec+d*es/7,ec+2*d*es/7+d*d*ea/42))
    e+=(abs(hc)+2*d*abs(s)/7+d*d*abs(c)/42)*ROUND+TINY
    out=np.zeros((8,)+hc.shape,dtype=LD);er=out.copy()
    out[:3]=b;er[:3]=e*UP
    return out,er


def price(b,er,h,omega):
    d=np.diff(b,axis=0)
    de=er[1:]+er[:-1]+ROUND*(abs(b[1:])+abs(b[:-1]))+TINY
    dda=(abs(np.diff(d,axis=0))+de[1:]+de[:-1]+ROUND*(abs(d[1:])+abs(d[:-1])))*42/h**2
    z=abs(b)+er;p=(abs(d)+de)*7/h
    sq=(h/8*np.sum(z*z*(1+omega**2),axis=(0,2))+h/7*np.sum(p*p,axis=(0,2)))*UP+TINY
    dw=np.full(len(omega),LD('1.414213562373096'));dw[0]=1
    peak=np.asarray([[np.max(np.sum(x*(dw*np.cosh(omega*LD(s))),axis=-1),axis=0) for x in
                      (z,z*omega,z*omega**2,p,p*omega,dda)] for s in SIGMA])*UP+TINY
    return sq,peak


def original_endpoints(base,side,edges,height,n):
    """Read just the endpoint Bernstein block from each signed original archive."""
    pins=json.loads((base/'turn-inputs.json').read_text())
    data=[[],[],[],[]]
    base.mkdir(exist_ok=True,parents=True)
    for i,direction in enumerate(PAIR):
        forward=direction=='sn'
        first=(side=='south')==forward
        name,art,sha=pins[direction][0 if first else -1]
        tmp=base/'one-end.zip'
        with tmp.open('wb') as f:
            subprocess.run(['gh','api','repos/'+os.environ['GITHUB_REPOSITORY']+
                            '/actions/artifacts/'+str(art)+'/zip'],stdout=f,check=True)
        with tmp.open('rb') as f:
            if hashlib.file_digest(f,'sha256').hexdigest()!=sha:raise ValueError('original endpoint archive')
        with zipfile.ZipFile(tmp) as z:
            mf=json.loads(z.read('blocks.json'))
            label='south-to-north' if forward else 'north-to-south'
            if mf['identity']['direction']!=label:raise ValueError('incorrect physical direction')
            block=mf['blocks'][0 if first else -1]
            buf=z.read(block['name'])
            if hashlib.sha256(buf).hexdigest()!=block['sha256']:raise ValueError('changed Bernstein block')
        with np.load(io.BytesIO(buf),allow_pickle=False) as f:
            k=0 if first else -1
            cell=Cell(f['native'][k],f['interval'][k],f['local'][k],f['bernstein'][k,:,:,0,0],forward)
        tmp.unlink()
        b=cell.b[0 if first else -1]
        if (cell.c0 if first else cell.c1)!=Q(float(edges[0])) or not np.array_equal(padded(b,n),height[i]):
            raise ValueError('different native endpoint height or latitude')
        v,a,ev,ea=cell.endpoint(not first)
        for arr,x in zip(data,(v*(1 if forward else -1),a,ev,ea)):
            arr.append(padded(x,n))
    return [np.stack(x) for x in data]


def run(side,base,out):
    if np.finfo(LD).nmant<63:raise ArithmeticError('extended precision')
    t,jets,y,H,v,a,vr,ar,edges,omega=old_jets(base,side)
    raw_v,raw_a,raw_ve,raw_ae=original_endpoints(base,side,edges,H,len(omega))
    orient=1 if side=='south' else -1
    roots=list(map(Q,ROOT[side]))
    offsets=[(Q(float(x))-(roots[0]+roots[1])/2,(roots[1]-roots[0])/2) for x in edges]
    if any(abs(float(c))+float(r)>7e-12 for c,r in offsets):
        raise ValueError('wrong original turning bracket')
    # Produce the physical positive baseline with original one-sided material
    # derivatives at its turning face, common quintic jets at every inner knot,
    # and the exact zero Cauchy data on the polar disk.
    face=-1 if side=='south' else 0
    physical_v=v[1].copy();physical_a=a[1].copy()
    physical_ve=vr[1].copy();physical_ae=ar[1].copy()
    jets=jets.copy();m=jets.shape[2]
    jets[face,1]=v[1,:,:m].T
    jets[face,2]=a[1,:,:m].T
    # Rounding here defines the physical datum used by the baseline. Center
    # subsequent patches on that same dyadic, not on a rounded copy of another.
    v[1,:,:m]=jets[face,1].T
    a[1,:,:m]=jets[face,2].T
    vr[1]=0;ar[1]=0
    sq=np.zeros((3,2),dtype=LD)
    for k,hh in enumerate(np.diff(t.astype(LD))):
        a0,e0=p4_end(y[k],hh,False);a1,e1=p4_end(y[k],hh,True)
        left=jets[k].astype(LD);right=jets[k+1].astype(LD)
        c,e=controls(left-np.asarray(a0),right-np.asarray(a1),
                     np.asarray(e0)+ROUND*(abs(left)+np.abs(a0)),
                     np.asarray(e1)+ROUND*(abs(right)+np.abs(a1)),hh)
        fee,_=costs(c,e,omega[:m,None],hh)
        sq+=fee
    output={}
    chosen={}
    for width in WIDTHS:
        h=LD(width)
        j=omega/3
        d0,x0,k0=metric(h,j,False)
        # The sign follows physical increasing tau, with the negative and
        # positive corrections directed away from the numerical faces.
        scale=orient*x0
        alternatives={'mean':((v[0]+v[1])/2,(a[0]+a[1])/2),
            'gram':((v[0]+v[1]+scale/d0*(a[0]-a[1]))/2,
                    (a[0]+a[1]+scale/k0*(v[0]-v[1]))/2),
            'negative':(v[0],a[0]),'positive':(v[1],a[1])}
        entry={}
        for how,(d,dd) in alternatives.items():
            sd=np.asarray(d,dtype=float);sa=np.asarray(dd,dtype=float)
            chosen[how+width]=np.stack((sd,sa))
            u=sd.astype(LD);aa=sa.astype(LD)
            sides=[]
            for e,sgn in enumerate((orient,-orient)):
                center,radius=offsets[e]
                c=LD(float(center))
                delta=LD(float(radius))+LD('1e-27')
                v0=c*u+LD('.5')*c*c*aa
                slope=u+c*aa-v[e]
                curve=aa-a[e]
                ev=(abs(u)+abs(c)*abs(aa))*delta+delta*delta*abs(aa)/2+ROUND*(abs(c*u)+c*c*abs(aa))+TINY
                ed=vr[e]+delta*abs(aa)+ROUND*(abs(u)+abs(c*aa)+abs(v[e]))+TINY
                edd=ar[e]+ROUND*(abs(aa)+abs(a[e]))+TINY
                b,er=endpoint_controls(v0,slope,curve,ev,ed,edd,h,sgn)
                cost,peak=price(b,er,h,omega)
                tt=float(edges[e]);uu=tt+sgn*float(h)
                phys=np.asarray([physical(peak[:,:,i],tt,uu) for i in range(2)])
                sides.append(dict(h1Squared=np.asarray(cost,dtype=float).tolist(),
                    physical=np.asarray(phys*UP,dtype=float).tolist()))
            entry[how]=sides
        output[width]=entry
    path=out/(side+'-physical-turn-targets.npz')
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(path,edges=edges,omega=omega,nodes=t,positiveFaceJets=jets[face],
                         negativeHeight=H,nativeRawSlope=raw_v,nativeRawSecond=raw_a,nativeRawSlopeError=raw_ve,
                         nativeRawSecondError=raw_ae,v=v,a=a,vr=vr,ar=ar,positiveP4Slope=physical_v,
                         positiveP4Second=physical_a,positiveP4SlopeError=physical_ve,
                         positiveP4SecondError=physical_ae,**chosen)
    # Print signed differences and the location of their largest absolute
    # coefficients. The exact source and all center/radius vectors are saved.
    diff=v[0]-physical_v;diff2=a[0]-physical_a
    dve=vr[0]+physical_ve+ROUND*(abs(v[0])+abs(physical_v))+TINY
    dae=ar[0]+physical_ae+ROUND*(abs(a[0])+abs(physical_a))+TINY
    info={}
    rd=raw_v-physical_v;ra=raw_a-physical_a
    rv=raw_ve+physical_ve+ROUND*(abs(raw_v)+abs(physical_v))+TINY
    re=raw_ae+physical_ae+ROUND*(abs(raw_a)+abs(physical_a))+TINY
    for key,c,e in [('mergedSlope',diff,dve),('mergedSecond',diff2,dae),
                    ('originalSlope',rd,rv),('originalSecond',ra,re)]:
        top=np.argmax(abs(c),axis=1)
        info[key]=dict(bounds=magnitude(c,e,omega),index=top.tolist(),
                       atIndex=[float(c[i,j]) for i,j in enumerate(top)],
                       radiusAtIndex=[float(e[i,j]) for i,j in enumerate(top)],
                       at355=c[:,355].astype(float).tolist(),radius355=e[:,355].astype(float).tolist())
    result=dict(side=side,rootBracket=ROOT[side],positiveNodes=t.shape[0],
                exactPositiveToP4H1=np.asarray(np.sqrt(sq.sum(axis=0))*UP,dtype=float).tolist(),
                difference=info,choices=output,memberSHA=hashlib.sha256(path.read_bytes()).hexdigest())
    doc=out/(side+'-physical-turn-targets.json')
    doc.write_text(json.dumps(result,sort_keys=True,allow_nan=False)+'\n')
    tab={w:{k:[sum(b['h1Squared'][i] for b in bs)**.5 for i in range(2)]
            for k,bs in z.items()} for w,z in output.items()}
    summary={**result,'choices':tab}
    print('PHYSICAL_CAUCHY_DATA',json.dumps(summary,sort_keys=True),hashlib.sha256(doc.read_bytes()).hexdigest())


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('side',choices=('south','north'))
    for name in ('base','out'):ap.add_argument(name,type=Path)
    run(**vars(ap.parse_args()))
