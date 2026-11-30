"""Use periodic Raviart--Thomas edge fluxes to estimate the error of one measured area moment."""
from fractions import Fraction as Q
import numpy as np
from scipy.sparse import coo_matrix,bmat
from scipy.sparse.linalg import spsolve
from r937_massless_boundary_modes_and_actual_cartesian_shape_gradients import rule
from r894_certified_mass_energy_on_registered_tangent_boxes import PI,interval,hull,wave
from r937_directed_two_open_collars_and_frozen_target import cross,dot,norm2


def edge_layout(ids):
    n=len(ids)
    ends=np.stack((ids[:,[1,2,0]],ids[:,[2,0,1]]),axis=-1)
    sign=np.where(ends[:,:,0]<ends[:,:,1],1,-1)
    unique,indices,counts=np.unique(np.sort(ends,axis=-1).reshape(-1,2),axis=0,return_counts=True,return_inverse=True)
    if np.any((counts!=1)&(counts!=2)):raise ValueError('different periodic surface edge incidence')
    return unique,indices.reshape(n,3),counts,sign


def build(w,n,phase_turn,nr,na,offset):
    r,theta,ids,vert,_,cellarea=rule(nr,na,offset)
    if not np.array_equal(r,w['r']) or not np.array_equal(theta,w['theta']):raise ValueError('unexpected trial mesh')
    measure=w['measure'];raw=w['weight'];area=measure.sum();rho=measure/raw
    A=rho[:,None,None]*w['inv'];Ai=np.linalg.inv(A)
    s=n*w['angle']-2*np.pi*float(phase_turn);c=-n*np.sin(s)
    center=float(measure@c/area);f=measure*(c-center)
    rhs=np.zeros(w['n']);np.add.at(rhs,w['idx'].ravel(),(f[:,None]*w['values']).ravel())
    nodes=np.zeros(w['n']);free,solve=w['domains'][1],w['solvers'][1];nodes[free]=solve(rhs[free])
    grad=np.einsum('nki,nk->ni',w['phi'],nodes[w['idx']])
    edges,idx,count,sg=edge_layout(ids);nc=len(ids);ne=len(edges)
    div=coo_matrix((sg.ravel(),(np.repeat(np.arange(nc),3),idx.ravel())),shape=(nc,ne)).tocsr()
    X=w['points'].reshape(nc,3,2)
    RT=(X[:,:,None,:]-vert[:,None,:,:])/(2*cellarea[:,None,None,None])
    RT*=sg[:,None,:,None]
    AW=Ai.reshape(nc,3,2,2);q=raw.reshape(nc,3)
    mass=np.einsum('cgia,cgab,cgjb,cg->cij',RT,AW,RT,q,optimize=True)
    forcing=np.einsum('cgia,cga,cg->ci',RT,grad.reshape(nc,3,2),q,optimize=True)
    glob=coo_matrix((mass.ravel(),(np.broadcast_to(idx[:,:,None],mass.shape).ravel(),
                              np.broadcast_to(idx[:,None,:],mass.shape).ravel())),shape=(ne,ne)).tocsc()
    g=np.zeros(ne);np.add.at(g,idx.ravel(),forcing.ravel())
    inner=np.flatnonzero(count==2);D=div[:-1,inner]
    saddle=bmat([[glob[inner][:,inner],D.T],[D,None]],format='csc')
    want=-f.reshape(nc,3).sum(axis=1)
    opt=spsolve(saddle,np.r_[g[inner],want[:-1]])
    flux=np.zeros(ne);flux[inner]=opt[:len(inner)]
    if not np.isfinite(flux).all():raise ArithmeticError('nonfinite Raviart--Thomas reconstruction')
    divsig=div@flux/cellarea
    sigma=np.einsum('cgia,ci->cga',RT,flux[idx]).reshape(-1,2)
    mismatch=sigma-np.einsum('nij,nj->ni',A,grad)
    flux_err=float(np.sum(raw*np.einsum('ni,nij,nj->n',mismatch,Ai,mismatch)))
    src_err=float(measure@((c-center+np.repeat(divsig,3)/rho)**2))
    correction=float(np.sum(raw*np.einsum('ni,nij,nj->n',grad,A,w['Dy'][:,1])))
    info=dict(frequency=n,phase_turn=str(phase_turn),input_current_mean=center,
              residual_source_squared=src_err,residual_flux_squared=flux_err,
              energy_cross=correction,max_cell_balance_error=float(np.max(abs(div@flux-want))),
              boundary_flux_zero=bool(np.all(flux[count==1]==0)),directed=False)
    return dict(n=n,phase=phase_turn,center=center,p=nodes,edges=edges,index=idx,sign=sg,flux=flux,info=info)


class DirectedGoal:
    def __init__(self,op,n_theta):
        self.na=n_theta;self.n=op['n'];self.phase=op['phase'];self.c0=Q.from_float(op['center'])
        self.values=[Q.from_float(float(x)) for x in op['p']]
        self.edges=op['index'];self.sign=op['sign'];self.flux=[Q.from_float(float(x)) for x in op['flux']]

    def add(self,i,j,side,tri,original,Uturn,normal,W_a,T,P,rho):
        # Original triangles and all subtriangles stay on one seam-unwrapped turn chart.
        from r937_directed_harmonic_area_moments_on_the_actual_conforming_pair import root_area
        index=(i*self.na+j)*2+side;area=2*PI*root_area(original)
        a,b,c=original;ids=[i*self.na+j,(i+1)*self.na+j,(i+1)*self.na+(j+1)%self.na]
        if side:ids=[ids[0],ids[2],i*self.na+(j+1)%self.na]
        u,v,w=(self.values[z] for z in ids)
        dt=(c[1]-a[1])*(v-u)-(b[1]-a[1])*(w-u)
        dp=(b[0]-a[0])*(w-u)-(c[0]-a[0])*(v-u)
        dt=interval(dt)/(2*root_area(original));dp=interval(dp)/(2*area)
        Wp=[dt*y-dp*x for x,y in zip(T,P,strict=True)]
        outward=[int(s)*self.flux[int(k)] for k,s in zip(self.edges[index],self.sign[index],strict=True)]
        # RT0 basis opposite each vertex has unit outward edge flux on its face.
        sg=[]
        for axis in (0,1):
            def value(pt):
                return sum(z*(pt[axis]-corner[axis]) for corner,z in zip(original,outward,strict=True))
            vs=[value(z) for z in tri]
            x=hull(min(vs),max(vs))/(2*area)
            sg.append(x if axis==0 else 2*PI*x)
        divergence=interval(sum(outward))/area
        t,a1=Uturn.lo,Uturn.hi;co,si=wave(self.n*t-self.phase,self.n*a1-self.phase,1)
        source=-self.n*si-self.c0+divergence/rho
        delta=[sg[0]*u+sg[1]*v+d for u,v,d in zip(T,P,cross(normal,Wp),strict=True)]
        return [rho*co,rho*source.sq(),norm2(delta)/rho,dot(Wp,W_a)/rho]
