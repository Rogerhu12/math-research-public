"""Evaluate the original R607 phase functional on eight complete material P6 responses."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
UP=1.0000001
TINY=1e-110
EXPECTED=['normal forward','normal reverse','transpose forward','transpose reverse',
          'normal unit mean gauge','normal unit amplitude gauge','transpose unit scaled metric','transpose unit curvature']
def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def cards(path,member):
    result={}
    for f in path.rglob(member):
        with np.load(f,allow_pickle=False) as z:
            a,b=int(z['first']),int(z['end'])
        if a in result or b<=a:raise ValueError('duplicate source range')
        result[a]=(b,f)
    if len(result)!=4:raise ValueError(('incomplete four physical arcs',member,len(result)))
    bounds=sorted(result);end=1216
    for a in bounds:
        if a!=end:raise ValueError('phase clock gap')
        end=result[a][0]
    if end!=3160:raise ValueError('missing one of the real roots')
    return result

def main(fields,original,refined,out):
    prior=cards(original,'actual-field-phase.npz');new=cards(refined,'recentered-phase-squares.npz')
    if {k:v[0] for k,v in prior.items()}!={k:v[0] for k,v in new.items()}:raise ValueError('changed negative-band ranges')
    meta=json.loads((fields/'part.json').read_text());lo,hi=int(meta['first']),int(meta['end'])
    if meta['names']!=EXPECTED or meta['kind']!=['normal']*2+['transpose']*2+['normal']*2+['transpose']*2:
        raise ValueError('wrong material solve')
    names=['nodes.npy','values.npy','interiors.npy','weak-actions.npz','parameters.npy']
    for n in names:
        if digest(fields/n)!=meta['files'][n]:raise ValueError('modified physical response: '+n)
    nodes=np.load(fields/'nodes.npy',allow_pickle=False)
    # The first two local weak rows are the adjacent traces. The remaining
    # five shapes are the stored original integrated Legendre coefficients.
    ends=np.load(fields/'values.npy',allow_pickle=False,mmap_mode='r')
    bubbles=np.load(fields/'interiors.npy',allow_pickle=False,mmap_mode='r')
    with np.load(fields/'weak-actions.npz',allow_pickle=False) as q:E=q['energy']
    if (E.shape!=(hi-lo,3,8) or np.min(E)<0 or bubbles.shape!=(hi-lo,5,355,8)
       or ends.shape!=(hi-lo+1,355,8) or not np.all(np.diff(nodes)>0)):raise ValueError('incomplete meridian')
    center=np.zeros(8);absrow=center.copy();arith=center.copy();geo=np.zeros((3,8))
    save=[];header=[];constC=constA=constModel=constPhysical=0.
    for a,(b,f) in sorted(prior.items()):
        L=max(a,lo);R=min(b,hi)
        if R<=L:continue
        with np.load(f,allow_pickle=False) as z,np.load(new[a][1],allow_pickle=False) as m:
            row=z['body'];err=z['arithmetic'];old=z['coefficientL2Squared'];fine=m['coefficientL2Squared']
            xn=z['nodes'];yn=m['nodes']
            # Original receipts either carry all 4120 nodes or the complete
            # local arc. Each comparison below uses actual floating node bits.
            def local(x):
                if len(x)==4120:return x[L:R+1]
                if len(x)==b-a+1:return x[L-a:R-a+1]
                raise ValueError(('unrecognized phase node array',len(x)))
            if not (row.shape==(b-a,7,355) and err.shape==row.shape and old.shape==fine.shape==(b-a,3)
                    and np.array_equal(local(xn),nodes[L-lo:R-lo+1]) and
                    np.array_equal(local(yn),nodes[L-lo:R-lo+1]) and np.min(err)>=0 and np.min(old)>=0 and np.min(fine)>=0):
                raise ValueError('mismatched actual physical phase arrays')
            for i in range(L,R,16):
                j=min(R,i+16);li,ri=i-lo,j-lo;sl=slice(i-a,j-a)
                x=np.concatenate((ends[li:ri,None],ends[li+1:ri+1,None],bubbles[li:ri]),axis=1)
                weights=np.minimum(old[sl],fine[sl]);g=np.sqrt(weights[:,:,None]*E[li:ri])*UP+TINY
                c=np.einsum('esn,esnj->ej',row[sl],x,optimize=True)
                ac=np.einsum('esn,esnj->ej',abs(row[sl]),abs(x),optimize=True)
                ae=np.einsum('esn,esnj->ej',err[sl],abs(x),optimize=True)
                center+=c.sum(axis=0);absrow+=ac.sum(axis=0);arith+=ae.sum(axis=0);geo+=g.sum(axis=0)
                # In the actual constant material Fourier coordinate the two
                # linear endpoint shapes sum to one on every original cell.
                constC+=np.sum(row[sl,:2,0]);constA+=np.sum(abs(row[sl,:2,0]))
                constModel+=np.sum(err[sl,:2,0])
                constPhysical+=np.sum(np.sqrt(weights[:,2]*np.diff(nodes[li:ri+1])))*UP+TINY
                save.append(np.concatenate((c[:,None,:],ac[:,None,:],ae[:,None,:],g),axis=1))
            header.append(dict(first=L,end=R,original=digest(f),recentered=digest(new[a][1])))
    A=np.concatenate(save,axis=0)
    if len(A)!=max(0,min(hi,3160)-max(lo,1216)) or not np.isfinite(A).all():raise ValueError('incomplete observation')
    fee=(arith+5e-10*absrow+geo.sum(axis=0))*UP+TINY
    out.mkdir(parents=True,exist_ok=True);dest=out/(meta['side']+'-eight-scalar-phase.npz')
    np.savez_compressed(dest,first=max(lo,1216),end=min(hi,3160),allRows=A,center=center,radius=fee,
                       positiveArithmetic=arith,assemblyMagnitude=absrow,physicalComponents=geo,
                       constantPhase=np.array([constC,constA,constModel,constPhysical]),
                       fullMaterialBounds=nodes[[0,-1]],originalParameter=np.load(fields/'parameters.npy',allow_pickle=False),names=EXPECTED)
    receipt=dict(side=meta['side'],center=center.tolist(),radius=fee.tolist(),physical=geo.tolist(),
                 originals=header,output=digest(dest),response=meta['files'])
    dest.with_suffix('.json').write_text(json.dumps(receipt,sort_keys=True)+'\n')
    print('MEASURED_MATERIAL_PHASE_HALF',json.dumps(receipt,sort_keys=True),flush=True)

def merge(root,out):
    zs=[np.load(next(root.rglob(side+'-eight-scalar-phase.npz')),allow_pickle=False) for side in ('south','north')]
    a,b=zs
    if (a['first']!=1216 or a['end']!=b['first'] or b['end']!=3160 or not np.array_equal(a['originalParameter'],b['originalParameter'])
        or list(a['names'])!=EXPECTED or list(b['names'])!=EXPECTED):raise ValueError('incomplete two-sided observation')
    c=a['center']+b['center'];e=(a['radius']+b['radius']+2e-13*(abs(a['center'])+abs(b['center'])))*UP+TINY
    result=dict(names=EXPECTED,signed=c.tolist(),radius=e.tolist(),parameters=a['originalParameter'].tolist(),
                lower=(c-e-2e-14*abs(c)).tolist(),upper=(c+e+2e-14*abs(c)).tolist(),
                scope='Full scalar phase row in cycles on the eight registered P6 trial fields. Direct metric and compact-control columns remain separate.')
    cc=a['constantPhase'];dd=b['constantPhase']
    k=float(cc[0]+dd[0]);rr=((cc[1]+dd[1])*6e-10+sum(cc[2:])+sum(dd[2:]))*UP+TINY
    al,ar=a['fullMaterialBounds'];bl,br=b['fullMaterialBounds']
    if ar!=bl:raise ValueError('different material endpoint')
    from fractions import Fraction
    size=Fraction(float(br))-Fraction(float(al))
    constantLow=float(np.nextafter(k-rr,-np.inf));constantHigh=min(-.00035311938,float(np.nextafter(k+rr,np.inf)))
    if constantLow>constantHigh:raise ArithmeticError('signed constant phase contradicts the independent one-sided integral')
    result['constantScalar']=dict(signed=k,lower=constantLow,upper=constantHigh,rawCardRadius=rr,independentUpper=-.00035311938,
        physicalValue=cc[3]+dd[3],arithmeticModel=cc[2]+dd[2],assemblyMagnitude=cc[1]+dd[1],
        materialH1SquaredExact=str(size),materialH1Upper=(np.sqrt(float(size))*(1+1e-14)+TINY),
        physicalOuterGauges=[0,0],otherControls=[0,0,0],
        scope='Both genuine regular polar Dirichlet continuations of the constant material field. Reported H1 is the original material meridian norm.')
    out.mkdir(parents=True,exist_ok=True);(out/'eight-physical-scalar-phase-actions.json').write_text(json.dumps(result,sort_keys=True)+'\n')
    print('EIGHT_ORIGINAL_SCALAR_PHASE_ACTIONS',json.dumps(result,sort_keys=True),flush=True)

if __name__=='__main__':
    import sys
    if sys.argv[1]=='merge':
        merge(Path(sys.argv[2]),Path(sys.argv[3]))
    else:
        p=argparse.ArgumentParser()
        for name in ('fields','original','refined','out'):p.add_argument(name,type=Path)
        main(**vars(p.parse_args()))
