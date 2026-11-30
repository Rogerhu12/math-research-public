"""Match both true transverse height energies before integrating the planar coordinates."""
import argparse
import importlib.util
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy import sparse

HERE=Path(__file__).resolve().parent
p=importlib.util.spec_from_file_location('whole_nonruled',HERE/'3f95_short_nonruled_height_curvature.py')
N=importlib.util.module_from_spec(p)
p.loader.exec_module(N)
D,H=N.D,N.H


class Budget:
    def __init__(self,space):
        self.x=np.unique(np.round(np.r_[np.linspace(-.415,.415,41),space.bx,(space.bx[:-1]+space.bx[1:])*.5],14))
        self.rims=[-.0388,.00465,.00505,.0388]
        native=np.r_[np.linspace(-.0388,.0388,161),.0046172,.0050828,.0040172,.0056828,self.rims,
            *[.0097*(j-4+np.array([0.,.00714,.46886,.476,.524,.53114,.99286,1.])) for j in range(8)]]
        edges=np.unique(np.round(np.r_[native,space.by],13))
        q,w=np.polynomial.legendre.leggauss(5)
        mid=(edges[1:]+edges[:-1])*.5;half=np.diff(edges)*.5
        self.y=np.r_[np.ravel(mid[:,None]+half[:,None]*q),self.rims]
        self.w=np.r_[(half[:,None]*w).ravel(),np.zeros(4)]
        self.m=space.matrices(self.x,self.y)
        self.seed=D.SEED.build()
        self.G=np.zeros((len(self.x),len(self.y)))
        for js in self.seed.iter_phases(self.x,self.y,self.seed.FROZEN_PHASES,12):
            U=np.asarray(js[2]).reshape(len(self.x),len(self.y),3)
            self.G+=D.dot(U,U)/48

    def targets(self,j,c,expand):
        a=np.array([q+A@c for q,A in zip(j,self.m)]).reshape(6,len(self.x),len(self.y),3)
        Y=a[0];zy=a[2,:,:,2];out=np.zeros_like(zy);maskw=np.zeros_like(zy);stats=[]
        for n,x in enumerate(self.x):
            # Outside H the interior anchors give a preferred current profile,
            # while the entire outer-to-outer bound still applies unconditionally.
            for k,l in ((0,1),(2,3)):
                left,right=self.rims[k],self.rims[l];length=right-left
                ids=(self.y>left)&(self.y<right)&(self.w>0)
                weights=self.w[ids];v=zy[n,ids];m=np.dot(weights,v)/length
                chord=Y[n,-4+l,:2]-Y[n,-4+k,:2]
                possible=weights@self.G[n,ids]-(chord@chord)/length-length*m*m
                if possible<=0:
                    shrink=0.
                else:
                    variance=weights@((v-m)**2)
                    shrink=min(3.5 if expand else 1.,np.sqrt(possible/max(variance,1e-24)))
                du=(shrink-1)*(v-m);out[n,ids]=du;maskw[n,ids]=weights/length
                if abs(x)<1e-15:stats.append((k,l,float(shrink),float(possible),float(weights@(v*v))))
        return out,maskw,stats

    def moves(self,j,c):
        m=self.m;nx=len(self.x);ny=len(self.y)
        # Approximate physical area in the regularizer, including clustered
        # quadrature points only through their true quadrature weights.
        xw=np.r_[self.x[1]-self.x[0],(self.x[2:]-self.x[:-2])/2,self.x[-1]-self.x[-2]]
        area=(np.outer(xw,self.w)/.04).ravel();aw=np.sqrt(area)
        matxx=m[3].multiply(aw[:,None]).tocsr();matyy=m[5].multiply(aw[:,None]).tocsr()
        matx=m[1].multiply(aw[:,None]).tocsr()
        out=[]
        for expand in (False,True):
            dz,wt,stats=self.targets(j,c,expand)
            ws=np.sqrt((wt*xw[:,None]).ravel())
            J=m[2].multiply(ws[:,None]).tocsr()
            for halfwidth in (.0008,.0025,.005):
                mat=sparse.vstack((J,halfwidth*matyy,.016*matxx,.14*matx),format='csr')
                rhs=np.r_[ws*dz.ravel(),np.zeros(3*nx*ny)]
                d=D.scaled_solve(mat,rhs,ridge=3e-10)
                out.append(('transverse-energy-'+str((expand,halfwidth)),np.r_[d,1.]))
        return out


def main(args):
    raw=N.read_fields
    directions=N.directions
    aux=Budget(N.Fixed(args.n))
    pending={}
    def read(t,grids):
        if len(grids)!=3:return raw(t,grids)
        q,pose=raw(t,[*grids,aux]);pending['parent']=q[-1]
        return q[:-1],pose
    def proposals(a,j,c,P,b,jb):
        d,dc=directions(a,j,c,P,b,jb)
        return d+aux.moves(pending['parent'],c),dc
    N.read_fields=read;N.directions=proposals
    N.main(args)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--n',type=int,default=7)
    p.add_argument('--phases',type=int,default=5);p.add_argument('--steps',type=int,default=3)
    p.add_argument('--previous',type=Path);main(p.parse_args())
