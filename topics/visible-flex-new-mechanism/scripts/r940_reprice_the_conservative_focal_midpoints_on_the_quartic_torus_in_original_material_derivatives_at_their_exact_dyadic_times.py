"""Use the original derivative nets and the local true area scale at each retained curvature midpoint."""
from pathlib import Path
from fractions import Fraction as F
from math import comb
import json, subprocess
import numpy as np
import quarticarea,exact_focal
from fullcheck import B,plusroot
from quarticproof import inverse
from focal_tail import floorfloat,ceilfloat

CPP=r'''
struct OriginalJet { V v[6]; };
I positive_abs(I a){return I(a.l>0?a.l:(a.h<0?-a.h:0),max(a.h,-a.l));}
void focal_bernstein_at(int deg,I s,I *out){
    out[0]=I(1);for(int k=1;k<=deg;k++){out[k]=out[k-1]*s;
    for(int j=k-1;j>=1;j--)out[j]=(1-s)*out[j]+s*out[j-1];out[0]=(1-s)*out[0];}
}
I focal_at(const OriginalJet *data,V b,I u,I v,I t){
    I a[6],bb[6],c[5];focal_bernstein_at(5,u,a);focal_bernstein_at(5,v,bb);focal_bernstein_at(4,t,c);
    V z[6]{};
    for(int i=0;i<6;i++)for(int j=0;j<6;j++)for(int k=0;k<5;k++){
        I w=a[i]*bb[j]*c[k];const auto &node=data[36*k+6*i+j];
        for(int l=0;l<6;l++)z[l]=addv(z[l],scalev(w,node.v[l]));}
    V N=cross3(z[1],z[2]);I j=length_sq(N);if(j.l<=0)throw 41;N=scalev(1/root(j),N);
    I g0=length_sq(z[1]),g1=dot3(z[1],z[2]),g2=length_sq(z[2]),b0=dot3(z[3],N),b1=dot3(z[4],N),b2=dot3(z[5],N);
    I H=(g2*b0-2*g1*b1+g0*b2)/(2*j),K=(b0*b2-sq(b1))/j;
    I k2=sq(H)-K;if(k2.h<0)throw 42;k2=I(max(0.,k2.l),max(0.,k2.h));
    I D=1-2*dot3(z[0],b)+length_sq(b)*length_sq(z[0]);if(D.l<=0)throw 43;
    I w=2*dot3(subv(scalev(length_sq(b),z[0]),b),N);
    return positive_abs(D*H+w)+D*root(k2);
}
int check_points(){
    setup();ifstream times("world/full-conformal-original-intervals.txt"),in("world/individual-focal-sites.txt");
    ofstream out("world/individual-corrected-focal-price.txt");out<<setprecision(17);
    int ph,raw;double r0,r1,t0,t1,d;
    while(times>>ph>>raw>>r0>>r1>>t0>>t1){
        for(auto &q:L)for(auto &r:q)for(auto &v:r){times>>d;v=I(d);}V b0,b1;
        for(auto &v:b0){times>>d;v=I(d);}for(auto&v:b1){times>>d;v=I(d);}if(!times)throw 44;
        if(ph!=77)continue;
        auto x=loadphase(raw),y=loadphase(raw+1);bern();local_coeff((I(t0)-I(r0))/(I(r1)-I(r0)),(I(t1)-I(r0))/(I(r1)-I(r0)));
        int old=-1,id;double u,v,t,sl,su,cl,cu,ad;string address;OriginalJet data[180];
        while(in>>id>>address>>u>>v>>t>>sl>>su>>cl>>cu>>ad){
            if(id!=old){
                for(int i=0;i<5;i++){P q;for(int a=0;a<6;a++)for(int h=0;h<6;h++){
                    V xx=x[id][a][h],dx=subv(y[id][a][h],xx);q[a][h]=map2(localmat[i][0],xx,localmat[i][1],dx);}
                    Deriv dd[36];net6(q,dd);
                    for(int a=0;a<36;a++){auto &node=data[36*i+a];node.v[0]=q[a/6][a%6];for(int l=0;l<5;l++)node.v[l+1]=dd[a].v[l];}
                }old=id;
            }
            V b=addv(scalev(1-I(t),b0),scalev(I(t),b1));I k=focal_at(data,b,I(u),I(v),I(t));
            I bot=I(266362)/1000000*(I(cl)*k-I(ad))/I(su),top=I(266501)/1000000*(I(cu)*k+I(ad))/I(sl);
            out<<id<<" "<<address<<" "<<u<<" "<<v<<" "<<t<<" "<<k.l<<" "<<k.h<<" "<<bot.l<<" "<<top.h<<"\n";
        }return 0;
    }throw 45;
}}
int main(){try{return marked_energy::check_points();}catch(int i){cerr<<i<<endl;return i;}}
'''

def point(address):
    lower=[0,0,0];depth=[0,0,0]
    for x in address[1:]:
        m=int(x);axis=m//2;lower[axis]=2*lower[axis]+m%2;depth[axis]+=1
    return tuple(F(2*i+1,2**(1+d)) for i,d in zip(lower,depth))


def main():
    quarticarea.prepare();w=Path('world');p=Path('previous')
    rows=[line.split() for f in p.glob('all-area-controls-*.txt') for line in f.read_text().splitlines()]
    counts={int(x[0]):x for x in rows};assert len(counts)==107
    x=counts[77];a=[B(F(float(x[i])),F(float(x[i+1]))) for i in range(7,len(x),2)]
    A0=B(F(float(counts[0][7])),F(float(counts[0][8])))
    h=json.loads((p/'every-physical-time-period-newton-ball-and-remaining-addresses.json').read_text());assert not h[-1]
    radii={j:F(float(np.nextafter(r,np.inf)))/(2*(1-F(float(np.nextafter(q,np.inf))))) for j,k,d,nu,eta,r,q in h[1] if k==d==0}
    m=F(float(x[5]));b=F(float(x[6]));delta=plusroot(5)*radii[int(x[1])];beta=b*m;e=beta*delta/(1-beta)
    cmax=(1+e)**2*(1+delta)/(1-delta)**2;cmin=(1-e)**2*(1-delta)/(1+delta)**2
    add=2*b*b*delta*m+2*b*(1+beta)*(2*delta/(1-delta)+max(cmax-1,1-cmin))
    inv=inverse([[comb(4,k)*F(i,4)**k*(1-F(i,4))**(4-k) for k in range(5)] for i in range(5)])
    co=[sum((v*aa for v,aa in zip(rr,a[:5])),B(0)) for rr in inv]
    costs={};total=0
    with (w/'individual-focal-sites.txt').open('w') as out:
        for f in p.glob('still-open-corrected-focal-*.txt'):
            with f.open() as source:
                for line in source:
                    if not line.startswith('77 ') or not line.rstrip().endswith('needs_true_correction'):continue
                    seg,cell,address,tag=line.split();u,v,t=point(address)
                    if t not in costs:
                        area=sum((comb(4,k)*t**k*(1-t)**(4-k)*z for k,z in enumerate(co)),B(0))+B(-a[5].hi,a[5].hi)
                        sl=(1-e)**2/((1+delta)*plusroot(area.hi/A0.lo))
                        su=plusroot(A0.hi/area.lo)*(1+e)**2/(1-delta)
                        costs[t]=[floorfloat(sl),ceilfloat(su),floorfloat(cmin),ceilfloat(cmax),ceilfloat(add)]
                    out.write(' '.join([cell,address]+[format(float(i),'.17g') for i in (u,v,t,*costs[t])])+'\n');total+=1
    assert total==7714
    (w/'original-jet-at-midpoints.cpp').write_text(quarticarea.prefix()+exact_focal.EXTRA[:exact_focal.EXTRA.index('int run(int lo,int hi)')]+CPP)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math',str(w/'original-jet-at-midpoints.cpp'),'-I.','-o','pointcheck'],check=True)
    subprocess.run(['./pointcheck'],check=True)
    prices=[r.split() for r in (w/'individual-corrected-focal-price.txt').read_text().splitlines()]
    assert len(prices)==total
    lo=np.array([float(row[-2]) for row in prices]);hi=np.array([float(row[-1]) for row in prices])
    report=dict(addresses=total,distinct_exact_times=len(costs),Dlower_violations=int(sum(lo>1)),true_cap_certificate_at_points=int(sum(hi<1)),
        inconclusive=int(sum((lo<=1)&(hi>=1))),max_lower=float(lo.max()),max_upper=float(hi.max()),
        worst_by_lower=prices[int(lo.argmax())],worst_by_upper=prices[int(hi.argmax())])
    print('corrected cap and initial diameter bracket at the retained original focal midpoints',report,flush=True)
    (w/'separated-cap-and-initial-diameter-focal-checks.json').write_text(json.dumps(report))
if __name__=='__main__':main()
