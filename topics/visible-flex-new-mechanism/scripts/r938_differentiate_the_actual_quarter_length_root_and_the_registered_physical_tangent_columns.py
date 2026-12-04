"""Position and tangent variations of one fixed physical arclength registration."""
from math import comb
import numpy as np
from scipy.interpolate import BSpline

import r938_register_a_full_quarter_latitude_by_its_signed_convex_length_root_and_one_monotone_angular_primitive as arc


class PositionControls:
    def __init__(self,L,knots,angular_modes):
        self.L=L;self.angular_modes=angular_modes
        knots=np.asarray(knots,dtype=float)*L
        if len(knots)<4 or np.any(np.diff(knots)<=0) or knots[0]!=0 or knots[-1]!=L:raise ValueError('Invalid radial control knots')
        t=np.r_[[0.]*3,knots,[L]*3];n=len(t)-4
        self.radial=BSpline(t,np.eye(n)[:,3:-3],3,extrapolate=False)
        self.shape=(n-6,angular_modes,3)
        self.parameters=np.zeros(self.shape)
        self.size=self.parameters.size

    def factors(self,s,v,order):
        radial=np.stack([self.radial(s,nu=i) for i in range(order+1)])
        v=np.asarray(v);f=np.pi*np.arange(self.angular_modes)
        wide=np.stack([f[None,:]**i*np.cos(v[:,None]*f[None,:]+i*np.pi/2) for i in range(order+1)])
        mask=np.stack([(3*(i==0)-4*(2*np.pi)**i*np.cos(2*np.pi*v+i*np.pi/2)+(4*np.pi)**i*np.cos(4*np.pi*v+i*np.pi/2))/8
                       for i in range(order+1)])
        angular=np.stack([sum(comb(i,j)*wide[j]*mask[i-j,:,None] for j in range(i+1)) for i in range(order+1)])
        # Exact homogeneous value and first two angular derivatives at both mirrors.
        angular[:,(v==0)|(v==1)]=0.
        return radial,angular

    def __call__(self,s,v):
        R,U=self.factors(s,v,2)
        return np.einsum('ib,jvk,bkc->ijvc',R,U,self.parameters,optimize=True)

    def directions(self,s,v,order=1):
        R,U=self.factors(s,v,order)
        return np.einsum('ib,jvk,cd->ijvcbkd',R,U,np.eye(3),optimize=True).reshape(order+1,order+1,len(v),3,self.size)



def pair(a,b):
    return np.einsum('vc,vcn->vn',a,b,optimize=True)


def times(a,d):
    return a[:,:,None]*d[None,None,:]


class Variations:
    """Differentiate the positive finite length root and both of its radial derivatives."""
    def __init__(self,station,controls,port):
        self.st=st=station;self.controls=controls
        x=st.grid;a,a1,a2=st.a,st.a1,st.a2
        C,H,_,_=st.m.fields(st.s,x,st.width,st.bulge,port)
        D=controls.directions(st.s,x,2);Y=C+a*H
        V=Y[0,1];g=np.linalg.norm(V,axis=1);e=V/g[:,None]
        V1=Y[1,1]+a1*H[0,1]
        V2=Y[2,1]+2*a1*H[1,1]+a2*H[0,1]
        w=np.full(len(x),1/(len(x)-1));w[[0,-1]]*=.5
        fa=st.report['root_derivative']
        dA=-(w@pair(e,a*D[0,1]))/fa
        dV=a*D[0,1]+times(H[0,1],dA);dg=pair(e,dV)
        de=(dV-e[:,:,None]*dg[:,None,:])/g[:,None,None]
        dV1=a*D[1,1]+a1*D[0,1]+times(H[1,1],dA)
        dh=pair(V1,de)+pair(e,dV1)
        dA1=-(w@dh)/fa;dV1+=times(H[0,1],dA1);dh+=pair(e,times(H[0,1],dA1))
        h=np.sum(e*V1,axis=1);second=(np.sum(V1*V1,axis=1)-h*h)/g
        dV2=a*D[2,1]+2*a1*D[1,1]+a2*D[0,1]+times(H[2,1],dA)+2*times(H[1,1],dA1)
        d2=pair(V2,de)+pair(e,dV2)+(2*pair(V1,dV1)-2*h[:,None]*dh-second[:,None]*dg)/g[:,None]
        dA2=-(w@d2)/fa;d2+=pair(e,times(H[0,1],dA2))
        self.da=[dA,dA1,dA2]
        self.dp,self.di=arc.primitive(x,np.stack((dg,dh,d2),axis=1))

    def read(self,v):
        st=self.st;a=[st.a,st.a1,st.a2]
        C,H,_,_=st.m.fields(st.s,v,st.width,st.bulge)
        D=self.controls.directions(st.s,v,2)
        ij=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
        Y=[];dY=[]
        for i,j in ij:
            pos=C[i,j].copy();delta=np.zeros((len(v),3,self.controls.size))
            for k in range(i+1):
                coef=comb(i,k)
                pos+=coef*a[k]*H[i-k,j]
                delta+=coef*(a[k]*D[i-k,j]+times(H[i-k,j],self.da[k]))
            Y.append(pos);dY.append(delta)
        # Recover the original label from the unit-quarter preliminary point v.
        I=st.i(v);vel=st.p(v)[:,0];dI=self.di(v);dvel=self.dp(v)[:,0]
        nodes=st.target_i(st.grid)[:,0]
        ix=np.clip(np.searchsorted(nodes,I[:,0],side='right')-1,0,len(nodes)-2)
        lo=st.grid[ix].copy();hi=st.grid[ix+1].copy()
        for _ in range(44):
            mid=(lo+hi)/2;mask=st.target_i(mid)[:,0]<I[:,0]
            lo=np.where(mask,mid,lo);hi=np.where(mask,hi,mid)
        t=np.where((v==0)|(v==1),v,(lo+hi)/2)
        if st.s==0 or st.s==st.m.L:t=v.copy()
        O=st.target_i(t);W=st.target_p(t);w=W[:,0];wx=st.target_p(t,nu=1)[:,0]
        dt=dI[:,0]/w[:,None]
        uv=arc.Q*vel/w;us=arc.Q*(I[:,1]-O[:,1])/w
        duv=(arc.Q*dvel-uv[:,None]*wx[:,None]*dt)/w[:,None]
        dus=(arc.Q*(dI[:,1]-W[:,1,None]*dt)-us[:,None]*wx[:,None]*dt)/w[:,None]
        p=st.m.axial(st.s)[0][0]
        xs=Y[1]-Y[2]*(us/uv)[:,None];xu=Y[2]/uv[:,None]
        dxu=(dY[2]-xu[:,:,None]*duv[:,None,:])/uv[:,None,None]
        dxs=dY[1]-xu[:,:,None]*dus[:,None,:]-us[:,None,None]*dxu
        metric=np.stack((xs,xu/p));dmetric=np.stack((dxs,dxu/p))
        return np.asarray(Y),np.asarray(dY),metric,dmetric,dict(material_angle=arc.Q*t,
            minimum_angular_speed=float(np.min(uv)),primitive_residual=float(np.max(abs(I[:,0]-O[:,0]))))
