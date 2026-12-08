"""Recover the seven physical shape observations of a complete meridian element."""
import argparse
import json
from fractions import Fraction as F
from pathlib import Path

import numpy as np

from material_terminal_centered_scalar import LD, cell, n, nn, w
from material_terminal_dyadic_blocks import U, mag, sym
from material_terminal_joint_radial_border import JointColumns
from material_terminal_load_budget import prepare, radial_file
from material_terminal_matched_endpoint import read_weight
from material_terminal_matched_segment import comparison_columns
from material_terminal_moments import Bank, MomentMeridian
from material_terminal_segment_backward import add_block, charge, elem, pivot
from material_terminal_selected_interface_gram import EPS, HIGH, LOW, UP, angular_max, selected
from material_terminal_selected_segment_exteriors import Exterior, Panel, save_exterior
from material_terminal_wave_energy import digest

SAMPLES = [F(i,16) for i in (0,1,4,8,12,15,16)]
ORDER = (6,5,4,3,2,0,1)


def shapes(x):
    t=2*x-1
    p=[F(1),t]
    for k in range(2,7):
        p.append(((2*k-1)*t*p[-1]-(k-1)*p[-2])/k)
    a=[1-x,x]+[(p[k]-p[k-2])/(2*k-1) for k in range(2,7)]
    if any(F(float(v))!=v for v in a):
        raise ValueError('nondyadic observation')
    return np.array(a,float)


def open_graph(root,side,i):
    spec=json.loads((root/f'manifest-{side}.json').read_text())
    entry=next(e for e in spec['segments'] if e[0]<=i<e[1])
    l,r,name,sha=entry[:4]
    path=root/name
    if digest(path)!=sha:
        raise ValueError('different exterior graph')
    p=spec['ports']
    result=[]
    with np.load(path,allow_pickle=False) as z:
        ix=np.tril_indices(n+p)
        for k in range(2):
            matrices=[]
            for slot in ('high','low'):
                M=np.zeros((n+p,n+p))
                M[ix]=z[slot][k]
                M[(ix[1],ix[0])]=M[ix]
                matrices.append(M)
            result.append(Exterior(tuple(matrices),z['trace'][k],float(z['inner'][k]),
                                   z['ports'][k],int(z['negative'][k])))
    return l,r,result,np.asarray(spec['gram'],float)


def advance(front,part,north,W):
    p=len(part.ports)
    l,r=(part.right,part.left) if north else (part.left,part.right)
    old,new=(part.trace_right,part.trace_left) if north else (part.trace_left,part.trace_right)
    ix=np.r_[np.arange(n,2*n),np.arange(n),np.arange(2*n,2*n+p)] if north else np.arange(2*n+p)
    matrix=tuple(x[np.ix_(ix,ix)] for x in part.matrix)
    ww=np.r_[W(l),W(r),np.ones(p)]
    rows=np.zeros(len(ww))
    attach=np.r_[np.arange(n),np.arange(2*n,2*n+p)]
    add_block(matrix,attach,front.matrix,ww,rows)
    mat,err,neg,_=pivot(matrix,ww,False,5)
    rows+=err
    return Exterior(mat,new+rows[n:2*n],max(part.inner,front.inner,float(np.max(front.trace+old+rows[:n]))),
                    front.ports+part.ports+rows[2*n:],front.negative+part.negative+neg)


def raw_material(o,rd):
    side=o.which
    if digest(o.clock)!='f829db475b1b531ef816e2b79c27a88583d839a6d97ab6fc852801f5b9ea528d' or digest(o.local)!=(LOW if side<0 else HIGH):
        raise ValueError('different physical field')
    if digest(o.midpoint)!='7f5a394173eecb0a890d3274d69e83fc7491c33fc8bcc2f48122a373b3ce89a0':
        raise ValueError('different all-radial majorant')
    bank=Bank(o.bank,o.clock,o.head,None,o.low_border,o.high_border)
    a=np.array([json.loads(line) for line in o.local.read_text().splitlines()])
    aux,_,_=prepare(bank,lambda l,r:np.max(a[(a[:,0]<r)&(a[:,1]>l),2:],axis=0),rd)
    floors=np.array([1e-10,1e-10,1e-9])
    field=(aux-floors+1e-21)/1.05*(1+1e-9)
    aux=(1.05*field+floors+(1e-9 if side<0 else 1e-7)+3e-10)*(1+1e-9)
    if side<0:
        if digest(o.zero)!='4803043f45da4f3596873e26dcea2c49ad09ee39d129059e1196d4a7953b4308':
            raise ValueError('different two signed tests')
        qc=JointColumns(rd,o.trace,o.inside,field,6)
        mid=read_weight(o.midpoint,b'MIDN0001',23,rd).reshape(-1,7,3)*1.125*(1+1e-10)
        zero=read_weight(o.zero,b'ZTEST001',4,rd)*1.125*(1+1e-10)
    model=MomentMeridian(354,6)
    def build(i):
        l,r=rd[i,:2]
        raw=None
        if side<0:
            j=np.searchsorted(qc.end,i,side='right')
            start=qc.end[j-1] if j else 0
            raw=np.concatenate((qc.val[i:i+2],qc.groups[j][i-start]))
        blocks,cols,_=cell(bank,model,l,r,side,aux[i],field[i],
                          raw[:,:,[1,3]] if side<0 else None,
                          mid[i] if side<0 else None,zero[i] if side<0 else None)
        if side<0:
            special,_=comparison_columns(raw,field[i],LD(r)-LD(l))
            cols=[tuple(np.c_[u[:,:2],v[:,[1,3]]] for u,v in zip(x,y)) for x,y in zip(cols,special)]
        else:
            cols=[tuple(u[:,:2] for u in x) for x in cols]
        return blocks,cols
    return build,bank.head['grid'][bank.head['anchor']]


def anchored(mat,idx,pcol):
    j=np.arange(n)
    v=(1-.43**2)*j*.43**np.maximum(0,j-1)
    mat[0][idx,pcol]+=v
    mat[0][pcol,idx]+=v


def witnessed(blocks,cols,ww,p,front,back,is_anchor,x):
    size=7*n+p+n
    M=(np.zeros((size,size)),np.zeros((size,size)))
    weights=np.r_[ww,np.ones(n)]
    for i,a in enumerate(ORDER):
        s=slice(i*n,(i+1)*n)
        for j,b in enumerate(ORDER):
            t=slice(j*n,(j+1)*n)
            for word in (0,1):
                M[word][s,t]=blocks[a][b][word]
        for word in (0,1):
            t=slice(7*n,7*n+p-2)
            M[word][s,t]=cols[a][word]
            M[word][t,s]=cols[a][word].T
        j=np.arange(n)
        M[0][i*n+j,7*n+p+j]=M[0][7*n+p+j,i*n+j]=EPS*shapes(x)[a]
    if is_anchor:
        anchored(M,5*n+np.arange(n),7*n+p-1)
    rows=charge((abs(M[0]-M[0].T)+abs(M[1]-M[1].T))*.5+60*U**2*mag(M),weights)
    M=sym(M)
    for first,env in ((5*n,front),(6*n,back)):
        attach=np.r_[np.arange(first,first+n),np.arange(7*n,7*n+p)]
        add_block(M,attach,env.matrix,weights,rows)
        rows[first:first+n]+=env.trace
        rows[7*n:7*n+p]+=env.ports
    neg=front.negative+back.negative
    for k in range(7):
        M,e,count,_=pivot(M,weights[k*n:],k<5,5)
        rows[k*n:]+=e
        neg+=count
    field=UP*max(front.inner,back.inner,float(np.max(rows[:7*n])))
    return M,rows[7*n:]*UP,field,neg


def produce(o):
    rd=radial_file(o.radial)
    nodes=np.r_[rd[:,0],rd[-1,1]]
    h=np.diff(nodes)
    def W(i):
        width=(h[i-1] if i else 0)+(h[i] if i<len(h) else 0)
        return np.asarray(width*w*(1+nn**2)/56,float)
    p=6 if o.which<0 else 4
    first,end,(left,right),gram=open_graph(o.exterior,o.which,o.target)
    stop=min(end,o.target+o.count)
    build,anchor=raw_material(o,rd)
    panels=[]
    cache={}
    def weights(i):
        return np.r_[np.concatenate([4*w/(h[i]*(2*k-1)) for k in ORDER[:5]]),
                     W(i),W(i+1),np.ones(p)].astype(float)
    for i in range(first,end):
        blocks,cols=build(i)
        if o.target<=i<stop and stop-o.target<=2:
            cache[i]=(blocks,cols)
        E,e,_=elem(blocks,cols,weights(i),p,5)
        if nodes[i]==anchor:anchored(E,np.arange(n),-1)
        panels.append(Panel(i,i+1,E,e[5*n:6*n],e[6*n:7*n],float(np.max(e[:5*n])),e[7*n:],0))
    backs={}
    for i in range(end-1,o.target-1,-1):
        if i<stop:backs[i]=right
        if i>o.target:right=advance(right,panels[i-first],True,W)
    o.out.mkdir(exist_ok=True,parents=True)
    for i in range(first,stop):
        if i>=o.target:
            blocks,cols=cache.pop(i) if i in cache else build(i)
            save_exterior(o.out/f'element-exteriors-{o.which}-{i}.npz',left,backs[i],p)
            # Keep the uncondensed form for later pressure and angular observables.
            if o.retain_raw:
                raw={}
                for a in range(7):
                    for b in range(a,7):
                        for word,T in enumerate(blocks[a][b]):
                            raw[f'B{a}{b}-{word}']=T
                    for word,T in enumerate(cols[a]):
                        raw[f'coupling{a}-{word}']=T
                np.savez_compressed(o.out/f'uncondensed-{o.which}-{i}.npz',**raw,
                                    weights=weights(i),nodes=nodes[i:i+2],anchor=nodes[i]==anchor)
            for k,x in enumerate(SAMPLES):
                M,pe,field,neg=witnessed(blocks,cols,weights(i),p,left,backs[i],nodes[i]==anchor,x)
                np.savez_compressed(o.out/f'graph-{o.which}-{i}-{k}.npz',high=M[0],low=M[1],
                                    ports=pe,field=field,gram=gram,negative=neg,width=h[i],point=float(x))
        if i+1<stop:left=advance(left,panels[i-first],False,W)
    print('UNCONDENSED_MATERIAL_ELEMENT',o.which,o.target,stop,flush=True)

def price(o):
    result=[]
    o.out.mkdir(exist_ok=True,parents=True)
    for i in range(o.target,o.target+o.count):
        samples=[]
        for k,x in enumerate(SAMPLES):
            fields=[]
            for side in (-1,1):
                paths=list(o.exterior.rglob(f'graph-{side}-{i}-{k}.npz'))
                if len(paths)!=1:raise ValueError(('missing scalar observation',side,i,k))
                with np.load(paths[0],allow_pickle=False) as z:
                    if float(z['point'])!=float(x):raise ValueError('different radial observation')
                    width=float(z['width'])
                    fields.append(((z['high'],z['low']),z['ports'],float(z['field']),z['gram'],int(z['negative'])))
            L,H=fields
            K=[selected(L,H,s) for s in (-1,1)]
            reserve=4.79154174e-10
            margin=.49*(min(1.3e-9-3e-10-L[2],1.003e-7-9e-8-H[2])-3e-11)
            shift=margin-.49*reserve-2.253431e-10-4e-15
            if shift<=0:
                smaller=2.43e-10
                shift+=.49*(reserve-smaller)
                reserve=smaller
            if shift<=0:raise ArithmeticError(('no common source shift',i,k,shift))
            maxima=[]
            for b in ('0','.0009','.00225','.005'):
                band=[]
                for d in range(3):
                    ordinary=float(np.sqrt(np.sum((nn**d*np.cosh(float(b)*nn))**2/(w*np.sqrt(1+nn**2)))))*1.00001
                    diagonal=max(angular_max(C,b,d) for C in K)
                    scalar=2.241009e-20*min(2.533*4094536292*ordinary,diagonal/np.sqrt(shift))
                    # The test observes the retained projection at an interior time.
                    band.append(float((2.533*1.66906e-13*ordinary+2.27989e-13*np.sqrt(4.79154174e-10/reserve)*diagonal+scalar)*UP))
                maxima.append(band)
            samples.append(maxima)
        values=np.asarray(samples)
        complete=np.zeros((4,3))
        grid=256
        for m in range(grid):
            a,b=F(m,grid),F(m+1,grid)
            # Product enclosures for the seven degree-six cardinal polynomials.
            coeff=np.ones(7)
            for k,x in enumerate(SAMPLES):
                bound=F(1)
                for v in SAMPLES:
                    if v!=x:bound*=max(abs(a-v),abs(b-v))/abs(x-v)
                coeff[k]=float(bound)*UP
            complete=np.maximum(complete,np.einsum('k,kbd->bd',coeff,values)*UP)
        nodal=complete.copy()
        sigma=9.4384e-12
        for bi,strip in enumerate((0.,.0009,.00225,.005)):
            for d in range(3):
                z=float(np.sqrt(width*.027993005*np.sum((nn**d*np.cosh(strip*nn))**2/w)))*1.00001
                gamma=z*np.sqrt(306/.0998)
                complete[bi,d]+=UP*(1.66906e-13*z+2.27989e-13*gamma+2.241009e-20*gamma/np.sqrt(sigma))
        if not np.all(np.isfinite(complete)):raise ValueError('nonfinite whole element')
        record=dict(element=i,width=width,samples=values.tolist(),retained=nodal.tolist(),
                    continuous=(complete*UP).tolist())
        result.append(record)
        print('COMPLETE_ANGULAR_MERIDIAN_ELEMENT',i,json.dumps(record['continuous']),flush=True)
    (o.out/'whole-element-prices.json').write_text(json.dumps(result)+'\n')


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('operation',choices=['produce','price'])
    for key in ('clock','head','local','radial','midpoint','exterior','trace','zero','out'):
        cli.add_argument('--'+key,type=Path,required=key in ('exterior','out'))
    for key in ('bank','low-border','high-border','inside'):
        cli.add_argument('--'+key,type=Path,action='append')
    cli.add_argument('--which',type=int,choices=(-1,1))
    cli.add_argument('--target',type=int,required=True)
    cli.add_argument('--count',type=int,default=1)
    cli.add_argument('--retain-raw',action='store_true')
    options=cli.parse_args()
    if options.operation=='produce':produce(options)
    else:price(options)
