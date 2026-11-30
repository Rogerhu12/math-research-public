"""Optimize a true rotation of the thick torus away from four fixed, finite-size grip patches."""
import argparse
import importlib
import json
from pathlib import Path
import sys
import numpy as np
from scipy.sparse import hstack,vstack,eye,diags,kron,csr_matrix
from scipy.sparse.linalg import splu
sys.path.insert(0,str(Path(__file__).resolve().parent))
A=importlib.import_module("3f95_short_thick_torus_positions")
KEYS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def turn(v,q):
    c=np.cos(q);s=np.sin(q)
    return np.stack((v[:,0],c*v[:,1]-s*v[:,2],s*v[:,1]+c*v[:,2]),axis=-1)


def Jx(v):
    return np.c_[v[:,0]*0,-v[:,2],v[:,1]]


def material_frame(v,u,inverse=False):
    c=np.cos(u);s=np.sin(u)*(-1 if inverse else 1)
    return np.c_[c*v[:,0]-s*v[:,1],s*v[:,0]+c*v[:,1],v[:,2]]


def cutoff_and_field(base,phi,angle,lo,hi):
    f=[material_frame(g,phi) for g in base]
    r2=A.element_dot(f[0][:,1:],f[0][:,1:])
    r2=np.maximum(r2,lo**2*.5)
    d=np.log(hi/lo);u=np.clip(np.log(np.sqrt(r2)/lo)/d,0.,1.)
    cut=u**3*(10+u*(-15+6*u))
    s1=30*u*u*(1-u)**2/d;s2=60*u*(1-u)*(1-2*u)/d**2
    z=lambda a,b:A.element_dot(f[a][:,1:],f[b][:,1:])/r2
    p,q=z(0,1),z(0,2)
    weights=[cut,s1*p,s1*q,s2*p*p+s1*(z(1,1)+z(0,3)-2*p*p),
        s2*p*q+s1*(z(1,2)+z(0,4)-2*p*q),s2*q*q+s1*(z(2,2)+z(0,5)-2*q*q)]
    w=[(angle*k)[:,None] for k in weights];B=Jx(f[0]);C=Jx(B)
    y=[f[0],f[1]+w[1]*B,f[2]+w[2]*B]
    for l,(a,b) in enumerate(((1,1),(1,2),(2,2)),3):
        y.append(f[l]+w[a]*Jx(f[b])+w[b]*Jx(f[a])+w[l]*B+w[a]*w[b]*C)
    return weights,[material_frame(turn(v,w[0][:,0]),phi,True) for v in y]


class TurningGrid(A.Grid):
    def __init__(self,n,m,nt,nv,offset,angle,lo,hi):
        super().__init__(n,m,nt,nv,offset,np.arange(n*m))
        weights,self.base=cutoff_and_field(self.base,self.t,angle,lo,hi)
        M=list(self.M.values());w=[diags(q) for q in weights]
        masked=[w[0]@M[0],w[0]@M[1]+w[1]@M[0],w[0]@M[2]+w[2]@M[0]]
        for k,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):
            masked.append(w[0]@M[k]+w[i]@M[j]+w[j]@M[i]+w[k]@M[0])
        self.M=dict(zip(KEYS,masked))
    def bending_cost(self):
        p,pt,pv,tt,tv,vv=list(self.M.values());Z=csr_matrix(p.shape);l=diags(1/self.f);l2=l@l
        return vstack((hstack((l2@(tt-p),-2*l2@pt,Z)),hstack((2*l2@pt,l2@(tt-p),Z)),hstack((Z,Z,l2@tt)),
            hstack((l@tv,-l@pv,Z)),hstack((l@pv,l@tv,Z)),hstack((Z,Z,l@tv)),kron(eye(3),vv)),format='csr')


def constraints(n,m,angle):
    # The far witness retains its true vertical displacement. The pair at
    # opposite outer radii gains a small width along the rotated y direction.
    def row(u,v,world):
        b=kron(A.basis(np.array([u]),n,0),A.basis(np.array([v]),m,0),format="csr")
        local=material_frame(np.array([world]),np.array([u*A.TAU]),True)[0]
        return hstack([q*b for q in local],format="csr")
    axis=(0.,np.cos(angle),np.sin(angle))
    return vstack((row(.25,.25,(0.,0.,1.)),row(.25,0.,axis)-row(.75,0.,axis)),format="csr")


def run(o):
    o.out.mkdir(parents=True,exist_ok=False)
    n,m=o.n,o.m;N=3*n*m
    prev=np.zeros(N);last=0.;rows=[]
    for angle in o.phases:
        tr=TurningGrid(n,m,2*n,2*m,(.5,.5),angle,o.grip,o.release)
        test=TurningGrid(n,m,3*n+1,3*m+1,(.173,.391),angle,o.grip,o.release)
        C=constraints(n,m,angle);desired=np.array([0.,o.width*angle/o.phases[-1]])
        x=prev*(angle/last) if last else prev.copy()
        J=tr.jac(x);probe=np.random.default_rng(111).normal(size=N)
        fd=(tr.strain(x+1e-5*probe)[0]-tr.strain(x-1e-5*probe)[0])/2e-5
        err=max(abs(fd-J@probe))
        if err>4e-8:raise ArithmeticError(('Current physical Jacobian mismatch',err))
        bend=tr.bending_cost();H=o.bending*(bend.T@bend)+o.damping*eye(N)
        bare=test.observe(np.zeros(N));valid=[]
        for i in range(o.steps):
            r,e=tr.strain(x);J=tr.jac(x);W=np.tile(.25+np.minimum(1,e/max(e.max(),1e-12))**o.power,3)
            mat=J.T@J.multiply(W[:,None])+H
            lu=splu(mat.tocsc());v=lu.solve(-J.T@(W*r)-H@x);z=lu.solve(C.T.toarray())
            step=v+z@np.linalg.solve(C@z,desired-C@x-C@v)
            needed=max(abs(desired-C@x))>5e-9
            options=[]
            for a in ([1.] if needed else [1.,.5,.25,.125,.0625]):
                h=x+a*step;res=tr.strain(h)[0]
                obj=float(W@(res*res)+h@(H@h));options.append((obj,h))
            val,h=min(options,key=lambda z:z[0])
            if not needed and val>=W@(r*r)+x@(H@x)-1e-14:break
            x=h
            ob=test.observe(x)
            if max(abs(C@x-desired))<2e-9:valid.append((ob['peak'],x.copy(),ob))
        if not valid:raise ArithmeticError('No physical phase satisfies both width and height')
        feasible=[z for z in valid if z[2]['curvature']<1/.9]
        _,x,ob=min(feasible or valid,key=lambda z:z[0]);prev=x;last=angle
        height=A.R*np.sin(angle)+np.cos(angle)-1+(C@x)[0]
        row=dict(angle=angle,bare=bare,after=ob,same_width=float((C@x)[1]),held_lower=float(height),
                 FD=float(err),coefficient=A.desc(x),sampled_curvature_gate=bool(feasible))
        rows.append(row);print(json.dumps(dict(stage='ordinary_scale_twist_positions',**row)),flush=True)
        np.savez(o.out/('phase-%.6f.npz'%angle),x=x,space=[n,m],coefficient=A.desc(x),angle=angle,grip=o.grip,release=o.release)
    (o.out/'actual.json').write_text(json.dumps(dict(source=A.hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),metric='R=3.5,r=1,unmarked-initial',rows=rows))+'\n')

if __name__=='__main__':
    q=argparse.ArgumentParser(description=__doc__)
    q.add_argument('--out',type=Path,required=True);q.add_argument('--n',type=int,default=20);q.add_argument('--m',type=int,default=16)
    q.add_argument('--steps',type=int,default=6);q.add_argument('--phases',nargs='+',type=float,default=[.02,.05,.09,.14])
    q.add_argument('--grip',type=float,default=.12);q.add_argument('--release',type=float,default=2.0)
    q.add_argument('--width',type=float,default=.002);q.add_argument('--bending',type=float,default=.012)
    q.add_argument('--damping',type=float,default=1e-5);q.add_argument('--power',type=int,default=2)
    run(q.parse_args())
