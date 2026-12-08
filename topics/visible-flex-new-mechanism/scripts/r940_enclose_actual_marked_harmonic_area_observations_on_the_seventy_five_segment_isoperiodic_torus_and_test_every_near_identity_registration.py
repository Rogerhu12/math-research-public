"""Enclose actual endpoint harmonic area observations on the isoperiodic quartic, including the unknown affine correction."""
from pathlib import Path
import subprocess,json
import numpy as np
from scipy.ndimage import spline_filter
from harmonic_world import grid
from density_mob import Family
import geometry as E
import exact_periods as hp
import spline,directed_hodge

def main():
    work=Path('world');work.mkdir(exist_ok=True);prev=Path('previous')
    f=Family(prev);B=np.load(prev/'geometry-reserved-canonical-conformal-controls.npz')
    z=grid(81,89);test=np.array([(u,v) for u in range(6) for v in range(-5,6) if (u>0 or v>0) and u*u+v*v<=25])
    trial=[];world=[];params=[];mom=[];H=[]
    for i,node in [(0,0),(-1,4)]:
        raw=f.W[i];M=f.A[i,node];w=raw@M.T;Y=E.Basis(z.reshape(-1,2),81,89,1).jets(w)
        T=Y[:,1:3].reshape(81,89,2,3);o=hp.Periods(T);b=B['coeff'][i,:3]
        den=1-2*Y[:,0]@b+(b@b)*np.sum(Y[:,0]**2,axis=1);density=o.density.ravel()/den**2
        ph=np.exp(2j*np.pi*o.U.reshape(-1,2)@test.T)
        mom.append((density@ph)/density.sum());H.append(o.H)
        u=np.zeros((81,89,3))
        for j in (0,1):u[:,:,j]=spline_filter(o.U[:,:,j]-z[:,:,j],order=5,mode='grid-wrap')
        world.append(raw);trial.append(u);params.append(np.r_[M.ravel(),b])
    ww=np.sqrt(np.maximum(np.einsum('ki,ij,kj->k',test,H[0],test),np.einsum('ki,ij,kj->k',test,H[1],test)))
    gap=abs(abs(mom[0])-abs(mom[1]));sel=np.argsort(-gap/ww)[:4];modes=test[sel]
    print('distinct absolute harmonic area moments selected for directed integration',[(k.tolist(),float(g),float(x)) for k,g,x in zip(modes,gap[sel],ww[sel])],flush=True)
    np.array(world,dtype='<f8').tofile(work/'quartic-actual-endpoint-raw-coefficients.bin')
    np.array(trial,dtype='<f8').tofile(work/'quartic-trial-endpoint-lift-coefficients.bin')
    np.array(params,dtype='<f8').tofile(work/'quartic-endpoint-linear-and-mobius-parameters.bin')
    np.savetxt(work/'quartic-selected-harmonic-frequencies.txt',modes,fmt='%d')
    src=spline.CPP.replace('int main(int argc,char**argv){','int original_spline_main(int argc,char**argv){')
    src=src.replace('constexpr int n=81,m=73','constexpr int n=81,m=89').replace('world/world-time-spline-sites.bin','world/quartic-actual-endpoint-raw-coefficients.bin').replace('world/registered-chart-spline-sites.bin','world/quartic-trial-endpoint-lift-coefficients.bin')
    energy=directed_hodge.SOURCE.split('Measure whole(int t){')[0].replace('2.e-9','3.e-13')
    Path('quartic_moments.cpp').write_text(src+energy+EXTRA)
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','quartic_moments.cpp','-o','quartic_moments'],check=True)
    subprocess.run(['./quartic_moments'],check=True)

EXTRA=r'''

constexpr int NW=4, NC=1+2*NW;
using Block=array<I,NC>;
array<array<int,2>,NW> wave{};
V pole{};
long long mv=0,ml=0;
template<int N> array<J<N>,2> trig(J<N> a){
    J<N>S,C;auto t=(a.a[0].h-a.a[0].l>1.)?Pair{I(-1,1),I(-1,1)}:sc(a.a[0]);
    S.a[0]=t.s;C.a[0]=t.c;
    for(int k=1;k<=N;k++){
        I x(0),y(0);
        for(int j=1;j<=k;j++){x=x+I(j)*a.a[j]*C.a[k-j];y=y-I(j)*a.a[j]*S.a[k-j];}
        S.a[k]=x/k;C.a[k]=y/k;
    }
    return {C,S};
}
template<int N> array<J<N>,NC> pack(const array<J<N>,3>&X,const array<J<N>,3>&P0,const array<J<N>,3>&P1,const array<J<N>,3>&U){
    J<N> den(I(1)),rr,ss;I b2=length_sq(pole);
    for(int i=0;i<3;i++){
        den=den-(I(2)*pole[i])*X[i];rr=rr+square(X[i]);
        ss=ss+square(P0[(i+1)%3]*P1[(i+2)%3]-P0[(i+2)%3]*P1[(i+1)%3]);
    }
    den=den+b2*rr;auto mass=rad(ss)/square(den);
    array<J<N>,NC> res;res[0]=mass;
    for(int k=0;k<NW;k++){
        auto a=(I(2)*PI)*(I(wave[k][0])*U[0]+I(wave[k][1])*U[1]);
        auto scs=trig(a);res[1+2*k]=mass*scs[0];res[2+2*k]=mass*scs[1];
    }
    return res;
}
Block moment_integral(P x,P u,int depth){
    mv++;int axis=depth%2;
    try{
        Net nx(x),nu(u);auto dx=nx.derivative(0),dy=nx.derivative(1);
        double mx[2]{};Block err{};I werr=I(331776)/(I(9)*40320*40320);
        for(int dir:{0,1}){
            auto v=pack(series(nx,dir),series(dx,dir),series(dy,dir),series(nu,dir));
            for(int i=0;i<NC;i++){double e=mag(v[i].a[8]);mx[dir]=max(mx[dir],e);err[i]=err[i]+werr*I(e);}
        }
        if(max_element(err.begin(),err.end(),[](I a,I b){return a.h<b.h;})->h<ldexp(1e-9,-depth)||depth>=14){
            auto X=at_nodes(nx),A=at_nodes(dx),B=at_nodes(dy),U=at_nodes(nu);Block res{};
            for(int i=0;i<4;i++)for(int j=0;j<4;j++){
                array<J<0>,3> xx,aa,bb,uu;for(int d=0;d<3;d++){xx[d]=J<0>(X[i][j][d]);aa[d]=J<0>(A[i][j][d]);bb[d]=J<0>(B[i][j][d]);uu[d]=J<0>(U[i][j][d]);}
                auto v=pack(xx,aa,bb,uu);for(int k=0;k<NC;k++)res[k]=res[k]+weights[i]*weights[j]*v[k].a[0];
            }
            for(int i=0;i<NC;i++)res[i]=res[i]+I(-err[i].h,err[i].h);
            ml++;return res;
        }
        axis=mx[1]>mx[0]?1:0;
    }catch(int q){if(q!=1 || depth>=14)throw;}
    P xl,xh,ul,uh;divideP(x,xl,xh,axis);divideP(u,ul,uh,axis);
    auto l=moment_integral(xl,ul,depth+1),h=moment_integral(xh,uh,depth+1);for(int i=0;i<NC;i++)l[i]=l[i]+h[i];return l;
}
I zero_root(I x){return x.h<=0?I(0):I(x.l>0?root(I(x.l)).l:0,root(I(x.h)).h);}
int run(){
    setup();gauss_setup();make_table();
    ifstream mf("world/quartic-selected-harmonic-frequencies.txt");for(auto &k:wave)mf>>k[0]>>k[1];if(!mf)throw 4;
    ifstream pf("world/quartic-endpoint-linear-and-mobius-parameters.bin",ios::binary);
    ofstream f("world/directed-normalized-harmonic-moment-amplitude-intervals.txt");f<<setprecision(17);cout<<setprecision(17);
    array<array<I,NW>,2> amplitudes;
    for(int t=0;t<2;t++){
        I mat[3][3];for(auto &r:mat)for(auto &e:r){double a;pf.read((char*)&a,sizeof(a));e=I(a);}
        for(auto &b:pole){double a;pf.read((char*)&a,sizeof(a));b=I(a);}if(!pf)throw 4;
        is_chart=false;auto Y=loadphase(t);is_chart=true;auto U=loadphase(t);Measure E{};Block V{};visits=leaves=mv=ml=0;
        for(int i=0;i<n;i++)for(int j=0;j<m;j++){
            auto &p=Y[i*m+j];auto &u=U[i*m+j];for(int a=0;a<6;a++)for(int b=0;b<6;b++){
                auto z=p[a][b];for(int l=0;l<3;l++){p[a][b][l]=I(0);for(int k=0;k<3;k++)p[a][b][l]=p[a][b][l]+mat[l][k]*z[k];}
                u[a][b][0]=u[a][b][0]+(I(i)+I(a)/5)/n;u[a][b][1]=u[a][b][1]+(I(j)+I(b)/5)/m;
            }
            auto e=integrate(p,u,0);for(int k=0;k<3;k++)E[k]=E[k]+e[k];
            auto v=moment_integral(p,u,0);for(int k=0;k<NC;k++)V[k]=V[k]+v[k];
        }
        auto det=E[0]*E[2]-sq(E[1]);if(det.h<1||V[0].l<=0)throw 5;
        // One additional affine correction A satisfies ||A-I|| < sqrt(5) *0.000034791.
        I aa=I(78)/1000000,ka=(1+aa)/(1-aa),bb=I(1)/40,upperR=I(261)/100;
        I tau=bb*aa*upperR/(1-bb*upperR),lo=sq(1-aa)/sq(sq(1+tau)),hi=sq(1+aa)/sq(sq(1-tau));
        I factor=sq(ka-I(1));I cc=I(93)/1400;
        I wm=I(98)/sq(sq(1-bb*upperR));I pp=root(wm/(V[0]*cc));
        f<<"phase "<<t<<" determinant "<<det.l<<" "<<det.h<<" unscaled_mobius_area "<<V[0].l<<" "<<V[0].h<<" energy_visits_leaves "<<visits<<" "<<leaves<<" moment_visits_leaves "<<mv<<" "<<ml<<"\n";
        cout<<"directed endpoint trial energy determinant and area "<<t<<" "<<det.l<<" "<<det.h<<" "<<V[0].l<<" "<<V[0].h<<" leaves "<<leaves<<" "<<ml<<endl;
        for(int j=0;j<NW;j++){
            I a(wave[j][0]),b(wave[j][1]);I ek=sq(a)*E[0]+2*a*b*E[1]+sq(b)*E[2];
            I err=hi/lo-1+pp*root(ek)*(zero_root(1-I(1)/det.h)+ka-1);
            I amp=zero_root(sq(V[1+2*j]/V[0])+sq(V[2+2*j]/V[0]));
            amplitudes[t][j]=amp+I(-err.h,err.h);f<<wave[j][0]<<" "<<wave[j][1]<<" amplitude "<<amplitudes[t][j].l<<" "<<amplitudes[t][j].h<<" trial "<<amp.l<<" "<<amp.h<<" error "<<err.h<<"\n";
        }
    }
    for(int j=0;j<NW;j++){
        auto A=amplitudes[0][j],B=amplitudes[1][j];
        I tol=(I(172)/1000000)*root(I(wave[j][0]*wave[j][0]+wave[j][1]*wave[j][1]));
        double gap=max((A-B).l,(B-A).l);
        cout<<"one-ppm necessary modulus comparison for every registration "<<wave[j][0]<<" "<<wave[j][1]<<" absolute gap lower "<<gap<<" allowed "<<tol.h<<" remaining "<<(I(gap)-tol).l<<endl;
        f<<"gap "<<wave[j][0]<<" "<<wave[j][1]<<" "<<gap<<" "<<tol.h<<"\n";
    }return 0;
}
}
int main(){try{return marked_energy::run();}catch(int q){cerr<<"directed phase observable exit "<<q<<endl;return q;}}

'''
if __name__=='__main__':main()
