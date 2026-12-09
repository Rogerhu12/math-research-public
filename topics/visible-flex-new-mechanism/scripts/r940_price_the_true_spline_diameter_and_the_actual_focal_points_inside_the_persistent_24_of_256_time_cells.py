"""Bound the true initial diameter and resolve actual contact sites in the remaining 24/256 focal boxes."""
from pathlib import Path
from fractions import Fraction
import subprocess
import numpy as np
from scipy.optimize import minimize
from flint import arb,ctx
from geometry import Basis
from whole_24_physical_world_geometry import actual,area_range
from actual_between_site_two_contacts import dlower,directed,foc
from certify_complete_areas_and_material_motion import moments,gauss10,fr
from direct_positive_harmonic_torus import SH,DEN,direct_diameter
from forward_bounds import I
from constant_area_parallel_repair import report
import spline
DIAM=r'''
namespace diam_axis {
struct Box{V lohi;};
V enclosure(const P& p){
    V a=p[0][0];
    for(auto &r:p)for(auto &v:r)cover(a,v);
    return a;
}
double maxsq(const V&a,const V&b){
    V d=subv(a,b);
    return length_sq(d).h;
}
double spread(const P&p,int ax){
    double v=0;
    for(int i=0;i<6;i++)for(int j=0;j<6;j++)for(int k=0;k<3;k++)
        v=max(v,abs(mid(p[i][j][k])-mid(ax?p[i][5-j][k]:p[5-i][j][k])));
    return v;
}
long long boxes,vertices,splits,pending;double target;
void compare(const P& a,const P& b,const V& ab,const V& bb,int depth){
    boxes++;if(maxsq(ab,bb)<=target)return;
    double hi=0;
    for(auto &r:a)for(auto &v:r)for(auto &s:b)for(auto &w:s)hi=max(hi,maxsq(v,w));
    if(hi<=target){vertices++;return;}
    if(depth>=20||splits>180000){pending++;return;}
    double sizes[]={spread(a,0),spread(a,1),spread(b,0),spread(b,1)};
    int which=int(max_element(sizes,sizes+4)-sizes);P u,v;splits++;
    if(which<2){divideP(a,u,v,which);compare(u,b,enclosure(u),bb,depth+1);compare(v,b,enclosure(v),bb,depth+1);}
    else{divideP(b,u,v,which-2);compare(a,u,ab,enclosure(u),depth+1);compare(a,v,ab,enclosure(v),depth+1);}
}
int run(int argc,char**argv){
    setup();is_chart=false;auto patches=loadphase(0);vector<V> bounds;
    for(auto &p:patches)bounds.push_back(enclosure(p));
    ofstream out("world/directed-actual-initial-diameter-caps.txt");
    for(int z=1;z<argc;z++){
        long long num=stoll(argv[z]);I d=I(double(num))/I(16777216);target=sq(d).l;
        boxes=vertices=splits=pending=0;
        for(int i=0;i<n*m;i++)for(int j=i;j<n*m;j++)
            compare(patches[i],patches[j],bounds[i],bounds[j],0);
        cout<<"complete actual spline initial diameter "<<num<<" "<<boxes<<" "<<vertices<<" "<<splits<<" "<<pending<<endl;
        out<<num<<" "<<boxes<<" "<<vertices<<" "<<splits<<" "<<pending<<"\n";out.flush();
        if(!pending)break;
    }return 0;
}
}
int main(int argc,char**argv){return diam_axis::run(argc,argv);}
'''
def centers(R):
    n=len(R);lo=np.zeros((n,3));hi=np.ones((n,3));ids=np.arange(n)
    for d,a in ((R[:,2],R[:,3]),(R[:,4],R[:,5])):
        for k in range(int(d.max())):
            valid=d>k;code=(a>>np.maximum(0,3*(d-k-1)))&7
            if np.any(code[valid]>=6):raise ArithmeticError('invalid retained address')
            ax=code//2;ix=ids[valid];ay=ax[valid];mid=.5*(lo[ix,ay]+hi[ix,ay]);right=(code[valid]&1).astype(bool)
            lo[ix[right],ay[right]]=mid[right];hi[ix[~right],ay[~right]]=mid[~right]
    w=.5*(lo+hi)
    return np.column_stack((w[:,2],(R[:,1]//SH[1]+w[:,0])/SH[0],(R[:,1]%SH[1]+w[:,1])/SH[1]))
def selected(K,samples,phase,section,slo):
    scores=[]
    for ids in np.array_split(np.arange(len(samples)),max(1,int(np.ceil(len(samples)/512)))):
        y=samples[ids];B=Basis(y[:,1:],*SH,2);h=y[:,0,None,None]
        W=(1-h)*B.jets(K[phase]/DEN)+h*B.jets(K[phase+1]/DEN)
        T=W[:,1:3];G=T@T.swapaxes(1,2);U=np.linalg.inv(np.linalg.cholesky(G));N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
        raw=np.einsum('nki,ni->nk',W[:,3:],N)[:,[0,1,1,2]].reshape(-1,2,2)
        vals=np.max(abs(np.linalg.eigvalsh(U@raw@U.swapaxes(1,2))),axis=1)
        x=y[:,0];up=(1-x)**2*section[1]+2*x*(1-x)*section[3]+x*x*section[5]
        scores.extend(vals*np.sqrt(up/slo))
    keep=[];seen=set()
    for i in np.argsort(-np.asarray(scores)):
        y=samples[i];key=(int(y[0]*16),*np.rint(y[1:]*np.array(SH)*6).astype(int))
        if key not in seen:seen.add(key);keep.append(y.copy())
        if len(keep)>=24:break
    return keep
def main():
    ctx.prec=185;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    f,K0,K,_=actual(lambda name:np.load(p/name))
    S=np.load(p/'complete_area_scales_of_the_24_of_256_full_cartesian_torus_in_raw_initial_units.npz')
    R=np.loadtxt(p/'remaining-blend-refined-focal-addresses.txt',dtype=np.int64,ndmin=2)
    if R.shape!=(408732,6) or np.any(R[:,0]!=0):raise ArithmeticError('incorrect actual geometric remainder')
    dlo,ends=dlower(K[0]);old=direct_diameter(K[0]);q=2**24
    caps=sorted({int(np.ceil((float(dlo.mid())+e)*q)) for e in (.00005,.00020,.00065,.0017,.0033)})
    base=spline.CPP.replace('int main(int argc,char**argv){','int original_spline_main(int argc,char**argv){').replace('constexpr int n=81,m=73;',f'constexpr int n={SH[0]},m={SH[1]};')
    Path('diam.cpp').write_text(base+DIAM)
    (o/'world-time-spline-sites.bin').write_bytes((K[:1].astype('<f8')/DEN).tobytes())
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','diam.cpp','-o','diam'],check=True)
    try:subprocess.run(['./diam',*map(str,caps)],check=True)
    finally:(o/'world-time-spline-sites.bin').unlink(missing_ok=True)
    car=np.loadtxt(o/'directed-actual-initial-diameter-caps.txt',dtype=np.int64,ndmin=2)
    win=next((int(x[0]) for x in car if x[-1]==0),None)
    upper=arb(int(old[0]))/int(old[1]) if win is None else min(arb(int(old[0]))/int(old[1]),arb(win)/q)
    y=centers(R);keys=np.round(y*[350,SH[0]*130,SH[1]*130]).astype(int);_,ix=np.unique(keys,axis=0,return_index=True)
    if len(ix)>60000:ix=ix[np.linspace(0,len(ix)-1,60000).astype(int)]
    samples=np.vstack((y[ix],np.column_stack((np.zeros(len(ix)),y[ix,1:]))))
    A0=moments(I(K[0]/DEN),gauss10(),3);seed=selected(K,samples,0,S['area'][0],float(A0[1].mid()))
    def cost(y):
        h,u,v=y;row=S['area'][0]
        a=(1-h)**2*row[1]+2*h*(1-h)*row[3]+h*h*row[5]
        return -foc(K,0,y)*np.sqrt(a/float(A0[1].mid()))
    rows=[]
    for start in seed:
        fit=minimize(cost,start,method='L-BFGS-B',bounds=[(0,1),*[(z-.022,z+.022) for z in start[1:]]],options=dict(maxiter=70,ftol=1.e-13))
        v=fit.x if np.isfinite(fit.fun) and fit.fun<cost(start) else start
        val,loc=directed(K,0,v,0);h=loc[1];ar=area_range(S['area'],0,h)
        lower=(dlo*val*(ar[0]/A0[1]).sqrt()/10).lower()
        if not rows or lower>arb(rows[0]['true_ratio_lower']):
            if h==0:exact_ratio=arb(1)
            else:
                Q0=I(K[0]/DEN)*(1-h)+I(K[1]/DEN)*h
                refined=moments(Q0,gauss10(),3);exact_ratio=(refined[0]/A0[1]).sqrt().lower()
            lower=max(lower,(dlo*val*exact_ratio/10).lower())
        row=dict(coordinates=loc,true_ratio_lower=str(lower),cap_times_certified_curvature_lower=str((upper*val*(ar[0]/A0[1]).sqrt()/10).lower()))
        rows.append(row);rows.sort(key=lambda x:-float(arb(x['true_ratio_lower']).mid()))
        if lower>1:break
    print('actual focal lower ratio from retained physical boxes using the true initial diameter',dlo,upper,rows[0],flush=True)
    report(o,'actual_spline_initial_diameter_and_curvature_at_the_persistent_cell_centers_of_the_full_physical_step.json',
           dict(old_cap=old,new_cap=[win,q] if win is not None else old,diameter_lower=str(dlo),initial_diameter_witness=ends,
                caps=car.tolist(),sites=rows,strict_failure=bool(arb(rows[0]['true_ratio_lower'])>1),sample_count=len(samples)))
if __name__=='__main__':main()
