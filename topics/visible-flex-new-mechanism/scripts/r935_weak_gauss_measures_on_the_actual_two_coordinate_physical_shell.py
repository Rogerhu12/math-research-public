"""Weak Gauss curvature measures of the actual immersion and the fixed metric in a moving two-coordinate chart."""
import numpy as np
from scipy import sparse as sp
from r935_actual_broad_shoulder_and_shared_closed_material import A,B,CENTRAL,WAIST,Z0,step1
from r935_whole_core_sparse_cartesian_spline_differential import component_columns,scaled
from r935_two_material_coordinates_on_the_actual_broad_shoulder_height import height


def target(F,y,S):
    # b dS wedge dP is the target curvature-area form. On the circular turn and flat end
    # use the unchanged y-coordinate, whose S-height extension has derivative h_y.
    t=np.clip((S-Z0)/F.dz,0.,1.);v=step1(t)
    v1=60*t*(1-t)*(1-2*t);v2=60*(1-6*t+6*t*t)
    k=CENTRAL/F.dz;a=np.hypot(1.,k*v);d=F.r1-WAIST
    b=-d*v1/(F.dz**2*a**3)
    db=-d*(v2/a**3-3*k*k*v*v1*v1/a**5)/F.dz**3
    right=y>=A;b[right]=0.;db[right]=0.
    mask=(y>=A)&(y<B)
    if np.any(mask):
        h=B-A;x=(B-y[mask])/h
        dr=-F.turn(x,1)/h;ddr=F.turn(x,2)/(h*h)
        m=np.linalg.norm(dr,axis=1);my=np.sum(dr*ddr,axis=1)/m
        b[mask]=(-ddr[:,0]/m+dr[:,0]*my/(m*m))/height(F,y[mask])[1]
    return b,db


class GaussTests:
    def __init__(self,d,cells,modes):
        y=d.d.grid.y;p=d.d.grid.p;g=d.d.grid
        weights=(g.radial_weights[:,None]*g.angular_weights[None,:]).ravel()
        rows=[];tags=[]
        cuts=np.asarray(cells,float)
        for j in range(1,len(cuts)-1):
            width=np.where(y<=cuts[j],cuts[j]-cuts[j-1],cuts[j+1]-cuts[j])
            h=(y-cuts[j])/width
            win=np.maximum(0.,1-h*h)**3
            weighted=win*weights
            if weighted.sum()<=0:raise ValueError('empty Gauss test support')
            weighted/=weighted.sum()
            for k in range(modes+1):
                for wave in (('cos',) if k==0 else ('cos','sin')):
                    rows.append(weighted*(np.cos(k*p) if wave=='cos' else np.sin(k*p)))
                    tags.append([float(cuts[j]),k,wave])
        self.rows=sp.csr_matrix(np.stack(rows))
        self.tags=tags

    def read(self,d,shape,rq,aq,derivative):
        H=d.d.h;S=d.h0+d.value@rq.ravel()
        sy=d.hy+d.uy@rq.ravel();sp0=d.up@rq.ravel()
        py=d.py@aq.ravel();pp=1+d.pp@aq.ravel()
        b,db=target(d.F,d.d.grid.y,S)
        jac=sy*pp-sp0*py
        z=d.d.six+np.stack([m@shape for m in H],1)
        T=z[:,1:3];h=z[:,3:];n=np.cross(T[:,0],T[:,1]);area=np.linalg.norm(n,axis=1)
        if np.any(area<=0) or not np.isfinite(area).all():raise ValueError('degenerate area in weak Gauss equation')
        n/=area[:,None]
        L,M,N=np.einsum('niv,nv->ni',h,n).T
        geom=(L*N-M*M)/area
        physical=self.rows@geom;material=self.rows@(b*jac)
        err=physical-material
        if not derivative:return err
        gh=T@T.swapaxes(1,2)
        gamma=np.linalg.solve(gh,T@h.swapaxes(1,2)).swapaxes(1,2)
        dual=np.linalg.solve(gh,T)
        f=(N,-2*M,L)
        hmat=scaled(H[3],N/area)+scaled(H[4],-2*M/area)+scaled(H[5],L/area)
        coeff=np.stack(f,axis=1)/area[:,None]
        hy=np.sum(coeff*gamma[:,:,0],axis=1);hp=np.sum(coeff*gamma[:,:,1],axis=1)
        xyz=component_columns((hmat,H[1],H[2]),(n,-n*hy[:,None]-geom[:,None]*dual[:,0],
                                                -n*hp[:,None]-geom[:,None]*dual[:,1]))
        r=-scaled(d.value,db*jac)-scaled(d.uy,b*pp)+scaled(d.up,b*py)
        p=-scaled(d.pp,b*sy)+scaled(d.py,b*sp0)
        return err,self.rows@sp.hstack((xyz,r,p),format='csr'),dict(tags=self.tags,
                  physical=physical.tolist(),target=material.tolist(),weak_difference=err.tolist())
