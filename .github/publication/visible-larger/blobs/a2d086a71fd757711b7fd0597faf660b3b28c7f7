"""One doubly Hermite Cartesian residual over the actual stored Cauchy knots.

The node array is indexed by radial station, periodic angular station,
radial derivative, angular derivative, Cartesian component.
"""
import numpy as np


def left_basis(t, order):
    u=1-t
    p=np.stack((1+3*t+6*t*t,t+3*t*t,.5*t*t),axis=-1)
    if order==0:
        return u[:,None]**3*p
    first=np.stack((3+12*t,1+6*t,t),axis=-1)
    if order==1:
        return u[:,None]**3*first-3*u[:,None]**2*p
    return (u[:,None]**3*np.array([12.,6.,1.])-6*u[:,None]**2*first+
            6*u[:,None]*p)


def weights(t,span):
    orders=np.arange(3)
    out=[]
    for d in range(3):
        scale=span[:,None]**(orders-d)
        out.append((left_basis(t,d)*scale,
                    left_basis(1-t,d)*scale*(-1.)**(orders+d)))
    return out


def angular_nodes(element):
    # SciPy PPoly keeps (descending local degree, angular interval,
    # six radial monomial amplitudes, Cartesian component).
    c=element.c
    return np.stack((c[3],c[2],2*c[1]),axis=1)


def node_from_radial_polynomial(c,t,h):
    traces=[]
    for r in range(3):
        v=np.zeros_like(c[:,:,0,:])
        for i in range(5,r-1,-1):
            factor=1 if r==0 else i if r==1 else i*(i-1)
            v=v*t+factor*c[:,:,i,:]
        traces.append(v/h**r)
    return np.stack(traces,axis=1)


class Native:
    def __init__(self,original):
        self.l=np.asarray(original.knots)
        self.q=np.asarray(original.elements[0].x)
        nominal=self.l[1]-self.l[0]
        nodes=[]
        for panel in original.elements:
            c=angular_nodes(panel)
            nodes.append(np.stack((c[:,:,0,:],c[:,:,1,:]/nominal,
                    2*c[:,:,2,:]/nominal**2),axis=1))
        # Preserve the previous actual physical last-evaluation abscissa.
        end=(self.l[-1]-self.l[-2])/nominal
        nodes.append(node_from_radial_polynomial(c,end,nominal))
        self.nodes=np.stack(nodes)
        self.angle_count=len(self.q)-1

    def angle(self,q):
        q=np.mod(np.asarray(q).ravel(),self.q[-1])
        index=np.clip(np.searchsorted(self.q,q,side="right")-1,0,self.angle_count-1)
        span=self.q[index+1]-self.q[index]
        return index,weights((q-self.q[index])/span,span)

    def terminal(self,q):
        idx,W=self.angle(q)
        result=[]
        for angular in range(3):
            terms=np.zeros((len(idx),3,3))
            for side in range(2):
                data=self.nodes[-1,(idx+side)%self.angle_count]
                terms+=np.einsum("nj,nrjc->nrc",W[angular][side],data)
            result.append(tuple(terms[:,r] for r in range(3)))
        return result

    def evaluate(self,il,iq,tl,tq,orders):
        Wl=weights(tl,self.l[il+1]-self.l[il])
        Wq=weights(tq,self.q[iq+1]-self.q[iq])
        out=np.zeros((len(il),len(orders),3))
        for a in range(2):
            for b in range(2):
                data=self.nodes[il+a,(iq+b)%self.angle_count]
                for j,(r,s) in enumerate(orders):
                    out[:,j]+=np.einsum("nr,ns,nrsc->nc",Wl[r][a],Wq[s][b],data)
        return out

    orders=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))

    def residual(self,l,q):
        l=np.asarray(l).ravel();q=np.mod(np.asarray(q).ravel(),self.q[-1])
        il=np.clip(np.searchsorted(self.l,l,side="right")-1,0,len(self.l)-2)
        iq=np.clip(np.searchsorted(self.q,q,side="right")-1,0,self.angle_count-1)
        tl=(l-self.l[il])/(self.l[il+1]-self.l[il])
        tq=(q-self.q[iq])/(self.q[iq+1]-self.q[iq])
        return self.evaluate(il,iq,tl,tq,self.orders)

    def constraints(self):
        if hasattr(self,"audit"):return self.audit
        # Evaluate the polynomial from every incident panel, including the
        # distinct periodic cells at q=0. Angles between nodes test face traces.
        M=len(self.l)-1;N=self.angle_count
        rr,qq=np.indices((M+1,N));rr=rr.ravel();qq=qq.ravel()
        orders=tuple((r,s) for r in range(3) for s in range(3))
        wanted=np.stack([self.nodes[rr,qq,r,s] for r,s in orders],axis=1)
        node_max=np.zeros(9)
        for left in (0,1):
            il=np.clip(rr-left,0,M-1)
            for below in (0,1):
                iq=(qq-below)%N
                v=self.evaluate(il,iq,(rr-il).astype(float),np.full(len(qq),float(below)),orders)
                node_max=np.maximum(node_max,np.linalg.norm(v-wanted,axis=-1).max(axis=0))
        il=np.arange(M);iq=np.zeros(M,dtype=int);half=np.full(M,.5)
        seam=(self.evaluate(il,iq,half,0*half,self.orders)-
              self.evaluate(il,iq+N-1,half,np.ones(M),self.orders))
        il,iq=np.indices((M-1,N))
        il=il.ravel();iq=iq.ravel();one=np.ones(len(il));half=.5*one
        interior=(self.evaluate(il,iq,one,half,self.orders)-
                  self.evaluate(il+1,iq,0*one,half,self.orders))
        self.audit=dict(radial_stations=M+1,periodic_material_angles=N,
            nodal_mixed_derivative_orders=[list(z) for z in orders],
            maximum_shared_node_defect_by_mixed_derivative=node_max.tolist(),
            maximum_radial_face_midangle_sixjet_jump=np.linalg.norm(interior,axis=-1).max(axis=0).tolist(),
            maximum_periodic_face_midradial_sixjet_jump=np.linalg.norm(seam,axis=-1).max(axis=0).tolist())
        return self.audit
