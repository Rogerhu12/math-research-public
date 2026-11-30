"""Closed eight-packet geometry using exact local Bernstein extraction of the six real jets."""
import argparse,importlib.util,inspect,json
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('transfer',HERE/'3f95_strong_eight_child_transfer.py')
T=importlib.util.module_from_spec(spec);spec.loader.exec_module(T)
G=T.G;J=G.J;B=T.B

def extraction(knots,d,split):
    k=5-d;t=knots[d:len(knots)-d] if d else knots
    nodes=[Q(i,k) for i in range(k+1)]
    a=[[comb(k,j)*v**j*(1-v)**(k-j) for j in range(k+1)]+[Q(i==j) for j in range(k+1)] for i,v in enumerate(nodes)]
    for j in range(k+1):
        w=a[j][j];a[j]=[v/w for v in a[j]]
        for i in range(k+1):
            if i!=j:
                w=a[i][j];a[i]=[v-w*z for v,z in zip(a[i],a[j])]
    inv=[v[k+1:] for v in a];rows=[];cols=[];vals=[];line=0
    for lo,hi in zip(t,t[1:]):
        if lo==hi:continue
        for s in range(split):
            pieces=[]
            for u in nodes:
                ix,v=J.local_basis(t,lo+(hi-lo)*(s+u)/split,k)
                pieces.append(dict(zip(range(ix,ix+k+1),v)))
            indices=sorted(set.union(*(set(p) for p in pieces)))
            for row in inv:
                w=[sum(r*p.get(i,0) for r,p in zip(row,pieces)) for i in indices]
                if min(w)<0 or sum(w)!=1:raise ArithmeticError('nonconvex spline extraction')
                for i,z in zip(indices,w):
                    if z:rows.append(line);cols.append(i);vals.append(float(z))
                line+=1
    return csr_matrix((vals,(rows,cols)),shape=(line,len(t)-k-1))

def sharp(c,tx,ty,dx,dy,sub,nt):
    net,previous=J.derivative_controls(c,tx,ty,dx,dy)
    if dx+dy!=2:return net,previous
    mx=float(np.max(abs(net)))
    if mx>10:raise ValueError('declared scalar error budget')
    m=(net.shape[2]-1)//2
    if m>12:raise ValueError('time degree')
    phase=J.phase_nodes(nt,m).T
    X=extraction(tx,dx,sub);Y=extraction(ty,dy,sub)
    px=(X@net.reshape(net.shape[0],-1)).reshape(X.shape[0],net.shape[1],2*m+1,3)
    maxv=np.zeros(3)
    for st in range(0,len(px),12):
        z=px[st:st+12];v=(Y@z.swapaxes(0,1).reshape(z.shape[1],-1)).reshape(Y.shape[0],len(z),2*m+1,3)
        sample=v.transpose(0,1,3,2)@phase
        maxv=np.maximum(maxv,np.max(abs(sample),axis=(0,1,3)))
    # The directed control midpoint error was checked <=1e-12. Two convex
    # rows with at most 6 terms, and a 25-term bounded trigonometric product
    # have absolute roundoff below 3e-11 for midpoint magnitudes <=10.
    # The net error contributes at most 25e-12. Allow 1e-9 before norming.
    factor=1-Q(m*m,2*nt*nt)
    if factor<=0:raise ArithmeticError('time mesh')
    bound=np.array([np.nextafter(float((Q.from_float(float(z))+Q(1,10**9))/factor),np.inf) for z in maxv])
    return net,np.minimum(previous,bound)

def certify(paths,sub,nt,reach):
    ids,fields,eps,checked=T.explicit(paths);B.G.inputs=lambda f:(ids,fields)
    source=inspect.getsource(B.proof)
    for old,new in [('J.derivative_controls(c,tx,ty,*k)','sharp(c,tx,ty,*k,sub,nt)'),
                    ('reach=Q(\'.107\')','reach=radius')]:
        if source.count(old)!=1:raise ValueError('unexpected geometry source')
        source=source.replace(old,new)
    n=dict(vars(B),sharp=sharp,sub=sub,nt=nt,radius=reach)
    exec(compile(source,str(__file__),'exec'),n)
    return dict(n['proof'](paths),phase_nodes=4*nt,spatial_subdivision=sub,parity_differing_controls=checked,consumer=J.filehash(__file__))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('files',type=Path,nargs='+');p.add_argument('--sub',type=int,default=2);p.add_argument('--phase',type=int,default=64);p.add_argument('--reach',type=Q,default=Q('.107'))
    o=p.parse_args();print(json.dumps(certify(o.files,o.sub,o.phase,o.reach)))
