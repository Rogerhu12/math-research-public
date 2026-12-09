"""Certify the selected distributed trace rows against the original directed endpoint pair."""
import argparse
import hashlib
import json
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.linalg import solve_banded

from material_terminal_centered_scalar import n
from material_terminal_merge_backward import close, inertia
from material_terminal_selected_interface_gram import LOW, HIGH
from r607_south_physical_dtn import digest
from r623_ordered_turn_material_reactions import only
from r633_two_face_material_gap import blocks, face_name, GRAM_UP, DELTA, PERT, SHIFT
from r633_higher_material_shift import SIGNATURE, SCALE, common_matrix
from r633_global_material_observation_search import OLD, PGRID, COUNT, TRACE

GRID=2**80
XGRID=2**40


def ceildiv(a,b):
    return -((-a)//b)


def tanh_bounds(y0,y1):
    """Outward multiples of GRID enclosing tanh(y/2), for scaled y in [y0,y1]."""
    if y0>=50*GRID:
        # exp(50)>2^69 by the partial exponential sum. Hence tanh(25)>1-2^-68.
        return GRID-(GRID>>68),GRID
    if y0<0 or y1>51*GRID:raise ValueError('invalid reduced argument')
    lo=y0//64;hi=ceildiv(y1,64)
    a=b=l=h=GRID
    for j in range(1,32):
        a=a*lo//(GRID*j);b=ceildiv(b*hi,GRID*j)
        l+=a;h+=b
    # 0<=y/64<1; tail from degree 32 is <2/32! < one unit of GRID^-1.
    h+=1
    for _ in range(6):
        l=l*l//GRID;h=ceildiv(h*h,GRID)
    return (l-GRID)*GRID//(l+GRID),min(GRID,ceildiv((h-GRID)*GRID,h+GRID))


def graph_lower(widths,j):
    rad=(1+9*j*j)*GRID**2;k=isqrt(rad);u=k+(k*k!=rad)
    diag=[0]*(1+len(widths));off=[];m=1 if j==0 else 2
    room=[0]*len(diag)
    for i,h in enumerate(widths):
        lo=k*h.numerator//h.denominator
        hi=ceildiv(u*h.numerator,h.denominator)
        t0,t1=tanh_bounds(lo,hi)
        if not 0<t0<=t1:raise ValueError('degenerate material spacing')
        # Exact endpoint energy = m_j*k/2 (tanh*(x+y)^2+coth*(x-y)^2).
        s=k*t0//(2*m*GRID);d=k*GRID//(2*m*t1)
        diag[i]+=s+d;diag[i+1]+=s+d;off.append(s-d)
        room[i]+=2*min(s,d);room[i+1]+=2*min(s,d)
    if min(room)<=0:raise ValueError('nonpositive lower trace stiffness')
    return np.array(diag,object),np.array(off,object),min(room)


def gram(time,p,q):
    """The complete free-end Hilbert trace Gram upper, without per-point triangle bounds."""
    widths=[F(float(y))-F(float(x)) for x,y in zip(time,time[1:])]
    d=p.shape[-1];m=len(time);nom=np.zeros((d,d),object);err=F(0)
    for j in range(p.shape[1]):
        diag,off,floor=graph_lower(widths,j);v=p[:,j,:].astype(object)
        band=np.zeros((3,m));band[1]=np.asarray(diag,float)/GRID
        band[0,1:]=np.asarray(off,float)/GRID;band[2,:-1]=band[0,1:]
        field=solve_banded((1,1),band,np.asarray(v,float)/PGRID)
        if not np.isfinite(field).all() or np.max(abs(field))*XGRID>=2**52:raise ValueError('unrepresentable trace witness')
        x=np.rint(field*XGRID).astype(np.int64).astype(object)
        kx=diag[:,None]*x;kx[1:]+=off[:,None]*x[:-1];kx[:-1]+=off[:,None]*x[1:]
        t=v*(GRID*XGRID//PGRID)
        residual=t-kx
        nom+=x.T@t+t.T@x-x.T@kx
        # Round each nonnegative error upward before the next mode.
        top=sum(z*z for z in residual.flat)
        err+=F(ceildiv(top*2**100,floor*GRID*XGRID**2),2**100)
    trace=[[F(int(nom[i,j]),GRID*XGRID**2)+(err if i==j else 0) for j in range(d)] for i in range(d)]
    cross=[[sum((F(float(x))*int(y) for x,y in zip(q[:,:,i].flat,p[:,:,j].flat) if y),F(0))/PGRID
            for j in range(d)] for i in range(2)]
    full=[list(GRAM_UP[i])+cross[i] for i in range(2)]
    full.extend([[cross[i][j] for i in range(2)]+trace[j] for j in range(d)])
    return full,err


def read_proposals(root,key):
    p=only(root,'global-node-proposals.npz')
    meta=json.loads(only(root,'global-node-proposals.json').read_text())
    if meta['member']!=digest(p) or (meta['original'],meta['trace'])!=(OLD,TRACE):raise ValueError('different global physical observations')
    with np.load(p,allow_pickle=False) as z:
        ix=z['nodes'];time=z['time'];q=z['q'];values=z[key]
    if values.dtype!=np.dtype('int64') or values.shape!=(len(time),n,COUNT) or q.shape!=(len(time),n,2):
        raise ValueError('incomplete all-node directions')
    return ix,time,q,values,p


def face(root,key,side,out):
    files,nodes,fee,parts=blocks(root,side)
    ix,time,q,v,proposal=read_proposals(root,key)
    if ix.tolist()!=[r[0] for r in parts]+[parts[-1][1]] or not np.array_equal(nodes[ix],time):
        raise ValueError('different physical interface nodes')
    old=only(root,'two-directed-material-faces.json')
    if digest(old)!=OLD:raise ValueError('different original physical terminal')
    prior=json.loads(old.read_text())[face_name(side)]
    if prior['parts']!=parts or F(prior['rieszFiniteRadius'])!=fee:raise ValueError('different original face budget')
    d=v.shape[-1];sign=SIGNATURE+[hashlib.sha256(v[:,:,j].copy().tobytes()).hexdigest() for j in range(d)]
    # Insert the value at each original interface once before the two genuine gauges.
    base=14 if side<0 else 6
    folder=out/'graphs';folder.mkdir(parents=True,exist_ok=True);fs=[]
    for i,file in enumerate(files):
        with np.load(file,allow_pickle=False) as z:
            data={k:z[k] for k in z.files};info=json.loads(str(data['metadata']))
        if info['sourceHashes']!=SIGNATURE or info['sourceScale']!=SCALE:raise ValueError('different two original Riesz loads')
        info['sourceHashes']=sign;data['metadata']=json.dumps(info,sort_keys=True)
        axes=list(range(2*n+base-2))+[2*n+base+d-2,2*n+base+d-1]
        for label in ('high','low'):
            mat=data[label];new=np.zeros((2*n+base+d,2*n+base+d),dtype=mat.dtype)
            new[np.ix_(axes,axes)]=mat;data[label]=new
        cols=slice(2*n+base-2,2*n+base+d-2)
        for at,rows in [(i,slice(0,n))]+([(i+1,slice(n,2*n))] if i==len(files)-1 else []):
            x=v[at].astype(float)/(PGRID*SCALE)
            if not np.array_equal(x*(PGRID*SCALE),v[at]):raise ValueError('inexact stored physical direction')
            data['high'][rows,cols]=x;data['high'][cols,rows]=x.T
        data['port']=np.r_[data['port'][:-2],np.zeros(d),data['port'][-2:]]
        target=folder/('%03d.npz'%i);np.savez(target,**data);fs.append(target)
    src=SimpleNamespace(cols=2+d,scale=SCALE,cut=np.zeros((2,n,2+d)),sha=sign)
    spec=dict(which=side,scale=6,table=LOW if side<0 else HIGH,directedMaterialShift=SHIFT.hex())
    M,G,num,f,ports=close(side,fs,np.column_stack((nodes[:-1],nodes[1:])),5,matched=(spec,src))
    if num!=prior['count'] or not np.array_equal(G,np.asarray(prior['gram']).reshape(G.shape)):
        raise ValueError('a passive covector changed the original physical comparison')
    result=dict(side=side,key=key,proposal=digest(proposal),count=num,field=str(F(float(f))),ports=ports.tolist(),
                witnesses=G.tolist(),matrix=[[str(z) for z in row] for row in M],finite=str(fee),
                width=str(F(float(max(np.diff(nodes)))*(1+1e-12))))
    if side<0:
        g,e=gram(time,v,q);result.update(gram=[[str(z) for z in row] for row in g],gramRound=str(e))
    path=out/f'{key}-{face_name(side)}-global-observations.json'
    path.write_text(json.dumps(result,sort_keys=True)+'\n')
    print('CERTIFIED_COMPLETE_NODAL_FACE',key,side,num,str(result['field']),digest(path),flush=True)


def inverse(a):
    m=len(a);t=[r.copy()+[F(j==i) for j in range(m)] for i,r in enumerate(a)]
    for i in range(m):
        k=next(k for k in range(i,m) if t[k][i]);t[i],t[k]=t[k],t[i]
        t[i]=[x/t[i][i] for x in t[i]]
        for k in range(m):
            if k!=i:t[k]=[x-t[k][i]*y for x,y in zip(t[k],t[i])]
    return [r[m:] for r in t]


def small(lower,upper,c,orient,d):
    M=[[F(x) for x in r] for r in lower['matrix']];U=[[F(x) for x in r] for r in upper['matrix']]
    pl=[F(float(x)) for x in lower['ports']];pu=[F(float(x)) for x in upper['ports']]
    size=COUNT
    li=list(range(12))+[12+size,13+size];ui=[0,1,4+size,5+size]
    A=common_matrix([[M[i][j] for j in li] for i in li],np.array(lower['witnesses']),[pl[i] for i in li],
              [[U[i][j] for j in ui] for i in ui],[pu[i] for i in ui])
    a=[list(r)+[F(0)]*d for r in A]+[[F(0)]*(8+d) for _ in range(d)]
    il=[0,1,12+size,13+size,3,5,10,11]+list(range(12,12+d))
    iu=[0,1,4+size,5+size,None,None,2,3]+list(range(4,4+d))
    sig=[1,1,-1,-1,0,0]+[orient]*(2+d)
    for i in range(8+d):
        for j in range(8+d):
            if max(i,j)>=8:a[i][j]=(M[il[i]][il[j]]+M[il[j]][il[i]])/2
            if max(i,j)>=6 and iu[i] is not None and iu[j] is not None:
                a[i][j]-=sig[i]*sig[j]*(U[iu[i]][iu[j]]+U[iu[j]][iu[i]])/2
        if i<4:a[i][i]-=2*(c-F('1e-8'))
        if i>=6:a[i][i]-=pu[iu[i]]
        if i>=8:a[i][i]-=pl[il[i]]
    return a


def terminal(root,out):
    rows=[];identities={}
    for key,o in (('domain',-1),('range',1)):
        files=[only(root,f'{key}-{s}-global-observations.json') for s in ('lower','upper')]
        low,up=[json.loads(p.read_text()) for p in files]
        if any(low[k]!=up[k] for k in ('key','proposal','width','finite')):raise ValueError('incomparable full faces')
        identities[key]=dict(artifacts=[digest(p) for p in files],proposals=low['proposal'])
        g0=[[F(x) for x in r] for r in low['gram']]
        width=F(low['width']);j2=1+(1+1062**2)*(width/11)**2
        for d in (2,4,6):
            k=2+d;g=[r[:k] for r in g0[:k]]
            # Positive trace block and its true upper-Gram Schur complement on the two Riesz axes.
            tr=[r[2:] for r in g[2:]]
            if inertia(tr):raise ValueError('nonpositive trace upper form')
            inv=inverse(tr)
            sch=[[g[i][j]-sum(g[i][u+2]*inv[u][v]*g[v+2][j] for u in range(d) for v in range(d))
                  for j in range(2)] for i in range(2)]
            t=sch[0][0]+sch[1][1];det=sch[0][0]*sch[1][1]-sch[0][1]*sch[1][0]
            if t<=0 or det<=0:raise ValueError('indefinite original Riesz upper-Gram Schur block')
            e=max(det/t,min(sch[0][0],sch[1][1])-abs(sch[0][1]))
            if e<=0:raise ValueError('upper Gram lost the two original Riesz axes')
            for c in map(F,('1e-6','6e-7','3e-7','1e-7')):
                A=small(low,up,c,o,d)
                for multiple in (1,4,16,64,256,1024,16384):
                    s=c*multiple;split=2*s*(1/DELTA-1);gain=s*(1-DELTA)/2
                    ar=[r.copy() for r in A]
                    for i in range(k):
                        for j in range(k):ar[i+6][j+6]-=g[i][j]/(gain*int(SCALE)**2)
                    num=8773825+low['count']-up['count']+inertia(ar)-2-k
                    for rho in map(F,('0','4.79154174e-10','2.43e-10')):
                        rooms=[F('.49')*(F('2.13e-6')-F(t['field'])-F('3e-11')-rho) for t in (low,up)]
                        need=c+PERT+split*F(low['finite'])/e
                        zero=F('.09989084022195')-2*need*j2-split*F('5.073e-14')/e
                        rows.append(dict(proposal=key,new=d,c=str(c),s=str(s),rho=str(rho),orientation=o,
                            count=num,passCount=num==8773827,gramSchur=str(e),required=str(need),
                            rooms=list(map(str,rooms)),zero=str(zero),passAll=num==8773827 and min(rooms)>need and zero>F('.0998')))
    out.mkdir(exist_ok=True,parents=True);dest=out/'distributed-node-material-comparisons.json'
    dest.write_text(json.dumps(dict(inputs=identities,tests=rows,update='upper Gram positive contraction in the full physical norm, including the two Riesz rows and true continuous radial complement'),sort_keys=True)+'\n')
    print('GLOBAL_MATERIAL_INERTIA',json.dumps([{k:r[k] for k in ('proposal','new','c','s','count','passAll')} for r in rows if r['rho']==str(F('4.79154174e-10'))]),digest(dest),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('mode',choices=['select','face','terminal'])
    ap.add_argument('root',type=Path);ap.add_argument('out',type=Path)
    ap.add_argument('--key',choices=['domain','range']);ap.add_argument('--side',type=int,choices=[-1,1])
    a=ap.parse_args()
    if a.mode=='select':
        from r633_global_material_observation_search import select
        select(a.root,a.out)
    elif a.mode=='face':face(a.root,a.key,a.side,a.out)
    else:terminal(a.root,a.out)

