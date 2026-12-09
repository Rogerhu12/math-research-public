"""Improve the two directional cut radii of the single actual initial
cardinal quintic. All 208 moving pieces and their old trees stay untouched.
"""
from pathlib import Path
from fractions import Fraction
from math import comb,factorial
import json,subprocess
import numpy as np
from scipy.spatial import cKDTree
import spline,finite_cov,pairs

DRIVER=r'''
long long fc=0,fp=0,fu=0;
ofstream pending_focal;
void initial_focal(const P&p,int id,int depth,long long path,int &budget){
 ++fc;--budget;Slab slab{{p,p}};Decision z=nonlinear(slab);
 if(z.pass){++fp;return;}
 if(depth>=23||budget<=0){++fu;pending_focal<<id<<" "<<depth<<" "<<path<<endl;return;}
 int axis=z.split==2?depth%2:z.split;P a,b;divideP(p,a,b,axis);
 initial_focal(a,id,depth+1,4*path+2*axis,budget);
 initial_focal(b,id,depth+1,4*path+2*axis+1,budget);
}
int main(){
 setup();double plus,minus;if(!(ifstream("signed-radii.txt")>>minus>>plus))return 3;
 rm=I(minus);rp=I(plus);r=I(max(plus,minus));radius_upper=r.h;
 early=loadphase(0);late=early;tiles.resize(n*m);I volume=0,area=0,mean=0;
 pending_focal.open("world/initial-signed-focal-unresolved.txt");
 for(int i=0;i<n*m;i++){
  int budget=8191;initial_focal(early[i],i,0,0,budget);
  auto tile=spatial(early[i],late[i]);tiles[i]=tile;
  auto jt=jets(early[i]);V nn=cross3(jt[0],jt[1]);I D=length_sq(nn);
  if(D.l<=0)return 4;
  volume=volume+dot3(tile.x,nn)/I(3);area=area+root(D);
  mean=mean+(length_sq(jt[1])*dot3(nn,jt[2])-I(2)*dot3(jt[0],jt[1])*dot3(nn,jt[3])+length_sq(jt[0])*dot3(nn,jt[4]))/(I(2)*D);
 }
 if(volume.l<=0&&volume.h>=0)return 5;
 window_table();hierarchy(0,0,n,m);refine_limit=2047;
 unresolved.open("world/initial-signed-remote-unresolved.txt");search_pair(0,0,0);
 cout<<setprecision(17)<<"signed-initial-result "<<minus<<" "<<plus<<" "<<fc<<" "<<fp<<" "<<fu<<" "<<visit<<" "<<disjoint<<" "<<station<<" "<<near<<" "<<finevis<<" "<<openpairs<<" "<<volume.l<<" "<<volume.h<<" "<<area.l<<" "<<area.h<<" "<<mean.l<<" "<<mean.h<<endl;
}
'''

def sample(K):
    n,m=K.shape[:2];a,b=113,127
    q=np.stack(np.meshgrid((np.arange(a)+.431)/a,(np.arange(b)+.272)/b,indexing='ij'),axis=-1).reshape(-1,2)
    def weight(x,N):
        h=x*N;lo=np.floor(h).astype(int);v=h-lo;out=[]
        for k in (0,1,2):
            rows=[]
            for j in range(6):
                z=5-j;w=sum((-1)**i*comb(6,i)*(v+z-i)**(5-k) for i in range(z+1))
                rows.append(w*N**k/factorial(5-k))
            out.append(np.array(rows).T)
        return (lo[:,None]+np.arange(6)-2)%N,out
    i,l=weight(q[:,0],n);j,h=weight(q[:,1],m);P=K[i[:,:,None],j[:,None,:]]
    W=np.stack([np.einsum('ni,nj,nijc->nc',l[x],h[y],P) for x,y in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))],axis=1)
    X=W[:,0];T=W[:,1:3];N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    G=T@T.transpose(0,2,1);B=np.einsum('nic,nc->ni',W[:,3:],N)[:,[0,1,1,2]].reshape(-1,2,2)
    L=np.linalg.inv(np.linalg.cholesky(G));k=np.linalg.eigvalsh(L@B@L.transpose(0,2,1))
    tree=cKDTree(X);out=[]
    for sign,v in ((-1,-k[:,0]),(1,k[:,1])):
        peak=v.max()
        for radius in (.264,.31,.40,.52):
            _,ix=tree.query(X+sign*radius*N,k=18);d=X[ix]-X[:,None];dd=(d*d).sum(axis=2)
            val=2*sign*np.einsum('nvi,ni->nv',d,N)/np.maximum(1e-24,dd);val[dd<1e-15]=-np.inf
            peak=max(peak,val.max())
        out.append(1/peak)
    return out

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    a=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz')
    den=int(a['denominator']);I=a['controls'][0]
    if den<=0 or den&(den-1) or np.max(abs(I))>=2**52:raise ArithmeticError('exact initial floating conversion')
    K=I.astype(np.float64)/den;n,m=K.shape[:2];K.tofile(o/'world-time-spline-sites.bin')
    observed=sample(K);base=.263241983
    chosen=[np.floor((base+np.clip(.58*(x-base),.00008,.043))*1e6)/1e6 for x in observed]
    Path('signed-radii.txt').write_text(' '.join(format(t,'.17g') for t in chosen))
    code=spline.CPP.split('void chase(')[0].replace('constexpr int n=81,m=73;',f'constexpr int n={n},m={m};')
    cov=finite_cov.SOURCE.split('long long active_count')[0]
    cov=cov.replace('M[a][0][k]=G+r*cur;M[a][1][k]=G-r*cur;','M[a][0][k]=G+rm*cur;M[a][1][k]=G-rp*cur;')
    if 'G+rm*cur' not in cov:raise ArithmeticError('asymmetric focal kernel')
    tree=pairs.EXTRA.split('int main(){')[0]
    old='V d=subv(a.x,b.x);if(length_sq(d).l>sq(2*I(radius_upper)).h)return 1;'
    new='''V d=subv(a.x,b.x);I aa=dot3(scalev(-1,d),cross3(a.u,a.v)),bb=dot3(d,cross3(b.u,b.v));
    I allowed=I(radius_upper);if(aa.l>0&&bb.l>0)allowed=rp;
    if(aa.h<0&&bb.h<0)allowed=rm;
    if(length_sq(d).l>sq(2*allowed).h)return 1;'''
    if old not in tree:raise ArithmeticError('asymmetric two-foot kernel')
    tree=tree.replace(old,new).replace('depth>=14','depth>=23')
    tree=tree.replace('long long address,int &count','std::string address,int &count')
    tree=tree.replace('address*16+8',"address+'8'").replace('address*16+9',"address+'9'")
    tree=tree.replace('address*16+2*dim+1',"address+char('1'+2*dim)").replace('address*16+2*dim',"address+char('0'+2*dim)")
    tree=tree.replace('t,ai,bi,0,0,count','t,ai,bi,0,std::string(),count')
    if 'address*16' in tree:raise ArithmeticError('complete pair-tree addresses')
    Path('init-signed.cpp').write_text(code+'I rm,rp;\n'+cov+tree+DRIVER)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','init-signed.cpp','-o','init-signed'],check=True)
    z=subprocess.run(['./init-signed'],check=True,capture_output=True,text=True).stdout.strip()
    (o/'world-time-spline-sites.bin').unlink()
    print('initial-observed-then-directed',observed,chosen,z,flush=True)
    (o/'initial-two-sided-cut-proof-summary.json').write_text(json.dumps(dict(observed=observed,radius=chosen,coverage=z)))
if __name__=='__main__':main()
