"""A compensated six-jet evaluation of the same C2 physical sewing in true transverse coordinates."""
from pathlib import Path
import json,sys
import numpy as np
from implicit import PhysicalGraph
from sew import smooth
from ribbon import forms
class AccelerationGraph(PhysicalGraph):
    def __init__(self,c):
        super().__init__(c);self.nodes,self.weights=np.polynomial.legendre.leggauss(8)
        self.nodes=(1+self.nodes)/2;self.weights/=2
    def old_difference(self,i,x,u):
        # In the region of integration the true intersection is L+h n. Its first and
        # second tangential derivatives are evaluated from the same two-jet root.
        return self.mapped(i,x,u)-self.extend(i,x,u)
    def evaluate_moments(self,i,z,u):
        d=self.delta[i];A=np.zeros((len(z),3,3));B=np.zeros_like(A)
        for t,w in zip(self.nodes,self.weights):
            s=t*z;delta=self.old_difference(i,s,u);f=smooth(s/d);fp=smooth(s/d,1)/d;fpp=smooth(s/d,2)/d**2
            mass=1-f
            av=np.stack([s[:,None]*mass[:,None]*delta[:,3],
                         (s*fp-mass)[:,None]*delta[:,4],(-s*fpp-2*fp)[:,None]*delta[:,5]],axis=1)
            bv=np.stack([-mass[:,None]*delta[:,3],-fp[:,None]*delta[:,4],fpp[:,None]*delta[:,5]],axis=1)
            A+=(w*z)[:,None,None]*av;B+=(w*z)[:,None,None]*bv
        return A,B
    def local(self,i,x,u):
        R=self.mapped(i,x,u);d=self.delta[i];W=self.tail[i]
        inside=(x<d);outer=(x>=d)&(x<W)
        if inside.any():
            s=x[inside];v=u[inside];P=R[inside].copy();L=self.extend(i,s,v);diff=P-L
            A,B=self.evaluate_moments(i,s,v);ch=smooth(s/d)
            K=A+s[:,None,None]*B
            P[:,0]+=K[:,0];P[:,1]+=B[:,0];P[:,2]+=K[:,1]
            P[:,3]=L[:,3]+ch[:,None]*diff[:,3]
            P[:,4]=L[:,4]+ch[:,None]*diff[:,4]+B[:,1]
            P[:,5]=L[:,5]+ch[:,None]*diff[:,5]+K[:,2]
            boundary=s==0
            if boundary.any():P[boundary]=L[boundary]
            R[inside]=P
        if outer.any():
            s=x[outer];v=u[outer];ang,inv=np.unique(v,return_inverse=True)
            A,B=self.evaluate_moments(i,np.full_like(ang,d),ang);B=B[inv]
            K=A[inv]+s[:,None,None]*B
            v=(s-d)/(W-d);h=1-smooth(v);hp=-smooth(v,1)/(W-d);hpp=-smooth(v,2)/(W-d)**2
            add=np.stack([h[:,None]*K[:,0],hp[:,None]*K[:,0]+h[:,None]*B[:,0],h[:,None]*K[:,1],
                hpp[:,None]*K[:,0]+2*hp[:,None]*B[:,0],hp[:,None]*K[:,1]+h[:,None]*B[:,1],
                h[:,None]*K[:,2]],axis=1)
            R[outer]+=add
        return R
def test(w,i,d,W,anglecount,out,tag):
    w.delta[i]=d;w.tail[i]=W
    u=np.unique(np.r_[2*np.pi*(np.arange(anglecount)+.431)/anglecount,5.311091823053639,1.608612881353996,4.779566213949302])
    grid=np.unique(np.r_[0.,d*np.array([.066,.24,.5,.76,.934,1.]),w.near[i]*np.array([1.,1.47,2.52,3.]),
        w.hr[i]*np.array([.31,.67,1.]),W*np.array([.04,.18,.32,.38,.46,.66,.82,1.])])
    x,a=np.meshgrid(grid,u,indexing='ij');x=x.ravel();a=a.ravel();Y=w.local(i,x,a);U=w.mapped(i,x,a)
    G,n,area,k,_=forms(Y);gg,nn,_,kk,_=forms(U);idx=int(abs(k).argmax()//2)
    rad=Y[:,3]-U[:,3];ax=np.einsum('ni,ni->n',n,rad)
    values=dict(piece=i,d=float(d),W=float(W),peak=float(abs(k).max()),original=float(abs(kk).max()),
       minimum_area=float(area.min()),pseudoinverse_cost=float(np.max(np.linalg.cond(Y[:,1:3]))),
       peak_coordinates=[float(x[idx]),float(a[idx])],normal_second_difference=float(ax[idx]),
       observed_position_change=float(np.linalg.norm(Y[:,0]-U[:,0],axis=1).max()),max_normal_turn=float(np.linalg.norm(n-nn,axis=1).max()))
    np.savez_compressed(out/(tag+'.npz'),x=x,u=a,actual=Y,same_physical_chart=U)
    print('COMPENSATED_SEAM',json.dumps(values),flush=True)
    return values
def main(config,out):
    out.mkdir(exist_ok=True,parents=True);w=AccelerationGraph(json.loads(config.read_text()));d0=w.delta.copy();rows=[]
    for i in (4,1,3,5,2):
        # The support of the low-affine tail is kept fixed as the physical transition narrows.
        for j,factor in enumerate([1/128,1/1024,1/8192]):
            W=.020*w.W[i];d=d0[i]*factor
            row=test(w,i,d,W,113,out,f'true-accel-{i}-{j}');rows.append(row)
            (out/'true-acceleration-widths.json').write_text(json.dumps(rows,allow_nan=False))
            # A fresh independent layout verifies each successful physical source.
            if row['peak']<2.00079:
                rows.append(test(w,i,d,W,241,out,f'true-accel-{i}-{j}-held'))
                if rows[-1]['peak']<2.00079:break
        (out/'true-acceleration-widths.json').write_text(json.dumps(rows,allow_nan=False))
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
