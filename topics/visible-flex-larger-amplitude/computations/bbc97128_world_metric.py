"""One radial station of the Cartesian arclength-clock, curvature and mirror-ball objectives."""
import numpy as np
from bbc97128_arclength_clock import clock

class Bridge:
    def fields(self,x):
        xc=np.split(x,np.cumsum(self.nc)[:-1])
        data=self.base+np.stack([a@v for a,v in zip(self.b,xc)],axis=1)
        center=self.ob+np.array([m@v for m,v in zip(self.OM,xc)])
        return data,center

    def build(self,x,jac=False):
        U,O=self.fields(x);X,S,V,SS,SV,VV=U;m=X.shape[1]
        dot=lambda a,b:np.einsum('ij,ij->j',a,b)
        E=dot(S,S);G=dot(V,V);F=dot(S,V)
        normal=np.cross(S.T,V.T).T;area=np.maximum(np.linalg.norm(normal,axis=0),1e-12);normal/=area
        l,h,n=dot(normal,SS),dot(normal,SV),dot(normal,VV)
        disp=X-O[:,None];radius=np.maximum(np.linalg.norm(disp,axis=0),1e-12)
        def d(i,W,I=None):
            if I is None:return np.column_stack([W[c,:,None]*self.b[c][i] for c in range(3)])
            return np.column_stack([W[c,I,None]*self.b[c][i,I] for c in range(3)])
        if jac:
            de=d(1,2*S);df=d(1,V)+d(2,S);dg=d(2,2*V)
            dwprod=d(2,SV)+d(4,V)
            a,b,_,_=clock(S,V,SV,1,m,(de,df,dg,dwprod),self.gauge)
        else:a,b,_,_=clock(S,V,SV,1,m,gauge=self.gauge)
        rows=[a,b]
        if self.arc_fair>0:
            w=np.sqrt(G);wb=w.mean()
            if jac:
                dw=dg/(2*w[:,None]);rows.append(self.arc_fair*(dw/wb-dw.mean(0)[None,:]*(w/wb**2)[:,None]))
            else:rows.append(self.arc_fair*(w/wb-1))
        if self.cw>0:
            H=(l*G-2*h*F+n*E)/(2*area**2)
            K=(l*n-h*h)/area**2;disc=np.sqrt(np.maximum(0,H*H-K))
            for eigen in (H+disc,H-disc):
                a1=l-eigen*E;b1=h-eigen*F;b2=n-eigen*G
                use=abs(a1)>abs(b2);ca=np.where(use,b1,b2);sa=np.where(use,-a1,-b1)
                size=np.hypot(ca,sa);bad=size<1e-12;ca[bad]=1;sa[bad]=0;size[bad]=1;ca/=size;sa/=size
                direction=ca*S+sa*V;W=ca*ca*SS+2*ca*sa*SV+sa*sa*VV
                denominator=np.maximum(dot(direction,direction),1e-12);z=dot(normal,W);curv=z/denominator
                gap=abs(curv)-self.kr
                if jac:
                    I=gap>0;block=np.zeros((m,len(x)))
                    if I.any():
                        P=(W-normal*z)/area
                        d1=d(1,np.cross(V.T,P.T).T-2*ca*direction*curv,I)+d(2,np.cross(P.T,S.T).T-2*sa*direction*curv,I)
                        d2=(ca[I]**2)[:,None]*d(3,normal,I)+(2*ca[I]*sa[I])[:,None]*d(4,normal,I)+(sa[I]**2)[:,None]*d(5,normal,I)
                        block[I]=(self.cw*np.sign(curv[I])/denominator[I])[:,None]*(d1+d2)
                    rows.append(block)
                else:rows.append(self.cw*np.maximum(gap,0))
        if self.ball_weight>0:
            for c in range(3):
                gap=self.mirror_ball*abs(normal[c])-abs(X[c])
                if jac:
                    I=gap>1e-15;block=np.zeros((m,len(x)))
                    if I.any():
                        P=-normal*normal[c];P[c]+=1;P/=area
                        dx=np.zeros_like(X);dx[c]=np.sign(X[c])
                        dn=d(1,np.cross(V.T,P.T).T,I)+d(2,np.cross(P.T,S.T).T,I)
                        block[I]=self.ball_weight*((self.mirror_ball*np.sign(normal[c,I]))[:,None]*dn-d(0,dx,I))
                    rows.append(block)
                else:rows.append(self.ball_weight*np.maximum(gap,0))
        if self.support_weight>0:
            inward=dot(normal,X);gap=self.support+inward
            if jac:
                I=gap>0;block=np.zeros((m,len(x)))
                if I.any():
                    P=(X-normal*inward)/area
                    block[I]=self.support_weight*(d(1,np.cross(V.T,P.T).T,I)+d(2,np.cross(P.T,S.T).T,I)+d(0,normal,I))
                rows.append(block)
            else:rows.append(self.support_weight*np.maximum(gap,0))
        if jac:
            I=radius>self.rb;block=np.zeros((m,len(x)))
            if I.any():block[I]=np.column_stack([self.rw*disp[c,I,None]/radius[I,None]*self.proj[c][I] for c in range(3)])
            rows.append(block)
            return np.vstack(rows)
        rows.append(self.rw*np.maximum(radius-self.rb,0))
        return np.concatenate(rows)
