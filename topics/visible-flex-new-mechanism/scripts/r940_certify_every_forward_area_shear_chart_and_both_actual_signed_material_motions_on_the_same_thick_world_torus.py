"""Certify each complete raw-to-material chart and transport rational material witnesses through its global inverse."""
from pathlib import Path
from fractions import Fraction as F
import json
import hashlib
import subprocess
import numpy as np
import geometry as E
import marks
import union_world
import one_forward as one
import directed_marks as direct

CPP=r'''
namespace forward_chart {
double inverse_bound,minimum;long long visits,accepted,pending;ofstream bad;
I hull_der(const P&s,int axis,int component){
    I result;bool first=true;
    for(int i=0;i<(axis?6:5);i++)for(int j=0;j<(axis?5:6);j++){
        I x=5*(s[i+(axis==0)][j+(axis==1)][component]-s[i][j][component]);
        if(first){result=x;first=false;}else result=hull(result,x);
    }return result;
}
void walk(const P&a,const P&b,I ds,I du,int depth,int phase,int cell){
    visits++;I j[2][2];
    for(int k=0;k<2;k++)for(int d=0;d<2;d++){
        j[k][d]=hull(hull_der(a,k,d),hull_der(b,k,d))/(k?du:ds)+I(k==d);
    }
    I det=j[0][0]*j[1][1]-j[0][1]*j[1][0];
    I norm=sq(j[0][0])+sq(j[0][1])+sq(j[1][0])+sq(j[1][1]);
    if(det.l>0 && (I(32)*det).l>root(I(norm.h)).h){
        accepted++;double ratio=(root(I(norm.h))/det).h;inverse_bound=max(inverse_bound,ratio);
        minimum=min(minimum,det.l);return;
    }
    if(depth>=21){pending++;bad<<phase<<" "<<cell<<" "<<depth<<" "<<det.l<<" "<<det.h<<"\n";return;}
    if(depth%3==2){
        P middle{};for(int i=0;i<6;i++)for(int k=0;k<6;k++)middle[i][k]=scalev(I(.5),addv(a[i][k],b[i][k]));
        walk(a,middle,ds,du,depth+1,phase,cell);walk(middle,b,ds,du,depth+1,phase,cell);
    }else{
        int ax=depth%3;P a0,a1,b0,b1;divideP(a,a0,a1,ax);divideP(b,b0,b1,ax);
        if(ax==0)ds=ds/2;else du=du/2;
        walk(a0,b0,ds,du,depth+1,phase,cell);walk(a1,b1,ds,du,depth+1,phase,cell);
    }
}
int run(){
    setup();joint_knot::Bank B("previous/complete-forward-area-shear-material-charts.bin",81,73,68);
    auto a=B.evaluate(0);minimum=1e20;bad.open("world/forward-chart-unresolved-cells.txt");
    for(int t=0;t<68;t++){
        auto b=B.evaluate(t+1);
        for(int i=0;i<n;i++)for(int j=0;j<m;j++){
            I ds=I(joint_knot::S.num[i+1]-joint_knot::S.num[i])/I(joint_knot::S.denom);
            I du=I(joint_knot::U.num[j+1]-joint_knot::U.num[j])/I(joint_knot::U.denom);
            walk(a[i*m+j],b[i*m+j],ds,du,0,t,i*m+j);
        }a.swap(b);
    }
    cout<<setprecision(17)<<"all actual forward chart slabs: accepted "<<accepted<<" pending "<<pending<<" visits "<<visits<<" minimum determinant "<<minimum<<" maximum inverse "<<inverse_bound<<endl;
    ofstream f("world/whole-forward-chart-derivative-bounds.txt");f<<setprecision(17)<<accepted<<" "<<pending<<" "<<visits<<" "<<minimum<<" "<<inverse_bound<<"\n";
    return pending?79:0;
}
}
int main(){return forward_chart::run();}
'''

def material_endpoint(W,V,C,label,guess,final):
    a=[F(round(v*2**43),2**43) for v in guess]
    for _ in range(4):
        h=direct.exact(C,a);i=direct.exact(C,a,1,0);j=direct.exact(C,a,0,1);i[0]+=1;j[1]+=1
        e=marks.inv2(i,j,[a[k]+h[k]-label[k] for k in range(2)])
        a=[F(round((z-d)*2**93),2**93) for z,d in zip(a,e)]
    h=direct.exact(C,a);res=sum(abs(a[j]+h[j]-label[j]) for j in range(2))
    source=[x+y for x,y in zip(direct.exact(W,a),direct.exact(V,a))]
    if final:sm=F(999732353042825,10**15);se=F(18,10**9)
    else:sm=F(1);se=F(0)
    real=[x*sm for x in source];ints=[round(z*10**9) for z in real]
    # Raw quintics have derivative norms <=450 times the sum of the two control bounds plus two.
    B=2+int(np.ceil(np.max(abs(W))))+int(np.ceil(np.max(abs(V))))
    error=(32*450*B*res)+se*sum(abs(x) for x in source)+sum(abs(z-F(i,10**9)) for z,i in zip(real,ints))
    return ints,error
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    report=json.loads((p/'one-forward-registered-torus-and-one-explicit-common-tensor.json').read_text())
    for name,sha in report['sha'].items():
        if hashlib.sha256((p/name).read_bytes()).hexdigest()!=sha:raise ArithmeticError('fixed chart/tensor artifact mismatch')
    target=np.fromfile(p/'static-positive-tensor-in-the-forward-area-shear-chart.bin','<f8').reshape(-1,3)
    for a,b,c in target:
        A,B,C=map(lambda v:F(float(v)),(a,b,c))
        if A<=0 or A*C-B*B<=0:raise ArithmeticError('common target loses coefficient positivity')
    base=union_world.base_cpp()
    old='I f=rational(t*segments-left*T.denom,T.denom);'
    if old not in base:raise ArithmeticError('joint partition ABI changed')
    base=base.replace(old,old+'if(segments==68){left=min(idx,67);f=I(idx==68);}')
    Path('chart.cpp').write_text(base+CPP);subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','chart.cpp','-o','chart'],check=True)
    subprocess.run(['./chart'],check=True)
    K=np.fromfile(p/'complete-forward-area-shear-material-charts.bin','<f8').reshape(69,81,73,3)
    V=np.load(p/'actual-diameter-torus-shape-registration-and-target.npz')['controls'][:,:240].reshape(7,8,10,3);w=E.World(p)
    n,m,s=report['material_shape'];assert [n,m,s]==[49,57,.283]
    labels=[(F(1000*i+283,1000*n),F(1000*j+283,1000*m)) for i in range(n) for j in range(m)]
    ids=sorted({int(i) for b in report['witnesses'] for i in b['labels']});z=np.array([labels[i] for i in ids],float)
    positions={};err=F(0)
    for t,kk,vv in [(0,0,0),(1,68,6)]:
        x,_=one.inverse(K[kk],z)
        for i,a in zip(ids,x):
            positions[t,i],e=material_endpoint(w.w[t*64],V[vv],K[kk],labels[i],a,t);err=max(err,e)
    if err>F(1,10**5):raise ArithmeticError('world position error too wide')
    out=[];marks.POS_Q=10**9
    for hand in (1,-1):
        best=F(0)
        for b in report['witnesses']:
            ii=[int(i) for i in b['labels']];ww=[round(float(v)*10**9) for v in b['weights']]
            xx=[positions[0,i] for i in ii];yy=[positions[1,i] for i in ii]
            l,h=0,2000000
            while h-l>1:
                mid=(l+h)//2
                if min(marks.verify(xx,yy,ww,hand,F(mid,10**6)))>0:l=mid
                else:h=mid
            best=max(best,F(l,10**6)-2*err)
        out.append(float(best/F(266478,100000))-1e-12)
    result=dict(world_l1_error=float(err)+1e-15,rigorous_motion_over_upper=out,
                all_time_chart_bounds=(o/'whole-forward-chart-derivative-bounds.txt').read_text().strip(),labels=ids)
    print('rigorous single forward chart all phases and both signed world witnesses',result,flush=True)
    (o/'both-signed-world-motions-in-the-single-directed-chart.json').write_text(json.dumps(result,indent=1))
if __name__=='__main__':main()
