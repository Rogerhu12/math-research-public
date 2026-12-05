"""Sparse storage for the same complete sampled diameter, curvature and normal-chord walls."""
from itertools import product
import numpy as np
from scipy import sparse
from c9e73f4a_conformal_exchange import Model,forms
from bbc97128_conformal_radial import geom_rows
from bbc97128_federer_radial import select_pairs,evaluate


class Rows:
    def __init__(self,mat,components=1):
        self.mat,self.components=mat.tocsr(),components
    def __matmul__(self,z):
        p=self.mat@z
        return p if self.components==1 else p.reshape(-1,self.components)
    def __getitem__(self,i):
        return self.mat[i:i+1].toarray()[0] if self.components==1 else self.mat[3*i:3*i+3].toarray()


def geometry_bank(g):
    t=np.unique(np.r_[np.linspace(0,1,79),np.arange(g.j+1)/g.j,g.conformal_breaks,
                     np.linspace(0,.24,35),1-g.endcap.width/g.l,1-g.endcap.width/(4*g.l)])
    u=np.linspace(0,np.pi/2,49)
    groups=[(t[i:i+3],u) for i in range(0,len(t),3)]
    groups.extend((np.array([s]),g.active_extrema[g.active_extrema[:,0]==s,1]) for s in np.unique(g.active_extrema[:,0]))
    radius=[];second=[];dr=[];dg=[];db=[]
    for t,u in groups:
        a,b,c,d,e=forms(g,t,u);radius.append(a);dr.append(sparse.csr_matrix(b));second.append(c)
        dg.append(sparse.csr_matrix(d.reshape(-1,g.dim)));db.append(sparse.csr_matrix(e.reshape(-1,g.dim)))
    return np.concatenate(radius),Rows(sparse.vstack(dr)),np.vstack(second),Rows(sparse.vstack(dg),3),Rows(sparse.vstack(db),3)


def samples(g,dense=False,derivative=False):
    nt,nu=(120,39) if dense else (72,27)
    t=np.unique(np.r_[np.linspace(0,1,nt),np.linspace(0,.18,nt//2)]);u=np.linspace(0,np.pi/2,nu)
    parts={k:[] for k in ('x','n','base','ds','du','f','ns','nu')}
    flat=lambda a:a.reshape(3,-1).T
    def weight(a,M):return M.multiply(a[:,None]).tocsr()
    for i in range(0,len(t),3):
        tt=t[i:i+3];X,S,V=[g.at(tt,u,*v) for v in ((0,0),(1,0),(0,1))]
        n=np.cross(V,S,axis=0);area=np.linalg.norm(n,axis=0);n/=area
        parts['x'].append(flat(X));parts['n'].append(flat(n))
        if not derivative:continue
        X0,S0,V0=[g.base.at(tt,u,*v) for v in ((0,0),(1,0),(0,1))]
        parts['base'].append(flat(X0))
        E=(S*S).sum(0);F=(S*V).sum(0);G=(V*V).sum(0)
        parts['ds'].append(flat((G*S-F*V)/area**2));parts['du'].append(flat((E*V-F*S)/area**2))
        Z,T,U=[sparse.csr_matrix(g.design(tt,u,*v).reshape(-1,g.dim)) for v in ((0,0),(1,0),(0,1))]
        q=(X0*n).sum(0).ravel();parts['f'].append(Z)
        parts['ns'].append(weight((n*S0).sum(0).ravel(),Z)+weight(q,T))
        parts['nu'].append(weight((n*V0).sum(0).ravel(),Z)+weight(q,U))
    cap,n,_=g.endcap.polar(g.p,np.linspace(0,g.rho,14 if dense else 10,endpoint=False),u)
    cap=flat(cap);normal=flat(n);parts['x'].append(cap);parts['n'].append(normal)
    if derivative:
        parts['base'].append(cap)
        for k in ('ds','du'):parts[k].append(np.zeros_like(cap))
        for k in ('f','ns','nu'):parts[k].append(sparse.csr_matrix((len(cap),g.dim)))
    return {k:(sparse.vstack(v,format='csr') if sparse.issparse(v[0]) else np.vstack(v)) for k,v in parts.items() if v}


def chord_rows(data,ids,rho):
    # Exact same signed linearization as bbc97128_federer_radial.evaluate.
    phi=evaluate(data,ids,rho);parts=[]
    for start in range(0,len(ids),192):
        parts.append(chord_chunk(data,ids[start:start+192],rho))
    return phi,Rows(sparse.vstack(parts,format='csr'))


def chord_chunk(data,ids,rho):
    i,s,j=ids.T;mirror=np.array(list(product((-1.,1.),repeat=3)))[s]
    dot=lambda a,b:np.einsum('ij,ij->i',a,b)
    n=data['n'][i];d=mirror*data['x'][j]-data['x'][i];sq=dot(d,d)
    sg=np.where(dot(n,d)<0,-1,1);w=d-rho*sg[:,None]*n
    def row(k,ix,co):return data[k][ix].multiply((2*co/sq)[:,None]).tocsr()
    M=row('f',j,dot(w,mirror*data['base'][j]))-row('f',i,dot(w,data['base'][i]))
    M+=row('ns',i,rho*sg*dot(data['ds'][i],d))+row('nu',i,rho*sg*dot(data['du'][i],d))
    return M


class Guard(Model):
    def __init__(self,g,geo,trust,target):
        self.g,self.geo,self.trust,self.target,self.D,self.n=g,geo,trust,target,geo['D_sample'],g.dim
        self.r=np.zeros((1,1));self.J=np.zeros((1,1,g.dim));self.groups=np.zeros(1,dtype=int)
        self.size=g.dim+14;self.rows=[];self.rhs=[];self.seen=set();self.direction_cuts=0
        self.radius,self.dr,self.B,self.dG,self.dB=geometry_bank(g)
        data=samples(g,derivative=True);ids,_=select_pairs(data,.1015*self.D,self.D)
        self.phi,self.dphi=chord_rows(data,ids,.1*self.D)
        gap,dgap=g.material_pair();_,cap,_=geom_rows(g,grid=(np.array([1.]),np.array([0.])))
        self.add(-dgap,.200004,gap-.200004*self.D);self.add(np.zeros(g.dim),-1,self.D-2*cap[0])
        self.add(np.zeros(g.dim),float(cap[2]),target-self.D*cap[2])
    def sensitivity(self):return abs(self.dB.mat).max(axis=0).toarray().ravel()


def screen(g,D):
    _,out=select_pairs(samples(g,True),.1*D,D);out['finite_ratio_upper']=out['finite_radius_upper']/D
    return out
