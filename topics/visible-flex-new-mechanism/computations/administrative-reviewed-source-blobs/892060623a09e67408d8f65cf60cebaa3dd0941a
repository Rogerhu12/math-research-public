"""Whole spatial positive matrices for the rolling field, with a bounded global extension and finite contact cuts."""
from fractions import Fraction as Q
import numpy as np
from scipy.optimize import linprog
from r938_bounded_spatial_coordinates_and_two_normalized_short_chord_moments import features,moment_features

IJ=((0,0),(1,1),(2,2),(0,1),(0,2),(1,2))

def vector(v):
    return np.stack([v[...,i]*v[...,j]*(1 if i==j else 2) for i,j in IJ],axis=-1)

def matrix(x):
    A=np.zeros((3,3))
    for c,(i,j) in zip(x,IJ,strict=True):A[i,j]=A[j,i]=c
    return A

def weights(t,nodes):
    i=int(np.clip(np.searchsorted(nodes,t,side='right')-1,0,len(nodes)-2))
    s=(t-nodes[i])/(nodes[i+1]-nodes[i])
    if s<=.5:
        b=s**3*(10.-15.*s+6.*s*s);a=1.-b
    else:
        h=1.-s;a=h**3*(10.-15.*h+6.*h*h);b=1.-a
    w=np.zeros(len(nodes));w[i:i+2]=[a,b]
    return w

def directed_receipt(prior,steps):
    e=Q(0)
    for step in steps:
        R=[[Q(0) for _ in range(3)] for _ in range(3)]
        for a,(i,j) in zip(step['packed_delta_P'][-1],IJ,strict=True):R[i][j]=R[j][i]=Q(float(a))
        row=max(sum(map(abs,r)) for r in R)
        # ||sqrt(P)-I||_2 <= ||P-I||_2. For the coordinatewise primitive,
        # ||B clip(x/B)||_2 <= (3 sqrt(3)/2) B < 3B on all of R^3.
        e+=3*Q(float(step['core_width']))*row
    D=Q(prior['initial_diameter_upper']);a=Q(prior['material_lower'])-e;b=Q(prior['image_lower'])-e
    return dict(terminal_displacement_upper=str(e),material_lower=str(a),image_lower=str(b),
                initial_diameter_upper=str(D),material_proved=a>=3*D/10,image_proved=b>0)

def transform(mesh,t,val,step):
    Y,mm=val;nodes=step['nodes'];H=matrix(weights(t,nodes)@np.asarray(step['packed_delta_P']))
    if not np.any(H):return val
    e,U=np.linalg.eigh(np.eye(3)+H)
    if e.min()<=0. or e.max()>=4.:raise ArithmeticError('no global inverse for this bounded extension')
    A=(U*(np.sqrt(e)-1.))@U.T
    B=step['core_width'];P=Y[:,0];scale=np.full(3,B);origin=np.zeros(3)
    p,q=P[mesh.short.starts],P[mesh.short.ends]
    length=np.array([row[-1] for row in mesh.short.edges])
    inside=np.max(abs(P),initial=0.)<B and all(np.max(abs(p+length[:,None]*v[:,0]),initial=0.)<B for v in mm)
    if inside:
        return Y+Y@A.T,[v+v@A.T for v in mm]
    add=B*features(Y,origin,scale)[:,:,:3]
    modes=[B*moment_features(p,q,length,v,origin,scale)[:,:,:3] for v in mm]
    return Y+add@A.T,[v+h@A.T for v,h in zip(mm,modes,strict=True)]

def operands(mesh,packet,mm,tau,n):
    Y,N,G=packet[:3];T=Y[:,1:3];Z=mesh.W@T
    evals,U=np.linalg.eigh(Z@Z.swapaxes(1,2))
    idx=np.unique(np.r_[np.argsort(evals[:,0])[:n],np.argsort(-evals[:,1])[:n]])
    metric=[];curvature=[];contacts=[]
    for i in idx:
        for side in (0,1):
            v=U[i,:,side]@Z[i];metric.append((float(evals[i,side]),vector(v)))
    L=np.linalg.inv(np.linalg.cholesky(G))
    second=np.einsum('nkd,nd->nk',Y[:,3:],N)
    II=(L@second[:,[0,1,1,2]].reshape(-1,2,2))@L.swapaxes(1,2)
    k,V=np.linalg.eigh(II);Uphys=L@T
    idx=np.unique(np.r_[np.argsort(k[:,0])[:n],np.argsort(-k[:,1])[:n]])
    for i in idx:
        for side in (0,1):
            q=V[i,:,side]@Uphys[i]
            curvature.append((tau*abs(float(k[i,side])),vector(N[i]),vector(q)))
    for val,i,j,_ in packet[7][:2*n]:
        check=mesh.short.index.get((i,j))
        chord=mm[-1][check[0],0] if check is not None else Y[j,0]-Y[i,0]
        a=float(chord@chord)
        if a>0:contacts.append((float(val),vector(N[i]),vector(chord)/a))
    return metric,curvature,contacts

def solve(items,nodes,slots,goals,trust,priority):
    # Operands are true measured directions of the current source. P shares
    # the same six variables in the metric, curvature and both ordered contacts.
    ns=len(slots);J=[];rhs=[];fam=[]
    def add(f,value,v,w):
        J.append(np.outer(w,v).reshape(-1)/goals[f]);rhs.append(-value/goals[f]);fam.append(f)
    for t,(gram,curv,ball) in items:
        w=weights(t,nodes)[slots]
        if not np.any(w):continue
        for value,v in gram:
            for sign in (1.,-1.):
                add(0,sign*(value-1.)-goals[0],sign*v,w)
        for f,tab in ((1,curv),(2,ball)):
            for val,n2,d2 in tab:
                add(f,val-goals[f],.5*val*n2-goals[f]*d2,w)
    if not J:return None,dict(reason='no selected physical row')
    J=np.asarray(J)
    L=np.column_stack((J,-J,-np.eye(3)[fam]))
    c=np.r_[np.full(12*ns,.002),priority]
    opt=linprog(c,A_ub=L,b_ub=rhs,
                bounds=[(0.,trust)]*(12*ns)+[(-.6,2.)]*3,method='highs')
    d=np.zeros((len(nodes),6))
    if not opt.success:return None,dict(reason=opt.message,rows=len(J))
    d[slots]=(opt.x[:6*ns]-opt.x[6*ns:12*ns]).reshape(ns,6)
    return d,dict(rows=len(J),targets=goals.tolist(),normalized_excess=opt.x[-3:].tolist())
