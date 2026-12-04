"""A complete fixed-azimuth surface from smooth bounded-turn arcs and three positive dwell lengths."""
import numpy as np
from numpy.polynomial.legendre import leggauss
import r938_close_every_earlier_wide_meridian_with_two_ordered_bernstein_fields_of_bounded_planar_curvature as old

prod=old.G.us
inv=old.G.ui
constant=old.constant

def compose(x,v,d,dd):return np.stack((v,d*x[1],d*x[2]+.5*dd*x[1]**2))
def sine(x):return compose(x,np.sin(x[0]),np.cos(x[0]),-np.sin(x[0]))
def cosine(x):return compose(x,np.cos(x[0]),-np.sin(x[0]),-np.cos(x[0]))
def power(x,n):
    v=x[0]
    return compose(x,v**n,n*v**(n-1),n*(n-1)*v**(n-2))
def root(x):return compose(x,np.sqrt(x[0]),.5/np.sqrt(x[0]),-.25*x[0]**-1.5)
def atan(x):return compose(x,np.arctan(x[0]),1/(1+x[0]**2),-2*x[0]/(1+x[0]**2)**2)
def one(x):return constant(np.ones_like(x[0]))
def vector(theta):return np.stack((sine(theta),cosine(theta)),axis=-1)
def clamp(x):
    return np.where((x[0]<0)[None],np.zeros_like(x),np.where((x[0]>1)[None],one(x),x))


class Block:
    def __init__(self,start,end,length,kind,rate=None):
        self.a=start;self.d=end-start;self.w=length;self.kind=kind;self.rate=rate

    def angles(self,v):
        ex=(slice(None),)+(None,)*(v.ndim-self.a.ndim)+(slice(None),)
        a,d=self.a[ex],self.d[ex]
        b=one(v)
        if self.kind=='transition':
            z=b-2*v;factor=15/14
            smooth=factor*(v-(b-power(z,15))/30)
            ds=factor*(b-power(z,14))
            return a+prod(d,smooth),prod(d,ds)
        if self.kind=='first':
            f=prod(v,power(b-v,3));df=prod(power(b-v,2),b-4*v)
        elif self.kind=='last':
            f=-prod(b-v,power(v,3));df=prod(power(v,2),4*v-3*b)
        else:return a+0*v,0*v
        half=(prod(self.w,self.rate))[ex]
        return a+prod(half,f),prod(half,df)

    def primitive(self,v,xq,wq):
        y=v[:,None,:]*xq[None,:,None]
        th,_=self.angles(y)
        avg=np.einsum('q,aqnc->anc',wq,vector(th))
        return prod(prod(self.w,v)[:,:,None],avg)


class Meridians:
    def __init__(self,P,Q,length,B,parameters,order=35):
        self.P=P;self.Q=Q;self.L=float(length);self.B=float(B)
        self.co=np.asarray(parameters,float);self.nodes,self.mass=leggauss(order)
        self.nodes=(self.nodes+1)/2;self.mass/=2;self.cache={}

    def data(self,u):
        key=u.tobytes()
        if key in self.cache:return self.cache[key]
        Z,R,p,rpp,_=self.P.read(u);Y,S,q,spp,_=self.Q.read(u)
        dZ=Y-Z;dR=S-R
        left,right=atan(p),atan(q)
        k0,k1=old.curvature(p,rpp),old.curvature(q,spp)
        z=constant(np.full_like(u,.006));base=atan(prod(dR,inv(dZ)))
        ss=np.stack((np.sin(u)**2,np.sin(2*u),np.cos(2*u)))
        eff=[]
        for i in range(3):
            # The three smoothly varying heading limits use genuine physical azimuth.
            anchor=ss*(self.co[2*i+1]-self.co[2*i]);anchor[0]+=self.co[2*i]
            eff.append(anchor)
        minus,mid,plus=eff
        # Smooth saturation keeps each complete meridian an upward graph.
        def bounded(x):
            s=1.545;y=np.tanh(x[0]/s)
            return compose(x,s*y,1-y*y,-2*y*(1-y*y)/s)
        angles=[bounded(base+minus),bounded(base+mid),bounded(base+plus)]
        if self.co[6]<0:angles=angles[::-1]
        stations=[left,*angles,right]
        moves=[Block(left,left,z,'first',k0)]
        eps=constant(np.full_like(u,.0012**2))
        for a,b in zip(stations,stations[1:]):
            duration=root(prod(b-a,b-a)+eps)*(15/(14*self.B))
            moves.append(Block(a,b,duration,'transition'))
        moves.append(Block(right,right,z,'last',k1))
        unit=constant(np.ones_like(u))
        W=sum((m.w for m in moves),0*unit)
        disp=sum((m.primitive(unit,self.nodes,self.mass) for m in moves),np.zeros((3,len(u),2)))
        target=np.stack((self.L*unit-W,dR-disp[:,:,0],dZ-disp[:,:,1]),axis=-1)
        V=np.stack([np.concatenate((unit[:,:,None],vector(a)),axis=-1) for a in angles],axis=-1)
        mat=V[0]
        if np.min(abs(np.linalg.det(mat)))<1e-7:raise ArithmeticError('Degenerate three-direction simplex')
        solve=lambda b:np.linalg.solve(mat,b[:,:,None])[:,:,0]
        m0=solve(target[0]);m1=solve(target[1]-np.einsum('nij,nj->ni',V[1],m0))
        m2=solve(target[2]-np.einsum('nij,nj->ni',V[1],m1)-np.einsum('nij,nj->ni',V[2],m0))
        dwell=np.stack((m0,m1,m2));segments=[moves[0]]
        for i in range(3):segments.extend((moves[i+1],Block(angles[i],angles[i],dwell[:,:,i],'dwell')))
        segments.extend((moves[-2],moves[-1]))
        start=0*unit;point=np.stack((R,Z),axis=-1);slots=[]
        for seg in segments:
            slots.append((start,point,seg))
            point=point+seg.primitive(unit,self.nodes,self.mass);start=start+seg.w
        margin=dwell[0].min(axis=1)
        terminal=point-np.stack((S,Y),axis=-1)
        diagnostic=dict(dwell=float(margin.min()),minimum_total_free_time=float((self.L-W[0]).min()),
                        endpoint_angular_residual=abs(terminal).max(axis=(1,2)).tolist(),
                        endpoint_time_residual=abs(start-self.L*unit).max(axis=1).tolist(),
                        largest_terminal_curvature=float(max(abs(k0[0]).max(),abs(k1[0]).max())))
        self.cache[key]=(slots,diagnostic,margin,dwell[0]);return self.cache[key]

    def paired(self,s,u):
        slots,d,_,_=self.data(u)
        if d['dwell']<=0:raise ArithmeticError('The proposed positive durations fail')
        F=np.zeros((6,len(u),2));taken=np.zeros(len(u),bool)
        for j,(start,point,seg) in enumerate(slots):
            raw=prod(constant(s)-start,inv(seg.w))
            mask=(~taken)&((raw[0]<=1+1e-12)|(j==len(slots)-1))
            if not mask.any():continue
            # At an actual seam retain the one-sided derivative of the selected block.
            safe=np.where(mask[None],raw,clamp(raw))
            C=point+seg.primitive(safe,self.nodes,self.mass)
            th,dth=seg.angles(safe);T=vector(th);A=dth[0]/seg.w[0]
            values=np.stack((C[0],T[0],C[1],A[:,None]*np.column_stack((np.cos(th[0]),-np.sin(th[0]))),T[1],2*C[2]))
            F[:,mask]=values[:,mask];taken|=mask
        er=np.column_stack((np.cos(u),np.sin(u),np.zeros_like(u)));et=np.column_stack((-er[:,1],er[:,0],er[:,2]))
        dst=F[:,:,0,None]*er[None];dst[2]+=F[0,:,0,None]*et
        dst[4]+=F[1,:,0,None]*et;dst[5]+=2*F[2,:,0,None]*et-F[0,:,0,None]*er;dst[:,:,2]=F[:,:,1]
        return dst

    def tensor(self,s,u):return np.stack([self.paired(np.full_like(u,v),u) for v in s],axis=1)
