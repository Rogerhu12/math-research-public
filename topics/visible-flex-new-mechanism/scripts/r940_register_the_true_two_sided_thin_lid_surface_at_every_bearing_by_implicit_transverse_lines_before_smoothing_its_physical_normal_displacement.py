"""Solve the actual physical surface intersection and differentiate its two jets before sewing."""
import json,sys
from pathlib import Path
import numpy as np
from sewn_native import J,smooth
from sew import SmoothLobe
from ribbon import forms
def lift(y,k,n):
    return y+n*k[...,None]
def blend(L,R,f,fp,fpp):
    D=L-R;Y=R+f[:,None,None]*D
    Y[:,1]+=fp[:,None]*D[:,0]
    Y[:,3]+=2*fp[:,None]*D[:,1]+fpp[:,None]*D[:,0]
    Y[:,4]+=fp[:,None]*D[:,2]
    return Y
class PhysicalGraph(SmoothLobe):
    def __init__(self,c):
        super().__init__(c,12);self.near=self.delta.copy()
        self.axes=[None]
        for i in range(1,6):
            u=2*np.pi*np.arange(1024)/1024;h=self.raw(i-1,np.full_like(u,self.W[i-1]),u);N=forms(h)[1]
            v=np.fft.rfft(N,axis=0)[:49]/len(u);v[1:]*=2;self.axes.append(v)
        self.worst_residual=0.;self.smallest_transverse=1.;self.smallest_chart=np.inf
    def direction(self,i,u):
        ang,inv=np.unique(u,return_inverse=True);m=np.arange(len(self.axes[i]))
        phase=np.exp(1j*ang[:,None]*m)
        return [(phase@(self.axes[i]*(1j*m[:,None])**j)).real[inv] for j in range(3)]
    def implicit(self,i,x,u):
        # Use a fixed smooth transverse vector. Differentiating it requires no third donor jets.
        M=super().mapped(i,x,u);d=self.near[i];f=1-smooth((x-d)/(2*d))
        fp=-smooth((x-d)/(2*d),1)/(2*d);fpp=-smooth((x-d)/(2*d),2)/(2*d)**2
        L=self.extend(i,x,u);Z=blend(L,M,f,fp,fpp);n,nu,nuu=self.direction(i,u);zero=0*n
        from sewn_native import prog
        zj=J.var(x,1);uj=J.var(u,2);gate=prog(zj,lambda y:self.weight(y,i))
        a=uj+self.wave(uj,i,1)*gate;b=zj+(self.wave(a,i,0)-1)*gate
        p=b.a[0].copy();v=a.a[0].copy();h=np.zeros_like(p)
        for _ in range(9):
            raw=self.raw(i,p,v);F=raw[:,0]-Z[:,0]-h[:,None]*n
            A=np.stack([raw[:,1],raw[:,2],-n],axis=2)
            if np.linalg.norm(F,axis=1).max()<1.4e-15:break
            dz=np.linalg.solve(A,F[...,None])[:,:,0];p-=dz[:,0];v-=dz[:,1];h-=dz[:,2]
        raw=self.raw(i,p,v);F=raw[:,0]-Z[:,0]-h[:,None]*n
        res=float(np.max(np.linalg.norm(F,axis=1)));self.worst_residual=max(self.worst_residual,res)
        A=np.stack([raw[:,1],raw[:,2],-n],axis=2)
        N=np.cross(raw[:,1],raw[:,2]);N/=np.linalg.norm(N,axis=1)[:,None]
        trans=float(np.min(abs((N*n).sum(1))));self.smallest_transverse=min(self.smallest_transverse,trans)
        if res>2e-11 or trans<.5:raise ArithmeticError(('true transverse intersection',i,res,trans))
        first=np.linalg.solve(A,np.stack([Z[:,1],Z[:,2]+h[:,None]*nu],axis=2))
        xx,uu=first[:,:,0],first[:,:,1];Jc=xx[:,0]*uu[:,1]-xx[:,1]*uu[:,0]
        self.smallest_chart=min(self.smallest_chart,float(Jc.min()))
        if Jc.min()<=0:raise ArithmeticError(('implicit material map',i,Jc.min()))
        data=[]
        for j,di,dj,ni,nj,nij in [(3,xx,xx,zero,zero,zero),(4,xx,uu,zero,nu,zero),(5,uu,uu,nu,nu,nuu)]:
            contracted=(di[:,0]*dj[:,0])[:,None]*raw[:,3]+(di[:,0]*dj[:,1]+di[:,1]*dj[:,0])[:,None]*raw[:,4]+(di[:,1]*dj[:,1])[:,None]*raw[:,5]
            add=h[:,None]*nij+di[:,2,None]*nj+dj[:,2,None]*ni
            second=np.linalg.solve(A,(Z[:,j]+add-contracted)[:,:,None])[:,:,0]
            data.append(Z[:,j]+second[:,2,None]*n+add)
        return np.stack([raw[:,0],Z[:,1]+xx[:,2,None]*n,Z[:,2]+uu[:,2,None]*n+h[:,None]*nu,*data],axis=1)
    def mapped(self,i,x,u):
        flag=x<3*self.near[i]
        if not np.any(flag):return super().mapped(i,x,u)
        result=np.empty((len(x),6,3));result[flag]=self.implicit(i,x[flag],u[flag])
        if np.any(~flag):result[~flag]=super().mapped(i,x[~flag],u[~flag])
        return result
def signeddx(w,i,z,u):
    # For the moment integrals keep only the normal graph difference, and avoid subtracting
    # two nearly equal tangent vectors multiplied by inverse powers of the strip width.
    y=w.mapped(i,z,u);l=w.extend(i,z,u);n,nu,nuu=w.direction(i,u);d=y-l
    den=(n*n).sum(1);h=(d[:,0]*n).sum(1)/den
    hu=((d[:,2]-h[:,None]*nu)*n).sum(1)/den
    huu=((d[:,5]-2*hu[:,None]*nu-h[:,None]*nuu)*n).sum(1)/den
    return np.stack([h[:,None]*n,hu[:,None]*n+h[:,None]*nu,
                       huu[:,None]*n+2*hu[:,None]*nu+h[:,None]*nuu],axis=1)
class StableGraph(PhysicalGraph):
    def moments(self,i,z,u):
        A=np.zeros((len(z),3,3));B=np.zeros_like(A);d=self.delta[i]
        for t,w in zip(self.nodes,self.weights):
            x=z*t;delta=signeddx(self,i,x,u)
            bp=smooth(x/d,1)/d;bpp=smooth(x/d,2)/d**2
            A+=w*(z*(-x*bpp-2*bp))[:,None,None]*delta
            B+=w*(z*bpp)[:,None,None]*delta
        return A,B
def main(config,out):
    c=json.loads(config.read_text());out.mkdir(parents=True,exist_ok=True);m=StableGraph(c);d0=m.delta.copy();rows=[]
    for i in range(1,6):
        # Include actual former held peaks and knees of every piece in physical coordinates.
        u=np.unique(np.r_[2*np.pi*(np.arange(107)+.394)/107,5.311091823053639,4.132994577957467+3*np.pi/8])
        left=m.raw(i-1,np.full_like(u,m.W[i-1]),u);right=m.mapped(i,u*0,u)
        first=float(np.max(abs(left[:,:3]-right[:,:3])))
        print('REAL_TRANSVERSE_SEAM',i,first,flush=True)
        for factor,width in ((.25,2048.),(.0625,8192.),(.015625,8192.)):
            m.delta[i]=d0[i]*factor;d=m.delta[i]
            m.tail[i]=W=min(width*d,.009*m.W[i])
            xx=np.unique(np.r_[0.,d*np.array([.125,.375,.625,.875,1]),m.near[i]*np.array([1.37,2.14,3]),
                W*np.array([.13,.38,.61,.89,1]),m.hr[i],.01536])
            xx,uu=np.meshgrid(xx,u,indexing='ij');x=xx.ravel();t=uu.ravel()
            Y=m.local(i,x,t);before=m.mapped(i,x,t);g,N,area,k,_=forms(Y);ko=forms(before)[3]
            kmax=float(abs(k).max());idx=int(abs(k).argmax()//2)
            r=dict(piece=i,thin_width=float(d),tail_width=float(W),seam_first=first,maximum_bend=kmax,
                   source_bend=float(abs(ko).max()),minimum_area=float(area.min()),peak=[float(x[idx]),float(t[idx])],
                   maximum_normal_shift=float(abs(((Y-before)[:,0]*forms(before)[1]).sum(1)).max()),
                   transverse=m.smallest_transverse,numerical_root_residual=m.worst_residual,minimum_chart=m.smallest_chart)
            print('TRUE_GRAPH_SURGERY',json.dumps(r),flush=True);rows.append(r)
            np.savez_compressed(out/f'physical-transverse-{i}-{factor:g}.npz',x=x,u=t,jets=Y,original=before)
            (out/'all-transverse-patch-audits.json').write_text(json.dumps(rows,allow_nan=False))
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
