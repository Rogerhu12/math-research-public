"""Directed spatial two-jets for the tensor-product quintic addition on the real cap."""
from pathlib import Path
from fractions import Fraction
from math import comb, factorial, nextafter, inf
import json
import sys
import numpy as np
import r940_validate_the_covariantly_localized_complete_gamma20_world_on_its_true_signed_focal_cells_and_at_the_cartesian_pole as whole

F=Fraction
KNOT=[F.from_float(x) for x in [*([-1.]*6),*((2*j-7)/7 for j in range(1,7)),*([1.]*6)]]
EDGES=sorted(set(KNOT))

def basis_polys(span):
    a,b=EDGES[span:span+2];center=(a+b)/2;h=b-a
    # Power variable is (x-center)/h, with range [-1/2,1/2] on this knot interval.
    basis=[[F(int(KNOT[i]==a and KNOT[i+1]==b))] for i in range(len(KNOT)-1)]
    for degree in range(1,6):
        nxt=[]
        for i in range(len(basis)-1):
            q=[F(0)]*(degree+1)
            dl=KNOT[i+degree]-KNOT[i];dr=KNOT[i+degree+1]-KNOT[i+1]
            if dl:
                for j,z in enumerate(basis[i]):
                    q[j]+=(center-KNOT[i])*z/dl;q[j+1]+=h*z/dl
            if dr:
                for j,z in enumerate(basis[i+1]):
                    q[j]+=(KNOT[i+degree+1]-center)*z/dr;q[j+1]-=h*z/dr
            nxt.append(q)
        basis=nxt
    if len(basis)!=12 or [sum(v[k] for v in basis) for k in range(6)]!=[1,0,0,0,0,0]:raise ArithmeticError("quintic partition")
    return basis

def directed(v):
    if v==0:return "0 0"
    x=float(v);t=F.from_float(x)
    lo=nextafter(x,-inf) if t>v else x;hi=nextafter(x,inf) if t<v else x
    if not F.from_float(lo)<=v<=F.from_float(hi):raise ArithmeticError("rational interval conversion")
    return f"{lo:.17g} {hi:.17g}"

def export_spline(c):
    if len(c)!=108:raise ArithmeticError("physical quintic control count")
    controls=np.asarray([F.from_float(float(v)) for v in c],dtype=object).reshape(3,6,6)
    bases=[basis_polys(i) for i in range(7)]
    from scipy.interpolate import BSpline
    spline=BSpline(np.array(KNOT,dtype=float),np.eye(12),5)
    for i,B in enumerate(bases):
        lo,hi=EDGES[i:i+2];h=hi-lo
        for t in (F(-3,8),F(0),F(3,8)):
            xx=float((hi+lo)/2+h*t)
            for k in range(3):
                exact=[sum(B[a][b]*factorial(b)*t**(b-k)/(factorial(b-k)*h**k) for b in range(k,6)) for a in range(12)]
                if max(abs(np.array(exact,dtype=float)-spline(xx,k)))>2.e-10:raise ArithmeticError("physical spline derivative convention")
    with Path("true-quintic-coefficients-by-span.txt").open("w") as f:
        f.write(" ".join(format(float(k),".17g") for k in EDGES)+"\n")
        for i,X in enumerate(bases):
            for j,Y in enumerate(bases):
                for ax in range(3):
                    px=-1 if ax==0 else 1;py=-1 if ax==2 else 1
                    Xc=np.array([[X[a][k]+px*X[11-a][k] for k in range(6)] for a in range(6)],dtype=object)
                    Yc=np.array([[Y[a][k]+py*Y[11-a][k] for k in range(6)] for a in range(6)],dtype=object)
                    poly=Xc.T@controls[ax]@Yc
                    hx=EDGES[i+1]-EDGES[i];hy=EDGES[j+1]-EDGES[j]
                    for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
                        for u in range(6-a):
                            for v in range(6-b):
                                z=poly[u+a,v+b]*factorial(u+a)*factorial(v+b)/(factorial(u)*factorial(v)*hx**a*hy**b)
                                f.write(directed(z)+"\n")

CPP=r'''
I edges_q[8],qcoef[7][7][3][6][6][6];
int qorder[6][2]={{0,0},{1,0},{0,1},{2,0},{1,1},{0,2}};
void load_quintic(){
    ifstream f("true-quintic-coefficients-by-span.txt");
    for(auto &a:edges_q){double v;f>>v;a=I(v);}
    for(int i=0;i<7;i++)for(int j=0;j<7;j++)for(int a=0;a<3;a++)for(int k=0;k<6;k++)
       for(int u=0;u<6-qorder[k][0];u++)for(int v=0;v<6-qorder[k][1];v++){
            double l,h;f>>l>>h;if(!f||l>h||!isfinite(l)||!isfinite(h))throw 191;
            qcoef[i][j][a][k][u][v]=I(l,h);
       }
}
TJet qchain(const array<I,6>&p,const TJet&x,const TJet&y){
    return {p[0],p[1]*x.x+p[2]*y.x,p[1]*x.y+p[2]*y.y,
       p[3]*sq(x.x)+2*p[4]*x.x*y.x+p[5]*sq(y.x)+p[1]*x.xx+p[2]*y.xx,
       p[3]*x.x*x.y+p[4]*(x.x*y.y+x.y*y.x)+p[5]*y.x*y.y+p[1]*x.xy+p[2]*y.xy,
       p[3]*sq(x.y)+2*p[4]*x.y*y.y+p[5]*sq(y.y)+p[1]*x.yy+p[2]*y.yy};
}
array<V,6> add_quintic(array<V,6> W,TJet x,TJet y){
    // x and y belong to the unit disk. Polar interval boxes can cross both +/-1
    // by roundoff or dependency, so clip only coordinate values, keeping their full jets.
    x.v=both(x.v,I(-1,1));y.v=both(y.v,I(-1,1));
    I z=sq(x.v)+sq(y.v);if(z.h<=I(.015625).l)return W;
    I v=(z-I(.015625))/(I(.0625)-I(.015625));v=I(max(0.,min(1.,v.l)),max(0.,min(1.,v.h)));
    I w=I(1)-v,fac=I(1)/(I(.0625)-I(.015625));I gate,gate1,gate2;
    if(z.l>=.0625){gate=1;gate1=0;gate2=0;}
    else{gate=ipow(v,3)*(10+v*(-15+6*v));gate=both(gate,I(0,1));
         gate1=30*sq(v)*sq(w)*fac;gate2=60*v*w*(1-2*v)*sq(fac);}
    I o=1-z,f=gate*ipow(o,3),fz=gate1*ipow(o,3)-3*gate*sq(o),fzz=gate2*ipow(o,3)-6*gate1*sq(o)+6*gate*o;
    auto G=qchain({f,2*x.v*fz,2*y.v*fz,2*fz+4*sq(x.v)*fzz,4*x.v*y.v*fzz,2*fz+4*sq(y.v)*fzz},x,y);
    int l=0,r=6,b=0,t=6;
    while(l<6&&edges_q[l+1].h<x.v.l)l++;while(r>0&&edges_q[r].l>x.v.h)r--;
    while(b<6&&edges_q[b+1].h<y.v.l)b++;while(t>0&&edges_q[t].l>y.v.h)t--;
    for(int ax=0;ax<3;ax++){
        array<I,6> p{};bool available=false;
        for(int i=l;i<=r;i++)for(int j=b;j<=t;j++){
           I X=both(x.v,I(edges_q[i].l,edges_q[i+1].h)),Y=both(y.v,I(edges_q[j].l,edges_q[j+1].h));
           X=(X-(edges_q[i]+edges_q[i+1])/2)/(edges_q[i+1]-edges_q[i]);
           Y=(Y-(edges_q[j]+edges_q[j+1])/2)/(edges_q[j+1]-edges_q[j]);
           for(int k=0;k<6;k++){
               I val=0;
               for(int a=5-qorder[k][0];a>=0;a--){
                   I row=0;for(int b0=5-qorder[k][1];b0>=0;b0--)row=row*Y+qcoef[i][j][ax][k][a][b0];
                   val=val*X+row;
               }
               p[k]=available?hull(p[k],val):val;
           }available=true;
        }
        if(!available)throw 192;
        auto P=mulj(G,qchain(p,x,y));I tt[]={P.v,P.x,P.y,P.xx,P.xy,P.yy};
        for(int i=0;i<6;i++)W[i][ax]=W[i][ax]+tt[i];
    }return W;
}
array<V,6> composed(const array<V,6>&canonical,I s,I u){
    auto e=sc(u);TJet r{1-s/I(Smax),-I(1)/I(Smax),0,0,0,0};
    return add_quintic(prior_composed(canonical,s,u),mulj(r,TJet{e.c,0,-e.s,0,0,-e.c}),mulj(r,TJet{e.s,0,e.c,0,0,-e.s}));
}
array<V,6> composed_cart(I x,I y){return add_quintic(prior_composed_cart(x,y),TJet{x,1,0,0,0,0},TJet{y,0,1,0,0,0});}
'''

def source():
    s=whole.source()
    s=s.replace("array<V,6> composed(const","array<V,6> prior_composed(const",1)
    s=s.replace("array<V,6> composed_cart(I","array<V,6> prior_composed_cart(I",1)
    i=s.index("array<V,6> world_jet(")
    return s[:i]+CPP+s[i:].replace("read_reference();if(group==8)","read_reference();load_quintic();if(group==8)",1)

def prepare(data):
    # All explicit curvature-foot fields add linearly, independently of the knot-spline.
    v={k:data[k] for k in data.files} if hasattr(data,"files") else dict(data)
    v["second_only_centers"]=np.vstack((v["second_only_centers"],v.get("latest_curvature_centers",np.empty((0,9)))))
    v["world"]=np.r_[v["world"],v.get("latest_curvature_coefficients",np.empty(0))]
    whole.prepare(v)
    export_spline(v["quintic_world"])

def main():
    [f]=list(Path("actual-quintic-parent").rglob("*.npz"))
    [rep]=list(Path("actual-quintic-parent").rglob("*.json"))
    [base]=list(Path("canonical").rglob(whole.ten.cert.bounds.old.OUT+".npz"))
    with np.load(f) as z:prepare(z)
    with np.load(base) as z:ss=z["s"]
    record=json.loads(rep.read_text())
    actual=record["geometry"]["worst_focal_s_u"];initial=record["physical_repair"]["reported_independent_foot"]
    hot=set()
    for s,u in (actual,initial):
        i=int(np.searchsorted(ss,s)-1)
        for si in range(max(0,i-2),min(len(ss)-1,i+3)):
            for a in (u,-u,np.pi+u,np.pi-u):
                j=int((a%(2*np.pi))*256/(2*np.pi))
                hot.update((si,t%256) for t in range(j-2,j+3))
    Path("actual-focal-priority.txt").write_text("".join(f"{i} {j}\n" for i,j in sorted(hot)))
    whole.ten.cert.CPP=source();whole.ten.cert.main(int(sys.argv[1]),8)
if __name__=="__main__":main()
