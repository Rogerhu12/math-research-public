"""Three signed material responses on the complete 25-mode meridian."""
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path
import numpy as np
from scipy.linalg import solve_banded

notes=Path(__file__).resolve().parent
directory=Path(sys.argv[1]).resolve()
prefix="2026-12-07-e68bc6c3-"
stage=sys.argv[2]

def pinned(name, sha):
    blob=(notes/name).read_bytes()
    if hashlib.sha1(b"blob "+str(len(blob)).encode()+b"\0"+blob).hexdigest()!=sha:
        raise ValueError("unexpected source "+name)
    return blob.decode()

def select_means():
    # Build only the end maps. The radial blocks already have signed directed
    # means on this very nodal mesh, including the independent two columns.
    name="2026-12-06-e68bc6c3-R487-low-schur-select-directions.mjs"
    src=(notes/name).read_text()
    src=src[:src.index(' const raw=new Float64Array')]+src[src.index(' const V=mobiusCosineMatrix'):]
    src=src[:src.index(' const bytes=Buffer.from')]+"""
 writeFileSync(join(directory,'physical25-caps.json'),JSON.stringify({ports,state:packet.stateSha256}));
}
const cache=process.argv[2], dir=process.argv[3];
selectPhysicalDirections(readVerifiedPhysicalCache(cache,'089fa830ef42879b586536363984511fa62add8085d2d076d5bc77e562953cfb'),dir,{angles:256,capModes:32,m:24});
"""
    with tempfile.NamedTemporaryFile(suffix='.mjs',mode='w',dir=notes) as tmp:
        tmp.write(src);tmp.flush()
        subprocess.run(['node','--max-old-space-size=4000',tmp.name,directory/'physical-input.v8',directory],check=True)

def price_or_stream():
    # The signed load and pointwise operator data must be paired at every
    # common subinterval to act on the three new continuous quintics.
    name=prefix+'R565-sixteen-negative-particular.py'
    src=pinned(name,'5593c67c4f5848c8a2868d7505b588d41a559dfd')
    for old,new in [('e=16,','e=25,'),('O=2,M=30,half=256','O=2,M=48,half=256'),
            ('8,31,4','8,49,4'),('len(fm),16,8','len(fm),25,8'),
            ('range(8)])','range(17)])'),('newton-m15.npy','newton-m24.npy'),
            ('fn(15,head','fn(24,head'),('1987.763','28062.982'),('TRUE_SIXTEEN_PARTICULAR','TRUE_TWENTY_FIVE_PARTICULAR')]:
        if old not in src: raise ValueError(old)
        src=src.replace(old,new)
    exec(compile(src,str(notes/name),'exec'),{'__file__':str(notes/name),'__name__':'__main__'})

def select():
    head=json.loads((directory/'directional-head.json').read_text())
    caps=json.loads((directory/'physical25-caps.json').read_text())
    if head['state']!=caps['state'] or head['state']!='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203':raise ValueError('state mismatch')
    grid=np.asarray(head['grid']);h=np.diff(grid);ng=len(grid);ne=ng-1;e=25;n=ng*e;w=2*e-1
    meta=json.loads((directory/'moment-inertia.json').read_text())
    if meta['m']!=24 or meta['cells']!=19601 or ng!=19602 or meta['columnsPerElement']!=2075:raise ValueError('moment format')
    elements=np.memmap(directory/'certified-moments.bin',mode='r',dtype='<f8',shape=(ne,2075))
    # The complete element center in nodal coordinates, retaining the
    # orientation of the mixed coefficient in the lower off-diagonal block.
    A=np.zeros((2*w+1,n),order='F')
    columns=np.zeros((ng,e,2));modes=np.arange(e)
    for start in range(0,ne,96):
        end=min(ne,start+96);ind=np.arange(start,end);H=h[ind,None,None];row=elements[start:end]
        ss,sa,aa=row[:,:3*e*e].reshape(-1,3,e,e).transpose(1,0,2,3)
        d=ss/H; a=aa*(H/4); b=(sa+sa.transpose(0,2,1))/2; c=(sa.transpose(0,2,1)-sa)/2
        ll=-d-a+b;rr=-d-a-b;rl=d-a+c
        for i in range(e):
            for j in range(e):
                idx=e*ind+j; off=i-j
                A[w+off,idx]+=ll[:,i,j];A[w+off,idx+e]+=rr[:,i,j]
                A[w+e+off,idx]+=rl[:,i,j]
                A[w-e-off,e*(ind+1)+i]+=rl[:,i,j]
        param=row[:,3*e*e+4*e:].reshape(-1,2,e,2);flux,val=param.transpose(1,0,2,3)
        columns[start:end]+=H*val/2-flux;columns[start+1:end+1]+=H*val/2+flux
    for side,p in enumerate(caps['ports']):
        v,normal,jac=(np.asarray(p[k]) for k in ('v','p','J'));q=np.arange(len(v));j=modes[:,None]
        dif=abs(j-q);summ=j+q;rad=np.asarray(p['radial']);mix=np.asarray(p['mixed'])
        D=.5*(rad[dif]+rad[summ]);B=-1.5*q*(mix[summ]+np.sign(q-j)*mix[dif])
        sign=1 if side else -1; cap=sign*(D@jac[:,:e]+B[:,:e]);node=ng-1 if side else 0
        for i in range(e):A[w+i-modes,node*e+modes]+=cap[i]
        columns[node,:,0]+=sign*(D@(2*p['mass']*(normal-jac@v)))
    base=json.loads((notes/(prefix+'R487-continuous-green-and-signed-forcing-receipt.json')).read_text())
    north=json.loads((notes/(prefix+'R487-final-radius-cap-source-receipt.json')).read_text())
    lo=np.asarray(json.loads((directory/'specific-load-head.json').read_text()))
    force=np.memmap(directory/'specific-load.bin',mode='r',dtype='<f8',shape=(len(lo),25,8))
    # observeLoad writes in subdivision traversal order. Sort only the clock
    # lookup; retain the row IDs of the matching polynomial data on disk.
    order=np.argsort(lo[:,0],kind='stable')
    ordered=lo[order,:2]
    if (np.any(ordered[:,1]<=ordered[:,0]) or
            np.any(ordered[:-1,1]!=ordered[1:,0]) or
            grid[0]!=ordered[0,0] or grid[-1]!=ordered[-1,1]):
        raise ValueError('forcing panels do not cover the material interval')
    overlay=np.unique(np.r_[grid,ordered[:,0],ordered[-1,1]])
    l,r=overlay[:-1],overlay[1:]
    parent=np.searchsorted(grid,l,side='right')-1
    child=order[np.searchsorted(ordered[:,0],l,side='right')-1]
    if np.any(r>lo[child,1]) or np.any(r>grid[parent+1]):
        raise ValueError('source cell crosses an integration panel')
    load=np.zeros((ng,e))
    # Four-point Gauss integration of degree-six source times a linear nodal
    # test is exact for the centers. The rigorous check below uses all remainder radii.
    nodes,weights=np.polynomial.legendre.leggauss(4)
    for z,wt in zip(nodes,weights):
        tau=(l+r)/2+z*(r-l)/2
        t=(2*tau-lo[child,0]-lo[child,1])/(lo[child,1]-lo[child,0])
        y=np.asarray(force[child,:,6]).copy()
        for k in range(5,-1,-1):y=y*t[:,None]+force[child,:,k]
        y*=((r-l)*wt/2)[:,None]
        coord=(tau-grid[parent])/h[parent]
        np.add.at(load,parent,y*(1-coord)[:,None]);np.add.at(load,parent+1,y*coord[:,None])
    for side,(key,rows) in enumerate((('south',base['parts']['signedForcing']['completeLowWithSignedCaps']['rows']),('north',north['rows']))):
        for j,r in enumerate(rows):load[-1 if side else 0,j]+=(int(r[key]['loQ128'])+int(r[key]['hiQ128']))/2**129
    rhs=np.zeros((n,5),order='F');rhs[:,0]=-load.ravel();rhs[0,1]=1;rhs[n-e,2]=1
    rhs[:,3:]=columns.reshape(n,2)/np.array([16,1])
    X=solve_banded((w,w),A,rhs,overwrite_ab=True,overwrite_b=True,check_finite=False)
    ga=np.zeros((2,n));ga[0,0]=1;ga[0,n-e]=-1
    ga[1,head['anchor']*e+modes[1:]]=(1-.43**2)*modes[1:]*.43**(modes[1:]-1)
    small=ga@X;target=np.zeros((2,3));target[:,0]=[4.418e-16,8.746e-17]
    params=np.linalg.solve(small[:,3:],small[:,:3]-target)
    result=np.vstack((X[:,:3]-X[:,3:]@params,params)).astype('<f8')
    for k,name in enumerate(['negative-newton-nodes.bin','unit-polar-0.bin','unit-polar-1.bin']):
        result[:,k].tofile(directory/name)
        print('DESIGNED_RESPONSE',name,hashlib.sha256(result[:,k].tobytes()).hexdigest(),flush=True)

if stage=='ports':select_means()
elif stage=='select':select()
elif stage in ('stream','validate'):price_or_stream()
else:raise ValueError(stage)
