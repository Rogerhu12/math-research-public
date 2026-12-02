"""Actual position and all five independent spatial derivatives of a repaired shell.

The field supplied at construction is the original R9009 WindowField.
Keep FixedReference(original) as the target when using these new positions.
"""
import numpy as np
from forced_outer_jet import OuterJet
from forced_outer_release import weight

class ReleasedField:
    def __init__(self,original,raw,model):
        from window_fixed_fit import angular
        self.original=original
        self.outer=OuterJet(original,raw)
        self.desc=raw['desc']
        self.mode=int(self.desc[:,0].max()//3)
        self.projected=model.startswith('n:')
        parts=model.split('#');self.cap=list(map(float,parts[1].split('/'))) if len(parts)>1 else None
        spec=parts[0].removeprefix('n:').split('@')
        self.start,self.end,self.width=map(float,spec[0].split('/'))
        self.middle=list(map(float,spec[1].split('/'))) if len(spec)>1 else None
        self.angular=angular
        self.cache={}
    def angle_data(self,u):
        key=u.tobytes()
        if key not in self.cache:
            desc,ang=self.angular(u,self.mode);assert np.array_equal(desc,self.desc)
            N=self.outer.delta(u,choice='normal')
            D=self.outer.delta(u,choice='normal_patch') if self.projected else self.outer.delta(u,base=True)
            self.cache[key]=(ang,N,D)
        return self.cache[key]
    def jets(self,y,u):
        y=np.asarray(y);u=np.asarray(u)
        base=self.original.jets(y,u)[:6]
        ang,(N,Nu,Nuu),D=self.angle_data(u)
        q=weight(y,self.start,self.end)
        if self.middle:
            g,h,i,j=self.middle
            aa=weight(y,g,h);bb=weight(y,i,j);aa=[1-aa[0],-aa[1],-aa[2]]
            mid=[aa[0]*bb[0],aa[1]*bb[0]+aa[0]*bb[1],aa[2]*bb[0]+2*aa[1]*bb[1]+aa[0]*bb[2]]
            q=[v-m for v,m in zip(q,mid)]
        mask=[1-q[0],-q[1],-q[2]]
        f=self.outer.physical_scale(y,self.width)
        hj=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
        C={(i,j):np.einsum('yk,ukc->yuc',self.outer.sp(y,nu=i),ang[j],optimize=True) for i,j in hj}
        if self.projected:
            nn=lambda arr,n:np.einsum('yuj,uj->yu',arr,n)[:,:,None]
            P=nn(C[0,0],N);Py=nn(C[1,0],N);Pu=nn(C[0,1],N)+nn(C[0,0],Nu)
            Pyy=nn(C[2,0],N);Pyu=nn(C[1,1],N)+nn(C[1,0],Nu)
            Puu=nn(C[0,2],N)+2*nn(C[0,1],Nu)+nn(C[0,0],Nuu)
            pc={(0,0):P*N,(1,0):Py*N,(0,1):Pu*N+P*Nu,(2,0):Pyy*N,
                (1,1):Pyu*N+Py*Nu,(0,2):Puu*N+2*Pu*Nu+P*Nuu}
        else:
            pc=C
        ans=[]
        for k,(i,j) in enumerate(hj):
            val=base[k]+C[i,j]-mask[0][:,None,None]*pc[i,j]+f[i][:,None,None]*D[j]
            if i:val-=i*mask[1][:,None,None]*pc[i-1,j]
            if i==2:val-=mask[2][:,None,None]*pc[0,0]
            if self.cap:
                yc,hw,cur=self.cap;qt=np.clip((y-yc)/hw,-1,1);one=1-qt*qt
                cap=[cur*hw*hw*one**3/6,-cur*hw*qt*one**2,-cur*one*(1-5*qt*qt)]
                comp=1 if j==1 else 0
                val[:,:,comp]+=(-1 if j==2 else 1)*cap[i][:,None]
            ans.append(val)
        return tuple(ans)
