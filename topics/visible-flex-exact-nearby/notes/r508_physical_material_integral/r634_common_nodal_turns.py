"""Two-end nodal responses retained through the signed meridional comparisons."""
import argparse
from fractions import Fraction as F
import hashlib
import io
import json
from pathlib import Path
from types import SimpleNamespace
import zipfile

import numpy as np
from material_terminal_centered_scalar import n,nn,w
from material_terminal_dyadic_blocks import pair
from material_terminal_merge_backward import close, inertia
from material_terminal_matched_source_merge import conditional, physical_budgets
from material_terminal_segment_backward import join
from material_terminal_selected_interface_gram import HIGH, LOW, SOURCE
from r623_ordered_turn_material_reactions import WINDOWS,ROOTS
from r623_negative_material_loads import MESH_SHA

N=355
PORT=357
SCALE=2**24
SHAPE=2**18
SPECS={
    -1:('3e4beff68058051bad2e65ba88b13fd73eafdd9e8fdaba82db0baf07273cdd82',LOW),
    1:('78be800954add562458962f961199fb15139ca9774ae280d3999c254a9684d04',HIGH)}
CENTRE='5876d560da7e4c0c1c876dc0b448f57e0a8745a661fa58024b2ad0b55db89d48'
ORDERS=('physical south 0..354','16 eta','curvature','physical north 0..354','G1','G2')


def digest(path):
    with Path(path).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()


def only(folder,name):
    items=list(folder.rglob(name))
    if len(items)!=1:raise ValueError((folder,name,len(items)))
    return items[0]


def frame(folder):
    file=only(folder,'center.npy')
    if digest(file)!=CENTRE:raise ValueError('different R611 physical order')
    c=np.load(file,allow_pickle=False)
    u,s,vt=np.linalg.svd(c,full_matrices=False)
    rot=np.rint((vt.T@u.T)*SCALE).astype(np.int64)
    if np.max(abs(rot))>SCALE or PORT*SCALE*SCALE>=2**63:raise ValueError('integer product range')
    g=rot.T@rot-np.eye(PORT,dtype=np.int64)*SCALE**2
    # No signed integer accumulation over a row of absolute values of g.
    err=max(map(sum,abs(g).astype(object)))/SCALE**2
    if err>=.0001:raise ValueError('computed polar rotation is inadmissible')
    return rot


def strip(path,side,old,first,end):
    with np.load(path,allow_pickle=False) as z:
        meta=json.loads(str(z['metadata']))
        signed=8 if side<0 else 0
        k=3 if old else 4
        p=4+signed+k
        if meta['which']!=side or meta['scale']!=6 or meta['table']!=SPECS[side][1]:
            raise ValueError('different signed enclosure')
        if old and (meta['sourceHashes']!=SOURCE or meta['sourceScale']!=2.**-38):
            raise ValueError('different presaved scalar panel')
        if (int(z['first']),int(z['end']))!=(first,end) or z['high'].shape!=(2*N+p,)*2 or z['gram'].shape!=(signed,signed):
            raise ValueError('incorrect panel size or cell extent')
        take=np.r_[np.arange(2*N+2+signed),2*N+p-2,2*N+p-1]
        active=np.r_[np.arange(2+signed),p-2,p-1]
        return (first,end,tuple(z[key][np.ix_(take,take)] for key in ('high','low')),z['left'],z['right'],
                float(z['inner']),z['port'][active],z['gram'],int(z['negative']))


def contract(states,W):
    if not states:raise ValueError('empty stretch')
    while len(states)>1:
        nxt=[]
        for i in range(0,len(states)-1,2):
            l,b,A,al,ar,ai,ap,ag,an=states[i]
            c,r,B,bl,br,bi,bp,bg,bn=states[i+1]
            if b!=c:raise ValueError('incomplete homogeneous stretch')
            G,e,nc,_=join(A,B,W(l),W(b),W(r),np.ones(len(ap)),5)
            nxt.append((l,r,G,al+e[N:2*N],br+e[2*N:3*N],max(ai,bi,float(max(ar+bl+e[:N]))),
                        ap+bp+e[3*N:],ag.astype(np.longdouble)+bg,bn+an+nc))
        if len(states)%2:nxt.append(states[-1])
        states=nxt
    return states[0]


def flank_sources(folder,side):
    out={}
    for path in folder.rglob('panel-manifest.json'):
        data=json.loads(path.read_text())
        if data['side']!=side:continue
        a,b=WINDOWS[side,data['wing']]
        e=ROOTS[data['wing']=='north']
        if [(r['first'],r['end']) for r in data['panels']]!=[(a,e),(e,e+1),(e+1,b)]:
            raise ValueError('invalid original order')
        for rec in data['panels']:
            f=path.parent/rec['member'];l=rec['first'];r=rec['end']
            if digest(f)!=rec['sha256'] or l in out:raise ValueError('duplicate or changed source flank')
            out[l]=(f,l,r)
    if len(out)!=6:raise ValueError('missing complete two-root flanks')
    return out


def five_stretches(root,side,nodes,W):
    archive=root/'old.zip'
    if digest(archive)!=SPECS[side][0]:raise ValueError('different parent segment set')
    flanks=flank_sources(root/'flanks',side)
    bounds=[0,1216,1217,3159,3160,4119]
    with zipfile.ZipFile(archive) as parent:
        paths={Path(x).name:x for x in parent.namelist()}
        manifest=json.loads(parent.read(paths['manifest.json']))
        if len(manifest)!=(53 if side<0 else 51) or any(r['side']!=side for r in manifest):
            raise ValueError('wrong old material cover')
        pieces=[]
        for rec in manifest:
            a,b=rec['first'],rec['end']
            if a<2032<b:continue
            match=next((w for w in ('south','north') if WINDOWS[side,w]==(a,b)),None)
            if match:
                e=ROOTS[match=='north']
                pieces+=[(*flanks[i],False) for i in (a,e,e+1)]
            else:
                pieces.append((rec,a,b,True))
        pieces.sort(key=lambda z:z[1])
        if pieces[0][1]!=0 or pieces[-1][2]!=len(nodes)-1 or any(p[2]!=q[1] for p,q in zip(pieces,pieces[1:])):
            raise ValueError('uncovered physical cell')
        for lo,hi in zip(bounds[:-1],bounds[1:]):
            states=[]
            for obj,a,b,old in pieces:
                if not (lo<=a<b<=hi):continue
                if old:
                    blob=parent.read(paths[str(obj['artifact'])+'.zip'])
                    if hashlib.sha256(blob).hexdigest()!=obj['zipSha256']:raise ValueError('different old piece')
                    with zipfile.ZipFile(io.BytesIO(blob)) as sub:
                        name,=[k for k in sub.namelist() if Path(k).name=='segment.npz']
                        data=sub.read(name)
                    if hashlib.sha256(data).hexdigest()!=obj['members'][name]['sha256']:raise ValueError('different numerical panel')
                    f=io.BytesIO(data)
                else:f=obj
                states.append(strip(f,side,old,a,b))
            result=contract(states,W)
            if result[:2]!=(lo,hi):raise ValueError('bad contraction')
            yield result


def install(state,side,rot,check,where):
    a,b,A,al,ar,inn,ap,g,neg=state
    q=8 if side<0 else 0
    p=4+q+PORT
    old=4+q
    idx=np.r_[np.arange(2*N+2+q),2*N+p-2,2*N+p-1]
    graph=[]
    for v in A:
        m=np.zeros((2*N+p,)*2);m[np.ix_(idx,idx)]=v;graph.append(m)
    # The numeric target is explicitly dyadic. Each matrix product below is
    # just a product of three bounded dyadics with <=61 significant bits.
    # The 80-bit long double input pair therefore represents it exactly.
    if a in ROOTS and b==a+1:
        assert np.finfo(np.longdouble).nmant>=63
        j=ROOTS.index(a)
        frac=np.longdouble(round((.246491674 if j==0 else .621699688)*SHAPE))/SHAPE
        mass=np.full(N,np.longdouble(round(2**-.5*SHAPE))/SHAPE);mass[0]=1
        turns=-np.eye(PORT,dtype=np.longdouble)[:N] if j==0 else np.asarray(rot[:N],dtype=np.longdouble)/SCALE
        if j==1 and side>0:turns=-turns
        k=slice(2*N+2+q,2*N+2+q+PORT)
        for end,wt in enumerate((1-frac,frac)):
            rows=slice(end*N,(end+1)*N)
            ext=pair(wt*mass[:,None]*turns/2)
            for gpart,x in zip(graph,ext,strict=True):
                gpart[rows,k]=x;gpart[k,rows]=x.T
    charges=np.zeros(p)
    charges[np.r_[np.arange(2+q),p-2,p-1]]=ap
    info=dict(which=side,scale=6,table=SPECS[side][1],sourceScale=1.,sourceHashes=[check])
    np.savez(where,high=graph[0],low=graph[1],left=al,right=ar,inner=inn,port=charges,gram=np.asarray(g,float),
             negative=neg,first=a,end=b,metadata=json.dumps(info))
    return where


def side_run(root,side,out):
    rot=frame(root/'center')
    check=hashlib.sha256(rot.tobytes()).hexdigest()
    weights=only(root/'weights','installed-weights.npz')
    if digest(weights)!='3b722cd74c8817af821c1a154a2fd195e2625374f7814d920f07c919e7a15231':raise ValueError('different meridian weights')
    with np.load(weights,allow_pickle=False) as s:nodes=s['nodes']
    bits=io.BytesIO();np.save(bits,nodes,allow_pickle=False)
    if hashlib.sha256(bits.getvalue()).hexdigest()!=MESH_SHA:raise ValueError('different nodal values')
    widths=np.diff(nodes)
    W=lambda i:np.asarray(((widths[i-1] if i else 0)+(widths[i] if i<len(widths) else 0))*w*(1+nn**2)/56,float)
    out.mkdir(exist_ok=True,parents=True)
    work=root/'five-nodal-pieces';work.mkdir(exist_ok=True)
    files=[install(z,side,rot,check,work/(str(z[0])+'.npz')) for z in five_stretches(root,side,nodes,W)]
    src=SimpleNamespace(cols=PORT,cut=np.zeros((2,N,PORT)),sha=[check],scale=1.)
    spec=dict(which=side,scale=6,table=SPECS[side][1])
    m,g,neg,field,port=close(side,files,np.c_[nodes[:-1],nodes[1:]],5,matched=(spec,src))
    hi=np.asarray(m,float)
    lo=np.array([[float(x-F(float(y))) for x,y in zip(a,b)] for a,b in zip(m,hi)])
    if any(F(float(h))+F(float(l))!=v for a,b,c in zip(hi,lo,m) for h,l,v in zip(a,b,c)):
        raise ValueError('inexact terminal storage')
    if neg!=(50588 if side<0 else 50585):raise ValueError('different full ordered inertia')
    np.savez_compressed(out/f'nodal-terminal-{side}.npz',hi=hi,lo=lo,gram=g,field=field,port=port,rot=rot,
                        negative=neg,order=np.array(ORDERS))
    print('NODAL_TERMINAL',side,'negative',neg,'field',field,'port',port.max(),flush=True)


def fraction_rows(frame):
    return [[F(float(x))+F(float(y)) for x,y in zip(a,b,strict=True)]
            for a,b in zip(frame['hi'],frame['lo'],strict=True)]


def symmetric_lower_spectrum(a,b):
    # This one symmetric form is a lower bound at both physical witness
    # corners. Its k-th largest eigenvalue gives a simultaneous guaranteed
    # signed subspace, even if the two endpoint eigenspaces differ.
    n=len(a)
    middle=[[((a[i][j]+b[i][j])/2) for j in range(n)] for i in range(n)]
    spread=max(sum(abs(a[i][j]-b[i][j])/2 for j in range(n)) for i in range(n))
    A=np.asarray(middle,float)
    if not np.array_equal(A,A.T):raise ValueError('asymmetric terminal data')
    scalar=max(sum(abs(F(float(A[i,j]))-middle[i][j]) for j in range(n)) for i in range(n))
    d,Q=np.linalg.eigh(A)
    if not np.isfinite(d).all() or not (np.max(abs(Q))<2):raise ValueError('invalid eigensystem witness')
    # Norms below use a common safe entrywise roundoff for each dense dot,
    # with room for multiplying, adding the sums, and underflow. The input
    # dyadics d,Q are only witnesses; no LAPACK eigenvalue is presumed exact.
    gamma=2.**-41
    def inf(x):return float(np.max(np.sum(abs(x),axis=1)))*(1+gamma)+1e-250
    def one(x):return inf(x.T)
    q=max(inf(Q),one(Q));ma=max(inf(A),one(A));dd=float(max(abs(d)))+1e-250
    qt=Q@Q.T-np.eye(n)
    orth=inf(qt)+gamma*(1+q*q)
    rr=A@Q-Q*d[None,:]
    resid=max(inf(rr),one(rr))+gamma*q*(ma+dd+1)
    # A- Q diag(d) Q^T = A(I-QQ^T)+(AQ-Q diag(d))Q^T.
    # Spectrum of Q diag(d) Q^T can be compared with diag(d) through
    # the polar part of Q: ||Q-U|| <= orth/(1+sqrt(1-orth)) <= orth.
    if orth>=.01:raise ValueError('poor orthogonality')
    error=(ma*orth+resid*(1+orth)+dd*orth*(2+orth))*(1+gamma)+1e-220
    envelope=(float(scalar+spread)+error)*(1+gamma)+1e-200
    low=np.nextafter(d-envelope,-np.inf)
    return low,dict(rounding=error,sharedEndpointRadius=float(spread),entryConversionRadius=float(scalar))


def before_witness(root):
    terminal=[]
    for side in (-1,1):
        f=only(root,f'nodal-terminal-{side}.npz')
        with np.load(f,allow_pickle=False) as z:terminal.append(dict(z))
    l,h=terminal
    if tuple(l['order'])!=ORDERS or tuple(h['order'])!=ORDERS or not np.array_equal(l['rot'],h['rot']):
        raise ValueError('different left/right frames')
    if int(l['negative'])!=50588 or int(h['negative'])!=50585:raise ValueError('different scalar inertia')
    reserve=F('4.79154174e-10')
    room=min(F('1.3e-9')-F('3e-10')-F(float(l['field'])),
             F('1.003e-7')-F('9e-8')-F(float(h['field'])))-F('3e-11')
    if min(room-reserve,(room-reserve)*F(49,100)-F('2.253431e-10')-F('4e-15'))<=0:
        raise ArithmeticError(('field reserve exhausted',float(room)))
    low,high=map(fraction_rows,(l,h))
    li=[0,1,10+PORT,11+PORT,3,5]+list(range(10,10+PORT))
    ui=[0,1,2+PORT,3+PORT,None,None]+list(range(2,2+PORT))
    sign=[1,1,-1,-1,0,0]+[-1]*PORT
    k=len(li)
    a=[[F() for _ in range(k)] for _ in range(k)]
    for i in range(k):
        for j in range(i+1):
            z=(low[li[i]][li[j]]+low[li[j]][li[i]])/2
            if ui[i] is not None and ui[j] is not None:
                z-=sign[i]*sign[j]*(high[ui[i]][ui[j]]+high[ui[j]][ui[i]])/2
            a[i][j]=a[j][i]=z
        a[i][i]-=F(float(l['port'][li[i]]))
        if ui[i] is not None:a[i][i]-=F(float(h['port'][ui[i]]))
    for i,fee in enumerate(physical_budgets()):a[i][i]-=2*fee
    # Direct southern parameter observations and dual northern constraint
    # data are independent original active slots, with no half scaling.
    rot=l['rot']
    for j in range(PORT):
        extra=(-int(j==N),-int(j==N+1),F(int(rot[N,j]),SCALE),F(int(rot[N+1,j]),SCALE))
        for i,v in enumerate(extra):a[i][6+j]+=v;a[6+j][i]+=v
    g=l['gram']
    if max(abs(g).flat)>=.01:raise ArithmeticError('changed signed witness scale')
    for i,j in enumerate((1,3),4):
        a[i][i]-=F('1.0002e-10')
        for t,y in enumerate((1,3),4):
            a[i][t]-=F(3,35)*(F(float(g[j,y]))+F(float(g[y,j])))
    a[4][4]-=(F('5.73401e-7')+F('1.648946e-8'))/35
    a[5][5]-=(F('5.47765e-7')+F('1.557460e-8'))/35
    e=(F('5.60167e-7')+F('1.601156e-8'))/35+F('2e-16')
    phys,t=conditional(a,4)
    if inertia(phys)!=1:raise ArithmeticError('different four-port inertia')
    return l,h,rot,phys,t,e


def joint(root,out):
    l,h,rot,phys,t,e=before_witness(root)
    both=[]
    for sig in (-1,1):
        ss=[row.copy() for row in t]
        ss[0][1]+=sig*e;ss[1][0]+=sig*e
        wit,ext=conditional(ss,2)
        if inertia(wit)!=0 or min(wit[0][0],wit[1][1])<=0:
            raise ArithmeticError('indefinite actual witness endpoint')
        both.append(ext)
    if 8773825+int(l['negative'])-int(h['negative'])+inertia(phys)-2!=8773827:
        raise ArithmeticError('changed full dilation index')
    spectrum,stats=symmetric_lower_spectrum(*both)
    out.mkdir(exist_ok=True,parents=True)
    np.savez_compressed(out/'common-nodal-spectrum.npz',lower=spectrum,rot=rot,
              corners=np.asarray(both,dtype=float),order=np.asarray(ORDERS))
    stat=dict(target='entire signed B4, dyadic two-node physical read on each original turning cell',
        eigenvaluesAboveZero=int(np.sum(spectrum>0)),minimum=float(spectrum[0]),maximumLower=float(spectrum[-1]),
        dyadicShapeDenominator=SHAPE,dyadicRotationDenominator=SCALE,
        referenceMatrix=CENTRE,counts=[int(l['negative']),int(h['negative'])],**stats)
    (out/'common-nodal-spectrum.json').write_text(json.dumps(stat,indent=2,allow_nan=False)+'\n')
    print('COMMON_NODAL_SPECTRUM',json.dumps(stat,allow_nan=False),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('action',choices=['side','join'])
    p.add_argument('root',type=Path);p.add_argument('out',type=Path);p.add_argument('--side',type=int,choices=[-1,1])
    z=p.parse_args()
    if z.action=='side':side_run(z.root,z.side,z.out)
    else:joint(z.root,z.out)
