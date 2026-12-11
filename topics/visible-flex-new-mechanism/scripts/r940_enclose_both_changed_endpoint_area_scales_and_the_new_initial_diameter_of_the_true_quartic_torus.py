"""Directed endpoint area normalizations and initial diameter after independent physical pole changes."""
from fractions import Fraction as F
from pathlib import Path
import numpy as np
import subprocess
import spline
import quartic_endpoint_world_and_witnesses as old
import common_scale_signs_on_the_actual_quartic_torus as fixed

CPP=r'''
struct QuadLeaf{V pos;I area;};
vector<QuadLeaf> cells[2];vector<P> orig;
I normi(V a){I z=length_sq(a);return z.h>0?I(root(I(z.h)).h):I(0);}
I denominator(V x,V b){return 1-I(2)*dot3(x,b)+length_sq(x)*length_sq(b);}
V mobpos(V x,V b){return scalev(I(1)/denominator(x,b),subv(x,scalev(length_sq(x),b)));}
void coverleaf(P q,int t,int dep,I delta,I s,V b){
    if(dep<4){
        P l,h;divideP(q,l,h,dep%2);coverleaf(l,t,dep+1,delta,s,b);coverleaf(h,t,dep+1,delta,s,b);return;
    }
    V x=q[0][0];for(auto &row:q)for(auto &v:row)cover(x,v);
    auto jet=jets(q);I jj=length_sq(cross3(jet[0],jet[1]));
    I ar(jj.l>0?root(I(jj.l)).l:0,root(I(jj.h)).h);
    if(t){
        I er=delta*normi(x);for(auto &d:x)d=d+I(-er.h,er.h);
        I w=denominator(x,b);if(w.l<=0)throw 81;
        ar=ar*sq(s)*I(sq(1-delta).l,sq(1+delta).h)/sq(w);
        x=scalev(s,mobpos(x,b));
    }
    cells[t].push_back({x,ar});
}
I scale_range(int t,V b,I A){
    if(b[0].l==0&&b[0].h==0&&b[1].l==0&&b[1].h==0&&b[2].l==0&&b[2].h==0)return I(1);
    I sum{};for(auto &c:cells[t]){I w=denominator(c.pos,b);if(w.l<=0)throw 82;
        sum=sum+c.area*(I(1)/sq(w)-1);}
    return I(1)/root(1+sum/A);
}
I initial_diam(V b){
    bool zero=true;for(auto v:b)if(v.l!=0||v.h!=0)zero=false;
    if(zero)return I(266501)/100000;
    leaf.clear();tree.clear();I rem{},bs=normi(b);double slo=1.;
    for(auto &p:orig){
        V box=p[0][0];for(auto &row:p)for(auto &x:row)cover(box,x);
        I sw=I(1)-bs*normi(box);if(sw.l<=0)throw 84;
        I wide2{};for(auto u:box)wide2=wide2+sq(I(u.h)-I(u.l));
        I e=bs*wide2/(I(2)*sw*sw*sw);rem.h=max(rem.h,e.h);slo=min(slo,sw.l);
        for(auto &row:p)for(auto &v:row)leaf.push_back({mobpos(v,b)});
    }
    build(0,leaf.size());
    // Diameter of any two surface points is bounded by the transformed controls plus 2 rem.
    // Search only on the transformed control hull, where the old certified D need not hold.
    double hi=root(I(upper(tree[0].p,tree[0].p))).h,lo=0;
    for(int h=0;h<16;h++){double midcap=(lo+hi)*.5;if(accept(0,0,sq(I(midcap)).l))hi=midcap;else lo=midcap;}
    I bound=I(hi)+I(2)*rem;
    I generic=(I(266501)/100000)/sq(I(slo));
    return I(0,min(bound.h,generic.h));
}
int bound_endpoints(){
    setup();is_chart=false;ifstream f("world/two-changed-poles-input.txt");
    int ntime,ncase;f>>ntime>>ncase;
    I area,ds,ss;double l,h,el,eu;f>>l>>h>>el>>eu;area=I(l,h);ds=I(0,el);
    f>>l>>h;ss=I(l,h);V motherpole{};for(auto &x:motherpole){f>>l;x=I(l);}
    double mm[3][3];for(auto &row:mm)for(auto &x:row)f>>x;
    if(!f||ntimes_placeholder)throw 86;
    orig=loadphase(0);for(auto &p:orig)coverleaf(p,0,0,I(0),I(1),V{});
    auto last=loadphase(ntime-1);for(auto &p:last){
        for(auto &row:p)for(auto &x:row){auto y=x;for(int i=0;i<3;i++){x[i]=I(0);for(int j=0;j<3;j++)x[i]=x[i]+I(mm[i][j])*y[j];}}
        coverleaf(p,1,0,ds,ss,motherpole);
    }
    ofstream out("world/actual-conformal-endpoint-diameter-and-scales.txt");out<<setprecision(17);
    for(int j=0;j<ncase;j++){
        V a{},b{};for(V* v:{&a,&b})for(auto &x:*v){f>>l;x=I(l);}
        if(!f)throw 87;I sa=scale_range(0,a,area),sb=scale_range(1,b,area),raw=initial_diam(a);
        out<<j<<" "<<raw.h<<" "<<sa.l<<" "<<sa.h<<" "<<sb.l<<" "<<sb.h<<" "<<(raw*sa).h<<endl;
    }return 0;
}
int main(){try{return bound_endpoints();}catch(int e){cerr<<"two-endpoint bound failure "<<e<<endl;return e;}}
'''.replace('ntimes_placeholder','ntime<2')


def f64(q,up):
    return np.nextafter(float(q),np.inf if up else -np.inf)


def bound(p,out,clocks,den):
    q=np.load(p/'physical-quartic-predictor-and-intrinsic-period-data.npz')
    cc=np.load(p/'geometry-reserved-canonical-conformal-controls.npz')['coeff']
    area={}
    for f in p.glob('all-area-controls-*.txt'):
        for line in f.read_text().splitlines():
            w=line.split();area[int(w[0])]=[F(float(v)) for v in w]
    Alo,Ahi=area[0][7:9];terminal=area[max(area)][15:17]
    delta=old.upper_sqrt(F(5))*F(34791,10**9)
    b=old.upper_sqrt(sum(F(float(x))**2 for x in cc[-1,:3]));v=F(2603661,10**6)*b
    u=delta*v/(1-v)
    sl=old.lower_sqrt(Alo/terminal[1])*(1-u)**2/(1+delta);su=old.upper_sqrt(Ahi/terminal[0])*(1+u)**2/(1-delta)
    pred=q['predictors'][:,6:].reshape(-1,5,3,3)
    if cc[0].any() or not np.array_equal(pred[0,0],np.eye(3)):raise ArithmeticError('original initial world')
    with (out/'two-changed-poles-input.txt').open('w') as f:
        print(len(q['times']),len(clocks),file=f)
        print(float(Alo),float(Ahi),f64(delta,True),0,file=f)
        print(f64(sl,False),f64(su,True),*cc[-1,:3],file=f);print(*pred[-1,-1].ravel(),file=f)
        for C in clocks:print(*(C[[0,-1]].ravel()/den),file=f)
    src=spline.CPP.replace('int main(int argc,char**argv){','int original_spline_main(int argc,char**argv){')
    src=src.replace('constexpr int n=81,m=73','constexpr int n=81,m=89').replace('world/world-time-spline-sites.bin','previous/canonical-period-world-knots.bin')
    Path('two_physical_poles.cpp').write_text(src+CPP)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','two_physical_poles.cpp','-o','two_physical_poles'],check=True)
    subprocess.run(['./two_physical_poles'],check=True)
    return np.atleast_2d(np.loadtxt(out/'actual-conformal-endpoint-diameter-and-scales.txt'))


def both_marks(M,C,den,sizes,worldS):
    _,raw,al,au,bl,bu,_=sizes;raw,al,au,bl,bu=map(F,[raw,al,au,bl,bu]);lo=bl/au;hi=bu/al
    a,b=[[F(int(x),den) for x in row] for row in C[[0,-1]]]
    mag=old.upper_sqrt(sum(x*x for x in b));t=mag*worldS
    if t+mag*M.terr>=1:raise ArithmeticError('terminal pole inside the protected ball')
    err=M.terr/((1-t)*(1-t-mag*M.terr))
    X={i:old.mob(v,a) for i,v in M.st[0].items()}
    Y={i:old.mob(v,b) for i,v in M.st[1].items()}
    signs=[]
    for sg,ids,w in M.rec:
        e=M.stationary_bound([X[i] for i in ids],[Y[i] for i in ids],w,sg,lo,hi)-hi*err
        signs.append([int(sg),fixed.down(e/raw)])
    v,w=[Y[i] for i in M.chord]
    dist=old.lower_sqrt(sum((k-l)**2 for k,l in zip(v,w)))-2*err
    return dict(signed=signs,hausdorff=fixed.down((bl*dist-au*raw)/2))
