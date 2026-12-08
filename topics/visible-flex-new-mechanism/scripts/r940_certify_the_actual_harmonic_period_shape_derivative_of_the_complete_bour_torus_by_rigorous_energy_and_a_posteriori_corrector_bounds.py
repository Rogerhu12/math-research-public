"""Prove true response rank on complete spatial slices, with the minimizing harmonic forms enclosed by trial energies."""
from pathlib import Path
import json
import subprocess
import numpy as np
from scipy.ndimage import spline_filter
import geometry as E
from harm_world import Periods
from affine_prior import D
import directed_hodge as original
import union_world as union

PACK=r'''
int ids[2];
template<class B> B coeff(int d,const array<B,3>&v,const array<B,3>&w){
    if(d==0)return v[0]*w[0]-v[2]*w[2];
    if(d==1)return v[1]*w[1]-v[2]*w[2];
    int a=d==4?1:0,b=d==2?1:2;return v[a]*w[b]+v[b]*w[a];
}
template<class B> array<B,9> packed(const array<B,3>&c,const array<B,3>&v,const array<B,3>&w,
                                   B area2,B area,B a,B b,B d){
    array<B,9> o{};o[0]=a/area;o[1]=b/area;o[2]=d/area;
    for(int k=0;k<2;k++){
        int j=ids[k];B normal=coeff(j,c,c)/area2;
        B x=coeff(j,v,v),y=coeff(j,v,w),z=coeff(j,w,w);
        o[3+3*k]=(x+x)/area+o[0]*normal;
        o[4+3*k]=(y+y)/area+o[1]*normal;
        o[5+3*k]=(z+z)/area+o[2]*normal;
    }return o;
}
'''
DRIVER=r'''
Measure integral(int t,int q){
    is_chart=false;auto body=loadphase(t);
    joint_knot::Bank chartbank("world/trial_"+to_string(q)+".bin",81,73,1);
    auto chart=chartbank.evaluate(0);Measure Z{};
    for(int i=0;i<n;i++)for(int j=0;j<m;j++){
        P a=chart[i*m+j];
        for(int k=0;k<6;k++)for(int l=0;l<6;l++){
            a[k][l][0]=a[k][l][0]+(I(joint_knot::S.num[i])+(I(k)/5)*I(joint_knot::S.num[i+1]-joint_knot::S.num[i]))/I(joint_knot::S.denom);
            a[k][l][1]=a[k][l][1]+(I(joint_knot::U.num[j])+(I(l)/5)*I(joint_knot::U.num[j+1]-joint_knot::U.num[j]))/I(joint_knot::U.denom);
        }
        Measure a0=integrate(body[i*m+j],a,0);
        for(int k=0;k<9;k++)Z[k]=Z[k]+a0[k];
    }return Z;
}
int execute(){
    setup();gauss_setup();ifstream in("world/response-directions.txt");
    ofstream f("world/certified-full-torus-harmonic-response.txt");f<<setprecision(17);cout<<setprecision(17);
    int q,t;
    while(in>>q>>t>>ids[0]>>ids[1]){
        visits=leaves=height=0;auto Z=integral(t,q);
        I det=Z[0]*Z[2]-sq(Z[1]);
        if(det.l<=0||Z[0].l<=0||Z[2].l<=0)throw 97;
        I loss=I(1)-I(1)/det;
        I delta[2]={I(0,max(0.,(loss*Z[0]).h)),I(0,max(0.,(loss*Z[2]).h))};
        std::ofstream checkpoint("world/rigorous-response-integrals.txt",std::ios::app);checkpoint<<std::setprecision(17)<<t;for(I z:Z)checkpoint<<" "<<z.l<<" "<<z.h;checkpoint<<"\n";checkpoint.close();
        I mat[2][2],v[2]={Z[0],Z[2]};
        auto root_upper=[](I x){return x.h<=0?I(0):root(I(x.h));};
        for(int a=0;a<2;a++)for(int j=0;j<2;j++){
            // row a uses pairing (0,a); ambient B has operator norm one so relative energy derivative <=2.
            I er=2*(root_upper(delta[0]*v[a])+root_upper(v[0]*delta[a])+root_upper(delta[0]*delta[a]));
            mat[a][j]=Z[3+3*j+a]+I(-er.h,er.h);
        }
        I den=mat[0][0]*mat[1][1]-mat[0][1]*mat[1][0];
        f<<"slice "<<t<<" col "<<ids[0]<<" "<<ids[1]<<" detV "<<det.l<<" "<<det.h<<" V";
        for(int k=0;k<3;k++)f<<" "<<Z[k].l<<" "<<Z[k].h;
        f<<" true derivative";for(auto&line:mat)for(I x:line)f<<" "<<x.l<<" "<<x.h;
        f<<" determinant "<<den.l<<" "<<den.h<<" leaves "<<leaves<<" visits "<<visits<<" depth "<<height<<"\n";f.flush();
        cout<<"directed physical torus harmonic differential slice "<<t<<" cols "<<ids[0]<<" "<<ids[1]<<" det V ["<<det.l<<","<<det.h<<"] determinant ["<<den.l<<","<<den.h<<"] leaves "<<leaves<<" depth "<<height<<endl;
    }return 0;
}
}
int main(){try{return marked_energy::execute();}catch(int e){cerr<<"certified response interval exit "<<e<<endl;return e;}}
'''
def prepare(C):
    p=Path('previous');w=E.World(p)
    x=np.stack(np.meshgrid(np.arange(81)/81,np.arange(73)/73,indexing='ij'),axis=-1)
    xf=x.reshape(-1,2);bb=E.Basis(xf,81,73,1);sm=E.Basis(xf,8,10,1)
    ts=np.unique(np.r_[np.arange(65)/64,np.arange(7)/6]);lines=[]
    for q,tidx in enumerate((0,34,68)):
        t=ts[tidx];f=bb.jets(w.controls(t)[0])+sm.jets((E.hats(t)@C)[:240].reshape(8,10,3))
        T=f[:,1:3].reshape(81,73,2,3);u=Periods(T)
        pp=u.U-x;Z=np.zeros((81,73,3))
        for k in range(2):Z[:,:,k]=spline_filter(pp[:,:,k],order=5,mode='grid-wrap')
        np.stack((Z,Z)).astype('<f8').tofile('world/trial_'+str(q)+'.bin')
        inv=u.inverse;rho=u.density
        dH=(np.diag([1.,0.]),np.array([[0.,.5],[.5,0.]]));jac=[]
        for target in dH:
            z=u.D@target@u.D.swapaxes(-1,-2)
            S=rho[...,None,None]*(.5*np.einsum('...ij,...ij->...',z,inv)[...,None,None]*inv-inv@z@inv)
            L=2*np.einsum('pqai,pqab,pqbj->ij',T,S,T,optimize=True)/rho.size
            jac.append(np.einsum('ij,kij->k',L,D))
        jac=np.array(jac);choice=max(((j,k) for j in range(5) for k in range(j)),key=lambda a:abs(np.linalg.det(jac[:,a])))
        lines.append(f'{q} {tidx} {choice[0]} {choice[1]}')
        print('proposed two physical directions at true union phase',tidx,choice,jac[:,choice],flush=True)
    Path('world/response-directions.txt').write_text('\n'.join(lines)+'\n')
def main():
    Path('world').mkdir(exist_ok=True)
    orig=Path('previous/actual-diameter-torus-shape-registration-and-target.npz')
    union.dump_controls(orig);prepare(np.load(orig)['controls'])
    a=original.SOURCE.split('Measure whole(int t){')[0]
    a=a.replace('using Measure=array<I,3>','using Measure=array<I,9>')
    a=a.replace('array<Series,3> energy_series',PACK+'\narray<Series,9> energy_series')
    a=a.replace('return {ee/area,ef/area,ff/area};','return packed(c,v,w,area2,area,ee,ef,ff);')
    lo=a.index('I wt=weights[i]*weights[j]/area;');hi=a.index('\n    }',lo)
    a=a[:lo]+'''V c=cross3(x,y);
        auto r=packed(c,v,w,length_sq(c),area,length_sq(v),dot3(v,w),length_sq(w));
        for(int k=0;k<9;k++)result[k]=result[k]+weights[i]*weights[j]*r[k];'''+a[hi:]
    start=a.index('Measure integrate')
    a=a[:start]+a[start:].replace('k<3;k++','k<9;k++').replace('max({err[0].h,err[1].h,err[2].h})',
                'max_element(err.begin(),err.end(),[](I a,I b){return a.h<b.h;})->h')
    code=union.base_cpp()+a+DRIVER
    Path('cert.cpp').write_text(code);subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','cert.cpp','-o','cert'],check=True)
    subprocess.run(['./cert'],check=True)
if __name__=='__main__':main()
