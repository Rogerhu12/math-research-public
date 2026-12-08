"""Construct rigorous Newton balls for the actual two target periods of the retained offset, affine and quadratic physical tori."""
from pathlib import Path
import json
import subprocess
import numpy as np
from scipy.ndimage import spline_filter
import geometry as E
import quadratic_physical as phys
from affine_prior import baseworld,D,matrix
from harm_world import Periods
import union_world
import directed_hodge
import continuum_response

TRANSFORM=r'''
I off,aff0[3][3],aff1[3][3],curv2[3][3][3],extra[3][3];
template<class B> using V3=array<B,3>;
template<class B> V3<B> xcross(const V3<B>&x,const V3<B>&y){
    V3<B>v;for(int k=0;k<3;k++)v[k]=x[(k+1)%3]*y[(k+2)%3]-x[(k+2)%3]*y[(k+1)%3];return v;
}
template<class B> B xdot(const V3<B>&x,const V3<B>&y){B v{};for(int k=0;k<3;k++)v=v+x[k]*y[k];return v;}
template<class B> V3<B> left_map(I mat[3][3],const V3<B>&x){
    V3<B> v{};for(int k=0;k<3;k++)for(int j=0;j<3;j++)v[k]=v[k]+B(mat[k][j])*x[j];return v;
}
template<class B> array<B,11> transformed(const array<V3<B>,8>&w){
    auto c=xcross(w[1],w[2]);B jac=root0(sqr0(c[0])+sqr0(c[1])+sqr0(c[2]));
    V3<B> n{};for(int k=0;k<3;k++)n[k]=c[k]/jac;
    V3<B> v0{};for(int k=0;k<3;k++)v0[k]=w[0][k]+B(off)*n[k];auto z=left_map(aff0,v0);
    array<V3<B>,2>T{};
    for(int m=0;m<2;m++){
        auto u=xcross(w[3+m],w[2]),v=xcross(w[1],w[4+m]);for(int k=0;k<3;k++)u[k]=u[k]+v[k];
        B nd=xdot(n,u);for(int k=0;k<3;k++)v[k]=w[1+m][k]+B(off)*(u[k]-nd*n[k])/jac;
        auto tz=left_map(aff0,v);auto ty=left_map(aff1,tz);
        for(int d=0;d<3;d++)for(int i=0;i<3;i++)for(int j=0;j<3;j++)ty[d]=ty[d]+B(curv2[d][i][j])*tz[i]*z[j];
        T[m]=left_map(extra,ty);
    }
    return evaluate(T[0],T[1],w[6],w[7]);
}
Eleven one_cell(const P&x,const P&u,int dep){
    Net a(x),b(u),ax=a.derivative(0),ay=a.derivative(1);
    array<Net,8> q={a,ax,ay,ax.derivative(0),ax.derivative(1),ay.derivative(1),b.derivative(0),b.derivative(1)};
    int axis=dep%2;
    try{
        array<JetVector,8> f;for(int k=0;k<8;k++)f[k]=series(q[k],0);
        auto a=transformed(f);for(int k=0;k<8;k++)f[k]=series(q[k],1);auto b=transformed(f);
        double sx=0,sy=0,mx=0.;Eleven err{},ans{};I peano=I(331776)/(I(9)*40320*40320);
        for(int k=0;k<11;k++){double ex=mag(a[k].a[8]),ey=mag(b[k].a[8]);sx=max(sx,ex);sy=max(sy,ey);err[k]=peano*(I(ex)+I(ey));mx=max(mx,err[k].h);}
        axis=sx>sy?0:1;
        if(mx<ldexp(4e-11,-dep)||dep>=12){
            array<Values,8> taps;for(int k=0;k<8;k++)taps[k]=at_nodes(q[k]);
            for(int i=0;i<4;i++)for(int j=0;j<4;j++){array<V,8> g;for(int k=0;k<8;k++)g[k]=taps[k][i][j];
                auto v=transformed(g);for(int k=0;k<11;k++)ans[k]=ans[k]+weights[i]*weights[j]*v[k];}
            for(int k=0;k<11;k++)ans[k]=ans[k]+I(-err[k].h,err[k].h);leaves++;return ans;
        }
    }catch(int ex){if(ex!=1||dep>=12)throw;}
    P xl,xh,ul,uh;divideP(x,xl,xh,axis);divideP(u,ul,uh,axis);
    auto l=one_cell(xl,ul,dep+1),h=one_cell(xh,uh,dep+1);for(int k=0;k<11;k++)l[k]=l[k]+h[k];return l;
}
I readval(istream&f){double x;if(!(f>>x))throw 49;return I(x);}
void run(){
    setup();gauss_setup();ifstream in("world/fixed-quadratic-physical-stations.txt");if(!in)throw 74;
    ofstream out("world/actual-period-newton-balls.txt");out<<setprecision(17);cout<<setprecision(17);
    I target[2];int t;while(in>>t){
        in>>indices[0]>>indices[1];off=readval(in);
        for(auto& q:aff0)for(I&v:q)v=readval(in);
        for(auto& q:aff1)for(I&v:q)v=readval(in);
        for(auto& q:curv2)for(auto&p:q)for(I&v:p)v=readval(in);
        for(auto& q:extra)for(I&v:q)v=readval(in);
        proxy[0][0]=readval(in);proxy[0][1]=proxy[1][0]=readval(in);proxy[1][1]=readval(in);
        joint_knot::Bank chars("world/trial-physical-"+to_string(t)+".bin",81,73,1);
        auto U=chars.evaluate(0);add_id(U);auto X=loadphase(t);Eleven sum{};leaves=0;
        for(int i=0;i<n*m;i++){auto a=one_cell(X[i],U[i],0);for(int k=0;k<11;k++)sum[k]=sum[k]+a[k];}
        auto upper=[](I v){return v.h<=0?I(0):root(I(v.h));};
        I e[2]={I(max(0.,sum[9].h)),I(max(0.,sum[10].h))},v[2]={sum[0],sum[2]};
        I gg=upper(e[0]*e[1]),m0[2]={I(sum[0].l-e[0].h,sum[0].h),sum[1]+I(-gg.h,gg.h)};
        m0[0]=I((sum[0]-e[0]).l,sum[0].h);if(t==0)for(int k=0;k<2;k++)target[k]=m0[k];
        I mat[2][2],ss;
        for(int i=0;i<2;i++)for(int j=0;j<2;j++){
            I a=2*(upper(e[0]*v[i])+upper(v[0]*e[i])+upper(e[0]*e[i]));
            mat[i][j]=sum[3+3*j+i]+I(-a.h,a.h);ss=ss+sq(mat[i][j]);
        }
        I det=mat[0][0]*mat[1][1]-mat[0][1]*mat[1][0];double minabs=max(det.l,-det.h);
        if(minabs<=0)throw 75;I nu=upper(ss)/I(minabs);
        I eta=upper(sq(m0[0]-target[0])+sq(m0[1]-target[1]));I R=2*nu*eta;I a=root(I(2))*I(R.h);
        if(a.h>=.75)throw 76;
        I L=26*(1+a)/((1-a)*(1-a)*(1-a))*upper(sq(sum[0])+sum[0]*sum[2]);
        I ratio=nu*L*I(R.h);
        out<<t<<" "<<indices[0]<<" "<<indices[1]<<" "<<m0[0].l<<" "<<m0[0].h<<" "<<m0[1].l<<" "<<m0[1].h<<" "<<minabs<<" "<<nu.h<<" "<<eta.h<<" "<<R.h<<" "<<ratio.h<<" "<<leaves<<"\n";out.flush();
        cout<<"actual physical Newton ball "<<t<<" eta "<<eta.h<<" nu "<<nu.h<<" R "<<R.h<<" contraction "<<ratio.h<<" leaves "<<leaves<<endl;
    }
}
}
int main(){try{marked_energy::run();return 0;}catch(int v){cerr<<"interval failure "<<v<<endl;return v;}}
'''

def eval_period(T,L,shape,need=True):
    t=T@L.T;f=Periods(t.reshape(*shape,2,3));h=f.H
    if not need:return h
    rows=[]
    for m in (np.diag([1.,0]),np.array([[0,.5],[.5,0]])):
        z=f.D@m@phys.tr(f.D);a=f.inverse
        stress=f.density[...,None,None]*(.5*np.einsum('...ij,...ij->...',z,a)[...,None,None]*a-a@z@a)
        B=2*np.einsum('pqai,pqab,pqbj->ij',t.reshape(*shape,2,3),stress,t.reshape(*shape,2,3),optimize=True)/f.density.size
        rows.append(np.einsum('ij,kij->k',B,D))
    return h,np.array(rows),f

def setup_tables(p,o):
    C=np.load(p/'actual-diameter-torus-shape-registration-and-target.npz')['controls'];w=E.World(p)
    union_world.dump_controls(p/'actual-diameter-torus-shape-registration-and-target.npz')
    old=np.load(p/'complete-shape-first-offset-affinities.npz');q=np.load(p/'ambient-quadratic-physical-torus-and-periods.npz')
    grid1=E.grid(125,137,.233);g2=E.grid(81,73,0.)
    knots=np.unique(np.r_[np.arange(65)/64,np.arange(7)/6]);chosen=[i for i,t in enumerate(knots) if np.min(abs(q['times']-t))<1e-14]
    lines=[];stats=[];target=None
    for i in chosen:
        t=knots[i];c=q['coeff'][np.argmin(abs(t-q['times']))]
        b=np.array([np.interp(t,old['times'],old['coeff'][:,j]) for j in range(6)])
        def inputs(g):
            W=baseworld(w,C,t,g);z=phys.prepare(W,b);return phys.warped(c,z)[1]
        T=inputs(grid1);L=np.eye(3)
        if target is None:target=eval_period(T,L,grid1.shape,False)[0,:2].copy()
        for j in range(6):
            H,J,_=eval_period(T,L,grid1.shape);res=H[0,:2]-target
            pair=max(((a,b) for a in range(5) for b in range(a)),key=lambda pair:abs(np.linalg.det(J[:,pair])))
            if max(abs(res))<2e-13:break
            dx=np.linalg.solve(J[:,pair],-res);L=(np.eye(3)+dx[0]*D[pair[0]]+dx[1]*D[pair[1]])@L
        H,J,f=eval_period(inputs(g2),L,g2.shape)
        x=g2.y.reshape(*g2.shape,2);z=np.zeros((*g2.shape,3))
        for j in range(2):z[:,:,j]=spline_filter(f.U[:,:,j]-x[:,:,j],order=5,mode='grid-wrap')
        np.stack((z,z)).astype('<f8').tofile(o/f'trial-physical-{i}.bin')
        Z=np.linalg.cholesky(matrix(b[:5])).T
        affine=np.eye(3)+np.tensordot(c,phys.S,axes=1);hess=np.tensordot(c,phys.HESS,axes=1)
        values=np.r_[b[5],Z.ravel(),affine.ravel(),hess.ravel(),L.ravel(),H[0,0],H[0,1],H[1,1]]
        lines.append(f'{i} {pair[0]} {pair[1]} '+' '.join(format(v,'.17g') for v in values))
        stats.append([i,float(t),float(np.linalg.norm(L-np.eye(3))),*res.tolist()])
    (o/'fixed-quadratic-physical-stations.txt').write_text('\n'.join(lines)+'\n')
    (o/'actual-period-predictor-differences.json').write_text(json.dumps(stats))
    return len(lines)
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);n=setup_tables(p,o)
    src=directed_hodge.SOURCE
    core=src[:src.index('array<Series,3> energy_series')]+src[src.index('I nodes[4]'):src.index('Measure gauss(')]
    allcode=continuum_response.BODY
    fields=allcode[:allcode.index('using N4=')]+allcode[allcode.index('void add_id('):allcode.index('void check(')]
    Path('true_quadratic_harmonic.cpp').write_text(union_world.base_cpp()+core+fields+TRANSFORM)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','true_quadratic_harmonic.cpp','-o','true_quadratic_harmonic'],check=True)
    subprocess.run(['./true_quadratic_harmonic'],check=True)
    a=np.loadtxt(o/'actual-period-newton-balls.txt')
    if len(a)!=n:raise ValueError('missing physical knot')
    print('whole surfaces with certified exact common-period Newton balls',len(a),sum(a[:,-2]<1),
          'worst contraction',a[:,-2].max(),'largest Euclidean correction radius',a[:,-3].max(),flush=True)
if __name__=='__main__':main()
