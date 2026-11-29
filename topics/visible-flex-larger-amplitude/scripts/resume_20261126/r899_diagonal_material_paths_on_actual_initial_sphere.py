#!/usr/bin/env python3
"""Actual fixed-material paths across both complete shoulders, both whole flat cap/lips and the closed middle."""
from functools import lru_cache
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
import r899_fixed_initial_geometry_and_cartesian_profiles as ref
from r899_actual_periodic_rectifying_middle import center


RADIUS=.03*67.1


class InitialPaths:
    """Every edge follows an actual initial material chart. The phase-dependent position never sets its cost."""
    def __init__(self,s,u,n):
        self.s=s;self.n=n
        ns=len(s);per=ref.dimensions()[3]
        nr=max(8,len(u)//2)
        self.nr=nr
        gx,gw=np.polynomial.legendre.leggauss(n)
        self.nodes=(gx+1)/2;self.weights=gw/2
        self.src=[];self.dst=[];self.len=[]
        self.nv=0;self.ne=0;self.edge_types={}
        ix=np.arange(ns)
        self.polar_origin=ref.source_core_center()
        self.d=ref.profile(ref.ROLL)[0]
        p,qs,qss,j,js,jss,k,kp=ref.section_jet(s,0.)
        self.rim=p+self.d*j
        self.center_material=p
        def ring():
            z=self.nv+ix;self.nv+=ns
            return z
        def edge(i,j,ds,sv,v0,v1,kind):
            t=self.nodes
            ss=sv[:,None]+ds[:,None]*t
            v=v0+(v1-v0)*t
            q,qs,qss,norm,ns1,ns2,k,kp=ref.section_jet(ss,0.)
            if kind=='center':
                xx=ds[:,None,None]*qs
                vec=ref.xyz(xx,np.broadcast_to(v1-v0,ss.shape))
            elif kind=='roll':
                pp,vv,aa=ref.profile_jet(v)
                tang=qs+pp[None,:,0,None]*ns1
                xx=ds[:,None,None]*tang+(v1-v0)*vv[None,:,0,None]*norm
                vec=ref.xyz(xx,np.broadcast_to((v1-v0)*vv[None,:,1],ss.shape))
            else:
                xy=q+self.d*norm
                tang=qs+self.d*ns1
                vec=ds[:,None,None]*v[None,:,None]*tang+(v1-v0)*(xy-self.polar_origin)
            arclength=np.linalg.norm(vec,axis=-1)@self.weights
            self.src.append(i);self.dst.append(j);self.len.append(arclength)
            self.ne+=len(i);self.edge_types[kind]=self.edge_types.get(kind,0)+len(i)
        ds=np.diff(np.r_[s,per]);dsm=-np.roll(ds,1)
        def angular(r,v,kind):
            edge(r,np.roll(r,-1),ds,s,v,v,kind)
        def bridge(f,g,v,w,kind):
            edge(f,g,0.*ds,s,v,w,kind)
            edge(f,np.roll(g,-1),ds,s,v,w,kind)
            edge(f,np.roll(g,1),dsm,s,v,w,kind)
        def strip(begin,values,kind):
            r=begin
            for a,b in zip(values,values[1:]):
                rr=ring();angular(rr,b,kind);bridge(r,rr,a,b,kind);r=rr
            return r
        start=ring();angular(start,-ref.B,'center')
        upper=strip(start,np.linspace(-ref.B,ref.B,nr+1),'center')
        rims=[]
        for begin in (start,upper):
            rr=strip(begin,u,'roll')
            rims.append(rr)
            rr=strip(rr,np.linspace(1.,0.,nr+1)[:-1],'cap')
            pole=self.nv;self.nv+=1
            edge(rr,np.full(ns,pole),0.*ds,s,1/nr,0.,'cap')
        self.mark=np.r_[start,upper,rims[0],rims[1]]
        source=np.concatenate(self.src);dest=np.concatenate(self.dst);cost=np.concatenate(self.len)
        graph=coo_matrix((np.r_[cost,cost],(np.r_[source,dest],np.r_[dest,source])),
                         shape=(self.nv,self.nv)).tocsr()
        rows=[]
        for i in range(0,len(self.mark),16):
            dist=dijkstra(graph,directed=False,indices=self.mark[i:i+16])
            rows.append(dist[:,self.mark])
        self.dist=np.concatenate(rows)
        if not np.all(np.isfinite(self.dist)):
            raise ArithmeticError('disconnected material path mesh')
        self.bin=np.repeat(np.arange(4),ns)
        self.which=np.arange(4*ns)
        self.station=np.tile(s,4)
        self.labels=('middle-','middle+','rim-','rim+')
        self.src=self.dst=self.len=None

    def measure(self,sf,report=False):
        s=self.s
        a,b=self.rim.T
        p=np.concatenate((center(s,np.zeros_like(s)-ref.B,sf.phase,sf.n)[:,0],
                          center(s,np.zeros_like(s)+ref.B,sf.phase,sf.n)[:,0],
                          sf.capjet(a,b,-1)[:,0],sf.capjet(a,b,1)[:,0]))
        allmx=np.zeros(len(p));detail={}
        n=len(s)
        for i in range(4):
            pi=p[i*n:(i+1)*n]
            for j in range(i,4):
                pj=p[j*n:(j+1)*n];diff=pi[:,None,:]-pj[None,:,:]
                chord=np.linalg.norm(diff,axis=-1)
                length=self.dist[i*n:(i+1)*n,j*n:(j+1)*n]
                excess=chord-np.sqrt(1.000001)*length
                if i==j:np.fill_diagonal(excess,-1e9)
                allmx[i*n:(i+1)*n]=np.maximum(allmx[i*n:(i+1)*n],np.max(excess,axis=1))
                allmx[j*n:(j+1)*n]=np.maximum(allmx[j*n:(j+1)*n],np.max(excess,axis=0))
                if report:
                    aa,bb=np.unravel_index(np.argmax(excess),excess.shape)
                    detail[self.labels[i]+'/'+self.labels[j]]=dict(excess=float(excess[aa,bb]),first=float(s[aa]),
                        second=float(s[bb]),physical_chord=float(chord[aa,bb]),material_path=float(length[aa,bb]))
        if not report:return allmx
        worst=max(detail,key=lambda q:detail[q]['excess'])
        return dict(vertices=self.nv,edges=self.ne,edges_by_chart=self.edge_types,
                    marks=len(p),unordered_distinct_pairs=len(p)*(len(p)-1)//2,
                    cap_radial_cells=self.nr,quadrature=self.n,
                    max_excess=detail[worst]['excess'],worst=worst,domains=detail)


@lru_cache(maxsize=8)
def get_paths(s,u,n):
    return InitialPaths(np.array(s),np.array(u),n)


def material_paths(s,u,n):
    return get_paths(tuple(s),tuple(u),n)
