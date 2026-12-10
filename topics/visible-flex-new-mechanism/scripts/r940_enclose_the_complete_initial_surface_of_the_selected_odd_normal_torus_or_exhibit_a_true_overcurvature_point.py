"""Test every initial material cell of a specified physical conormal support on its own exact diameter."""
import json,subprocess
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from flint import arb,ctx
from raw_first_slab_support_curvature import (RUN,ZIP,FOOT,BANK,SELECTION,F,fr,base_jets,support_derivative,
                                            upper_curvature,coefficients,RAW_DEN,exact_parameter,Parent,support,report)
from complete_static_harmonic_torus_reach import strings
from actual_focal_samples import approx
from affine_conformal_rows import rational_jets
from fixed_spatial_torus_full_Gram_Gauss_Newton import material,context_at
from true_diameter_regular_odd_world import physical_curvature


CPP=r'''
namespace odd_initial {
struct Bank {array<P,6> src;};
struct Mode {int degree; V a; I coef;};
vector<Mode> modes;
V b; I width,scale0,bb;
long long visits=0,ok=0,unresolved=0;
double worst=1e30;
ofstream pending_file;
I ipow(I x,int k){
    if(k==0)return I(1);
    I t=ipow(x,k/2);I z=sq(t);return k%2?z*x:z;
}
P derivative(const P& p,int axis){
    P res;
    for(int i=0;i<6;i++)for(int j=0;j<6;j++){
        int k=axis?j:i;V v{};
        if(k>0)v=scalev(k,subv(p[i][j],axis?p[i][j-1]:p[i-1][j]));
        if(k<5)v=addv(v,scalev(5-k,subv(axis?p[i][j+1]:p[i+1][j],p[i][j])));
        res[i][j]=v;
    }return res;
}
V bound(const P& p){
    V a=p[0][0];for(const auto& row:p)for(auto v:row)cover(a,v);return a;
}
bool pay(const Bank& z){
    V x=bound(z.src[0]),a=bound(z.src[1]),v=bound(z.src[2]);
    double l=mid(length_sq(midvec(a)));
    if(!(l>0))return false;
    double k=mid(dot3(midvec(a),midvec(v)))/l;
    double m=mid(length_sq(subv(midvec(v),scalev(k,midvec(a)))));
    if(!(m>0))return false;
    I i1(1/sqrt(l)),i2(1/sqrt(m)),off(k);
    V e=scalev(i1,a),f=scalev(i2,subv(v,scalev(off,a)));
    V h0=bound(z.src[3]),h1=bound(z.src[4]),h2=bound(z.src[5]);
    V H[3]={scalev(sq(i1),h0),scalev(i1*i2,subv(h1,scalev(off,h0))),
            scalev(sq(i2),addv(subv(h2,scalev(2*off,h1)),scalev(sq(off),h0)))};
    V raw=cross3(e,f);I J2=length_sq(raw);
    if(J2.l<=0)return false;
    V normal=scalev(I(1)/root(J2),raw);
    I B[3];
    for(int j=0;j<3;j++){
        I p(mid(dot3(midvec(e),midvec(H[j])))),q(mid(dot3(midvec(f),midvec(H[j]))));
        B[j]=dot3(normal,subv(subv(H[j],scalev(p,e)),scalev(q,f)));
    }
    I xx=length_sq(x),w=1-2*dot3(b,x)+bb*xx;
    if(w.l<=0)return false;
    V dx=subv(scalev(bb,x),b),y=scalev(I(1)/w,subv(x,scalev(xx,b)));
    auto rot=[&](V u){return subv(subv(u,scalev(2*dot3(x,u),b)),scalev(2*dot3(dx,u),y));};
    V ny=rot(normal);
    V T[2]={scalev(I(1)/w,rot(e)),scalev(I(1)/w,rot(f))};
    I E=length_sq(e),F=dot3(e,f),G=length_sq(f),shift=2*dot3(dx,normal);
    V N[2],Z[2];
    for(int j=0;j<2;j++){
        I p=(B[j]*G-B[j+1]*F)/J2,q=(B[j+1]*E-B[j]*F)/J2;
        N[j]=subv(scalev(-w,addv(scalev(p,T[0]),scalev(q,T[1]))),scalev(shift,T[j]));
        Z[j]=T[j];
    }
    for(const auto& mode:modes){
        I z=both(dot3(ny,mode.a),I(-1,1));I alpha=ipow(z,mode.degree-2);
        I beta=alpha*sq(z)/mode.degree;
        V tangent=subv(mode.a,scalev(z,ny));
        for(int j=0;j<2;j++)Z[j]=addv(Z[j],scalev(mode.coef,subv(scalev(alpha*dot3(N[j],mode.a),tangent),scalev(beta,N[j]))));
    }
    double local=1e30;
    for(int s:{-1,1}){
        V v0=addv(Z[0],scalev(s*width,N[0])),v1=addv(Z[1],scalev(s*width,N[1]));
        I a=dot3(Z[0],v0),c=dot3(Z[1],v1);
        I cross=both(dot3(Z[0],v1),dot3(Z[1],v0));
        I det=a*c-sq(cross);
        if(a.l<=0||c.l<=0||det.l<=0)return false;
        local=min(local,det.l);
    }worst=min(worst,local);return true;
}
void check(const Bank& patch,int i,int level,int x,int y){
    ++visits;
    if(pay(patch)){++ok;return;}
    if(level>=22||visits>=1800000){pending_file<<i<<" "<<level<<" "<<x<<" "<<y<<"\n";++unresolved;return;}
    int d=level%2;Bank a,b;
    for(int k=0;k<6;k++)divideP(patch.src[k],a.src[k],b.src[k],d);
    check(a,i,level+1,d?x:2*x,d?2*y:y);
    check(b,i,level+1,d?x:2*x+1,d?2*y+1:y);
}
int run(){
    ifstream par("odd-initial-input.txt");
    double lo,hi;par>>lo>>hi;width=I(lo,hi);par>>lo>>hi;scale0=I(lo,hi);
    for(auto &q:b){par>>lo>>hi;q=I(lo,hi);}bb=length_sq(b);
    int nmode;par>>nmode;
    for(int j=0;j<nmode;j++){Mode a;par>>a.degree;
        for(auto& s:a.a){par>>lo>>hi;s=I(lo,hi);}
        par>>lo>>hi;a.coef=I(lo,hi)/scale0;modes.push_back(a);
    }
    if(!par||width.l<=0||scale0.l<=0||nmode<1)throw 4;
    setup();auto patches=loadphase(0);pending_file.open("world/actual-initial-odd-focal-cell-addresses.txt");
    for(int i=0;i<n*m;i++){
        Bank z;z.src[0]=patches[i];z.src[1]=derivative(z.src[0],0);z.src[2]=derivative(z.src[0],1);
        z.src[3]=derivative(z.src[1],0);z.src[4]=derivative(z.src[1],1);z.src[5]=derivative(z.src[2],1);
        check(z,i,0,0,0);
    }pending_file.close();
    ofstream o("world/actual-initial-odd-focal-cell-counts.txt");o<<visits<<" "<<ok<<" "<<unresolved<<" "<<setprecision(17)<<worst<<"\n";
    return 0;
}
}
int main(){return odd_initial::run();}
'''


def all_prices(K,q,b,axes,c,s,r,h):
    Y=rational_jets(approx(K,q),b);T=Y[:,1:3];n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    B=(Y[:,3:]@n[:,:,None])[:,:,0][:,[0,1,1,2]].reshape(-1,2,2)
    N=-B@np.linalg.solve(T@T.swapaxes(-1,-2),T)
    _,D=support(n,N,axes);delta=(D@c)/s
    return np.column_stack([r*physical_curvature(T+v*delta,N) for v in h])


def endpoints(x):
    a=float(np.nextafter(float(x.lower()),-np.inf));b=float(np.nextafter(float(x.upper()),np.inf))
    if not arb(a)<x.lower() or not x.upper()<arb(b):raise ArithmeticError('outward conversion')
    return [a,b]


def main():
    ctx.prec=198;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    A=Parent(p,expected=RUN);old=json.loads((p/FOOT).read_text());sel=json.loads((p/SELECTION).read_text())
    z=np.load(p/BANK);axes=z['modes']
    if A.B.bound['sha256']!=ZIP or A.h>=0 or sel['base_raw']!=A.rec['source_world']:
        raise ArithmeticError('actual physical source identity')
    t=0.;K=A.B.K;maps=A.B.g['maps'];bc=exact_parameter(maps,0.);b=np.array(list(map(fr,bc)),object)
    bf=np.array(list(map(float,bc)));s0=arb(A.B.proof['physical_s0'][0]).union(arb(A.B.proof['physical_s0'][1]))
    r=arb(old['true_initial_raw_diameter_lower']).lower().union(arb(old['upper']).upper())/10
    keep=[i for i in sel['active_ids'] if sel['gains'][i]>0];gains=[sel['gains'][i] for i in keep]
    c=coefficients(0.,z);cf=np.asarray(z['ticks'][0],float)/int(z['denominator'])
    # Independently search in raw coordinates, also propagating the known registered winner to a raw seed.
    peak=np.array(sel['locations'])[:,-1,1:];ctx0=context_at(A.B.g,A.ts,0.,A.B.layers)
    candidates=material(peak,0.,ctx0)[0]
    x,y=np.meshgrid((np.arange(251)+.41)/251,(np.arange(277)+.37)/277,indexing='ij')
    q=np.vstack((candidates,np.column_stack((x.ravel(),y.ravel()))))
    values=np.vstack([all_prices(K[0],a,bf,axes,cf,float(s0.mid()),float(r.mid()),gains) for a in np.array_split(q,150)])
    best=[];viable=[]
    for j,h in enumerate(gains):
        selected=[]
        for k in np.argsort(-values[:,j]):
            if all(np.linalg.norm((q[k]-q[i]+.5)%1-.5)>.026 for i in selected):selected.append(int(k))
            if len(selected)==8:break
        samples=[]
        for k in selected:
            fit=minimize(lambda u:-all_prices(K[0],np.atleast_2d(u)%1.,bf,axes,cf,float(s0.mid()),float(r.mid()),[h])[0,0],
                         q[k],method='L-BFGS-B',bounds=[(v-.012,v+.012) for v in q[k]],options={'maxiter':40,'ftol':8e-15})
            u=fit.x%1.;T,n,N=base_jets(K,u,arb(0),b,True)
            Z=T+fr(F(h))*support_derivative(n,N,axes,c)/s0
            v=r*upper_curvature(Z,N,lambda x:x.sqrt());samples.append([u.tolist(),str(v)])
        best.append(samples)
        if all(not arb(row[1]).lower()>1 for row in samples):viable.append(j)
    chosen=next((j for j in viable if h_is_allowed(sel,keep[j])),None)
    proof=None
    print('directed searches at the initial raw curvature peaks for the actual support gains',
          [[h,max(z,key=lambda row:float(arb(row[1]).mid()))] for h,z in zip(gains,best)],'candidate',chosen,flush=True)
    if chosen is not None:
        h=gains[chosen];pairs=[*endpoints(r),*endpoints(s0)]
        for u in b:pairs+=endpoints(u)
        fields=[' '.join(format(x,'.17g') for x in pairs),str(len(axes))]
        for row,coef in zip(axes,c):
            a=np.array([arb(int(v)) for v in row[1:]],object);a=a/(a@a).sqrt()
            block=[x for v in [*a,coef*fr(F(h))] for x in endpoints(v)]
            fields.append(str(int(row[0]))+' '+' '.join(format(x,'.17g') for x in block))
        Path('odd-initial-input.txt').write_text('\n'.join(fields)+'\n')
        Path('odd-initial-coverage.cpp').write_text(strings()[0]+CPP)
        subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','odd-initial-coverage.cpp','-o','odd-initial-coverage'],check=True)
        bank=o/'world-time-spline-sites.bin'
        if np.max(abs(K[0]))>=2**53:raise ArithmeticError('integer to binary64')
        (K[0].astype('<f8')/RAW_DEN).tofile(bank)
        try:subprocess.run(['./odd-initial-coverage'],check=True)
        finally:bank.unlink(missing_ok=True)
        raw=(o/'actual-initial-odd-focal-cell-counts.txt').read_text().split()
        proof=dict(gain=h,visits=int(raw[0]),positive=int(raw[1]),pending=int(raw[2]),positive_scaled_determinant=float(raw[3]))
    report(o,'complete_initial_material_coverage_or_directed_focal_exclusions_for_the_actual_odd_support_torus.json',
           dict(parent=A.B.bound,raw=sel['base_raw'],gain_ids=keep,gains=gains,points=best,coverage=proof,
                initial_reach_confirmed=bool(proof and proof['pending']==0)))
    print('complete actual odd initial focal result',proof,flush=True)


def h_is_allowed(rec,idx):
    # Reuse only the source gains satisfying their own directed material and unmarked motion floor.
    return (rec['gains'][idx]<=rec['selected_gain'] and
            min(arb(v) for v in rec['support'][str(idx)]['signed'])>arb(3)/10 and
            arb(rec['support'][str(idx)]['image'])>0)


if __name__=='__main__':main()
