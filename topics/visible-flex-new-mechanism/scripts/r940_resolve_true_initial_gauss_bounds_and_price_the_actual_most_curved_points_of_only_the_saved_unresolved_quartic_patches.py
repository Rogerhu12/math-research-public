"""Separate the true initial Gaussian-curvature gate from the two focal pencils and check the worst remaining physical points."""
from pathlib import Path
from itertools import islice
import subprocess
import numpy as np
from scipy.spatial import ConvexHull,distance
import spline,directed_hodge
import geometry as E
from density_mob import data,grid
BODY=r'''
V at(const Net&w,I a,I b){V line[6];for(int i=0;i<=w.du;i++){V v[6];for(int j=0;j<=w.dv;j++)v[j]=w.p[i][j];
 for(int j=0;j<w.dv;j++)for(int k=0;k<w.dv-j;k++)v[k]=addv(scalev(1-b,v[k]),scalev(b,v[k+1]));line[i]=v[0];}
 for(int j=0;j<w.du;j++)for(int k=0;k<w.du-j;k++)line[k]=addv(scalev(1-a,line[k]),scalev(a,line[k+1]));return line[0];}
int go(){
 setup();auto X=loadphase(0);ifstream q("world/initial-pending-true-centers.txt");ofstream o("world/directed-initial-true-centers.txt");o<<setprecision(17);int idx,u,v;V prior;
 for(int k=0;q>>idx>>u>>v;k++){Net n0(X[idx]),x=n0.derivative(0),y=n0.derivative(1);I s=I(u)/32,t=I(v)/32;
   V P=at(n0,s,t),a=at(x,s,t),b=at(y,s,t),raw=cross3(a,b);I area2=length_sq(raw);V N=scalev(1/root(area2),raw);
   I bu=dot3(N,at(x.derivative(0),s,t)),bv=dot3(N,at(y.derivative(1),s,t)),bm=dot3(N,at(x.derivative(1),s,t));
   I K=(bu*bv-sq(bm))/area2,tr=(length_sq(a)*bv+length_sq(b)*bu-2*dot3(a,b)*bm)/area2;
   I disc=sq(tr)-4*K;if(disc.l<=0)throw 8;I km=(tr-root(disc))/2,kp=(tr+root(disc))/2;
   I ds=k==0?I(0):length_sq(subv(P,prior));I chord=ds.l>0?root(ds):I(0);
   o<<idx<<" "<<u<<" "<<v<<" "<<K.l<<" "<<K.h<<" "<<km.l<<" "<<km.h<<" "<<kp.l<<" "<<kp.h<<" "<<chord.l<<" "<<chord.h<<"\n";prior=P;
 }return 0;}
}
int main(){return marked_energy::go();}
'''
def main():
 p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);lo=np.full(7209,np.inf);hi=-lo.copy();counts=np.zeros(7209,int);gauss_bad=0
 full=np.loadtxt(p/'initial-intrinsic-focal-quartic-certificate.txt');N=0
 with (p/'outstanding-initial-intrinsic-and-focal-patches.txt').open() as f:
    while True:
        block=list(islice(f,125000))
        if not block:break
        a=np.loadtxt(block,ndmin=2);ids=a[:,0].astype(int);np.add.at(counts,ids,1);np.minimum.at(lo,ids,a[:,4]);np.maximum.at(hi,ids,a[:,5])
        gauss_bad+=int(sum(a[:,3]==0));N+=len(ids)
 assert N==int(full[3]);active=np.flatnonzero(counts);C=np.fromfile(p/'canonical-period-world-knots.bin','<f8',count=81*89*3).reshape(81,89,3)
 points=[];worst=[]
 for group in np.array_split(active,max(1,(len(active)+50)//51)):
    loc=np.array([(i,u,v) for i in group for u in range(1,32,2) for v in range(1,32,2)])
    z=np.c_[(loc[:,0]//89+loc[:,1]/32)/81,(loc[:,0]%89+loc[:,2]/32)/89]
    W=E.Basis(z,81,89,2).jets(C);cur=data(W)[3];m=np.abs(cur).max(1);ii=np.argsort(m)[-4:];worst.extend([(float(m[k]),loc[k].tolist()) for k in ii])
 ww=sorted(worst,reverse=True)[:7]
 # Two actual sites give a lower diameter in the same material chart.
 z=grid(81,89).reshape(-1,2);X=E.Basis(z,81,89,0).jets(C)[:,0];ids=ConvexHull(X).vertices
 i,j=np.unravel_index(np.argmax(distance.cdist(X[ids],X[ids])),(len(ids),len(ids)))
 marks=[q for _,q in ww]+[[ids[i],0,0],[ids[j],0,0]];np.savetxt(o/'initial-pending-true-centers.txt',marks,fmt='%d')
 c=spline.CPP.replace('constexpr int n=81,m=73','constexpr int n=81,m=89').replace('world/world-time-spline-sites.bin','previous/canonical-period-world-knots.bin').replace('int main(int argc,char**argv){','int original_main(int argc,char**argv){')
 d=directed_hodge.SOURCE
 Path('pointcurvature.cpp').write_text(c+d[:d.index('JetVector series(')]+BODY)
 subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','pointcurvature.cpp','-o','pointcurvature'],check=True)
 subprocess.run(['./pointcurvature'],check=True);r=np.loadtxt(o/'directed-initial-true-centers.txt');mx=max(0.,-r[0,6],r[0,7])
 kl=min(full[4],(lo[active]-2e-5*np.maximum(1.,abs(lo[active]))).min());kh=max(full[5],(hi[active]+2e-5*np.maximum(1.,abs(hi[active]))).max())
 print('all inherited true K and unresolved exact focal-site test',N,len(active),gauss_bad,kl,kh,'worst focal lower',mx,'initial D lower',r[-1,-2],'physical product lower',mx*r[-1,-2]/10,'first witness',r[0].tolist(),flush=True)
 np.savez_compressed(o/'complete-initial-gauss-and-pending-focal-address-groups.npz',lower=lo,upper=hi,counts=counts)
if __name__=='__main__':main()
