"""A two-component periodic material update and its complete inverse on the marked R937 annulus."""
from fractions import Fraction as Q
import numpy as np
from r937_two_positive_material_maps_and_their_full_frozen_metric_variations import LEFT,RIGHT

BANDS=(('0','.04'),('.001','.095'),('.006','.20'),('.025','.39'),('.09','.61'),
       ('.23','.82'),('.45','.965'),('.70','1'),('.012','.994'))

class MaterialBasis:
    def __init__(self,frequency=3):
        self.k=np.r_[0,np.repeat(np.arange(1,frequency+1),2)]
        self.odd=np.r_[False,np.tile([False,True],frequency)]
        self.bands=[tuple(map(Q,b)) for b in BANDS]
        self.size=len(self.k)*len(self.bands)
        self.left=LEFT;self.right=RIGHT;self.span=RIGHT-LEFT
    def matrices(self,t,p,count=3):
        t,p=np.broadcast_arrays(np.asarray(t,float),np.asarray(p,float));x=(t.ravel()-self.left)/self.span;p=p.ravel()
        cs=np.cos(p[:,None]*self.k);sn=np.sin(p[:,None]*self.k)
        basis=np.where(self.odd,sn,cs);first=np.where(self.odd,cs,-sn)*self.k
        second=-basis*self.k**2
        out=[[] for _ in range(count)]
        for left,right in self.bands:
            width=float(right-left);a=np.clip((x-float(left))/width,0,1);g=4*a*(1-a)
            gp=(4-8*a)/width;val=g**3;d=3*g**2*gp;dd=6*g*gp**2-24*g**2/width**2
            terms=((val,basis),(d,basis),(val,first),(dd,basis),(d,first),(val,second))
            for i,(v,k) in enumerate(terms[:count]):out[i].append(v[:,None]*k)
        return [np.concatenate(v,axis=1) for v in out]
    def derivative_box(self,co):
        # In normalized coordinates (x,p), max |(4w(1-w))^3|' < 7/2 on the unit interval.
        h=np.asarray(co,float).reshape(len(self.bands),len(self.k),2)
        if not np.isfinite(h).all():raise ValueError('nonfinite chart coefficients')
        blocks=[]
        for (a,b),band in zip(self.bands,h,strict=True):
            bounds=[]
            for d in range(2):
                cc=[abs(Q.from_float(float(v))) for v in band[:,d]]
                bounds.append((Q(7,2)*sum(cc)/(b-a),sum(int(k)*v for k,v in zip(self.k,cc,strict=True))))
            blocks.append(bounds)
        knots=sorted(set(e for v in self.bands for e in v));boxes=[]
        for a,b in zip(knots[:-1],knots[1:],strict=True):
            ids=[i for i,r in enumerate(self.bands) if r[0]<b and r[1]>a]
            boxes.append([[sum((blocks[i][j][k] for i in ids),Q(0)) for k in range(2)] for j in range(2)])
        # Use one common weighted norm for the whole lifted map.
        scales=[Q(2)**i for i in range(-4,9)]
        def lip(c):
            return max(max(row[0][0]+c*row[0][1],row[1][0]/c+row[1][1]) for row in boxes)
        scale=min(scales,key=lip);return lip(scale),scale

class FullInverse:
    def __init__(self,basis,co):
        self.basis=basis;self.co=np.asarray(co,float).reshape(basis.size,2).copy()
        self.left=basis.left;self.right=basis.right;self.span=basis.span
        self.lip,self.scale=basis.derivative_box(self.co)
        if self.lip>=1:raise ValueError('the periodic update did not certify a global contraction')
        self.floor=(1-self.lip)**2
        self.units=np.array([self.span,1.])
    def forward(self,t,p,order=6):
        t,p=np.broadcast_arrays(t,p);z=np.column_stack((t.ravel(),p.ravel()))
        mat=self.basis.matrices(*z.T,count=order);d=[(m@self.co)*self.units for m in mat]
        dest=z+d[0];J=np.broadcast_to(np.eye(2),(len(z),2,2)).copy()
        J[:,:,0]+=d[1]/self.span;J[:,:,1]+=d[2]
        if order!=6:return dest,J
        H=np.zeros((len(z),2,2,2));H[:,:,0,0]=d[3]/self.span**2
        H[:,:,0,1]=H[:,:,1,0]=d[4]/self.span;H[:,:,1,1]=d[5]
        return dest,J,H
    def at(self,t,p):
        t,p=np.broadcast_arrays(t,p);want=np.column_stack((t.ravel(),p.ravel()));z=want.copy()
        units=np.array([self.span,float(self.scale)])
        for _ in range(75):
            got,J=self.forward(*z.T,3);err=got-want
            size=np.max(np.abs(err)/units,axis=1)
            if float(np.max(size))<2.e-12:break
            step=np.linalg.solve(J,err[:,:,None])[:,:,0];proposal=z-step
            after=self.forward(*proposal.T,3)[0]-want
            improved=np.max(np.abs(after)/units,axis=1)<.9*size
            z=np.where(improved[:,None],proposal,z-err)
        got,J,H=self.forward(*z.T,6)
        if np.max(abs(got-want)/units)>2.e-10:raise ArithmeticError('two-component inverse failed its actual forward residual')
        inv=np.linalg.inv(J);hh=-np.einsum('nia,nabc,nbj,nck->nijk',inv,H,inv,inv,optimize=True)
        return z,inv,hh
