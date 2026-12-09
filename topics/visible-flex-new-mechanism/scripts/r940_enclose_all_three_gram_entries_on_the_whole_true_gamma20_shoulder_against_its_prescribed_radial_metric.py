"""Outward local Taylor polynomials for the prescribed negative shoulder circumference, in its actual meridian coordinate."""
from fractions import Fraction as F
from math import comb,factorial
import numpy as np
from flint import arb,ctx
def A(t):
    if isinstance(t,arb):return t
    q=F(t);return arb(q.numerator)/q.denominator
def hull(x,y):return x.union(y)
def clamp(x):
    if x<0:return arb(0)
    if x>1:return arb(1)
    if x>=0 and x<=1:return x
    return hull(arb(0),arb(1))
def bez(c,u):
    v=list(c)
    while len(v)>1:v=[(1-u)*a+u*b for a,b in zip(v,v[1:])]
    return v[0]
def power_bernstein(x,n):
    return [sum(x[k]*comb(i,k)/comb(n,k) for k in range(min(i,len(x)-1)+1)) for i in range(n+1)]
def endpoint(x,upper):
    q=np.nextafter(float(x.upper() if upper else x.lower()),np.inf if upper else -np.inf)
    while not (x<A(q) if upper else x>A(q)):q=np.nextafter(q,np.inf if upper else -np.inf)
    return q

class Circumference:
    def __init__(self,cfg,cp):
        d=A(F(cp["arclength_transition_width"]));ks=A(1/F(cp["strong_circle_radius"]));self.rw=A(F(cp["weak_circle_radius"]))
        w=A(F(cp["weak_half_arclength"]));kw=1/self.rw
        self.R=2*((arb.pi()/2-w*kw-d*(ks+kw)/2)/ks+d+w)/arb.pi()
        self.b=A(F(cfg["maximum_weak_meridian_curvature"]));self.ramp=A(F(cfg["curvature_ramp_length"]))
        self.coeff=[list(map(A,[0]*9+[1]*9))]
        for n in range(1,10):
            old=self.coeff[-1];self.coeff.append([(18-n)*(b-a)/self.ramp for a,b in zip(old,old[1:])])
        x=[A(0)]
        for c in self.coeff[0]:x.append(x[-1]+c/18)
        self.bint=x
    def beta(self,s,h,grade):
        # A convex union at the only cutoff prevents choosing the wrong analytic formula at a binary endpoint.
        ramp=self.ramp;b=self.b
        if s<ramp:
            # For interval coefficients use a Bernstein range on the true shortened subinterval,
            # not ordinary interval powers of the global parameter.
            low=max(0.,endpoint(s/ramp,False));high=min(1.,endpoint(s/ramp,True))
            def restricted(c):
                if low>=high:return bez(c,A(low))
                l=A(low);u=A(high);v=list(c);right=[v[-1]]
                while len(v)>1:
                    v=[(1-l)*z+l*w for z,w in zip(v,v[1:])];right.append(v[-1])
                v=right[::-1];y=(u-l)/(1-l);left=[v[0]]
                while len(v)>1:
                    v=[(1-y)*z+y*w for z,w in zip(v,v[1:])];left.append(v[0])
                a=left[0]
                for z in left[1:]:a=hull(a,z)
                return a
            out=[b*ramp*restricted(self.bint)]
            out.extend(b*h**j*restricted(self.coeff[j-1])/factorial(j) for j in range(1,grade+1))
            return out
        if s>=ramp:return [b*(s-ramp/2),b*h]+[A(0)]*(grade-1)
        # Crossing the ramp endpoint. Monotonicity of beta,beta' gives full endpoint bounds;
        # higher derivatives have the stated global polynomial envelopes on the left and are zero on the right.
        out=[hull(A(0),b*s),hull(A(0),b*h)]
        for j in range(2,grade+1):
            v=arb(0)
            for z in self.coeff[j-1]:v=hull(v,z)
            out.append(b*h**j*v/factorial(j))
        return out
    def sine(self,s,h,g):
        b=self.beta(s,h,g);si=[b[0].sin()];co=[b[0].cos()]
        for n in range(1,g+1):
            si.append(sum(j*b[j]*co[n-j] for j in range(1,n+1))/n)
            co.append(-sum(j*b[j]*si[n-j] for j in range(1,n+1))/n)
        return si
    def one(self,a,b,C0):
        h=b-a
        local=self.sine(a,h,8);allrange=self.sine(hull(a,b),h,9)
        cp=[C0]+[h*self.R/self.rw*local[j-1]/j for j in range(1,10)]
        t=[hull(C0,C0+self.R*h/self.rw)]+[h*self.R/self.rw*allrange[j-1]/j for j in range(1,11)]
        errC=t[10];Cend=sum(cp)+errC
        g=[sum(cp[j]*cp[i-j] for j in range(i+1)) for i in range(10)]
        err=sum(t[j]*t[10-j] for j in range(11))
        # Taylor's remainder is x^10 times a derivative coefficient attained somewhere in the parent cell.
        e=hull(A(0),err)
        return Cend,[v+e for v in power_bernstein(g,10)],C0
    def all(self,s):
        c=self.R;out=[]
        if not(self.R>0 and self.rw>0 and self.ramp>0 and self.b>0 and self.b*A(float(s[-1]))<arb.pi() and len(s)==49 and s[0]==0 and np.all(np.diff(s)>0)):raise ArithmeticError("unproved circumference monotonicity")
        for a,b in zip(s,s[1:]):
            c,g,c0=self.one(A(float(a)),A(float(b)),c)
            out.append([[endpoint(v,False),endpoint(v,True)] for v in g]+[[endpoint(c0,False),endpoint(c,True)]])
        return np.asarray(out,dtype="<f8")

import json,subprocess
from pathlib import Path
import r940_enclose_the_entire_true_gamma20_shoulder_with_its_exact_waist_replacement_and_collect_all_mixed_contact_boxes as shoulder

CPP=r'''

using Grid10=array<array<V,11>,11>;
I weights5[6][6];
void metric_weights(){
    int c5[]={1,5,10,10,5,1},c10[]={1,10,45,120,210,252,210,120,45,10,1};
    for(int a=0;a<6;a++)for(int b=0;b<6;b++)weights5[a][b]=I(c5[a]*c5[b])/c10[a+b];
}
Grid10 make_defect(const P&pos,I hs,I hu,const array<I,11>&circ){
    P A{},B{};
    for(int i=0;i<6;i++)for(int j=0;j<6;j++){
        // Elevate the two derivative polynomials to the same bidegree (5,5).
        if(i>0)A[i][j]=scalev(I(i)/hs,subv(pos[i][j],pos[i-1][j]));
        if(i<5)A[i][j]=addv(A[i][j],scalev(I(5-i)/hs,subv(pos[i+1][j],pos[i][j])));
        if(j>0)B[i][j]=scalev(I(j)/hu,subv(pos[i][j],pos[i][j-1]));
        if(j<5)B[i][j]=addv(B[i][j],scalev(I(5-j)/hu,subv(pos[i][j+1],pos[i][j])));
    }
    Grid10 R{};
    for(int t=0;t<36;t++)for(int w=t;w<36;w++){
        int i=t/6,j=t%6,k=w/6,l=w%6;I weight=weights5[i][k]*weights5[j][l];
        auto &v=R[i+k][j+l];I two=t==w?I(1):I(2);
        v[0]=v[0]+(two*weight)*dot3(A[i][j],A[k][l]);
        v[2]=v[2]+(two*weight)*dot3(B[i][j],B[k][l]);
        I ab=dot3(A[i][j],B[k][l]);if(t!=w)ab=ab+dot3(A[k][l],B[i][j]);
        v[1]=v[1]+weight*ab;
    }
    for(int i=0;i<11;i++)for(int j=0;j<11;j++){
        R[i][j][0]=R[i][j][0]-1;R[i][j][2]=R[i][j][2]-circ[i];
    }
    return R;
}
void split_grid(const Grid10&g,Grid10&lo,Grid10&hi,int dim){
    for(int j=0;j<11;j++){
        array<V,11> c;for(int i=0;i<11;i++)c[i]=dim?g[j][i]:g[i][j];
        for(int k=0;k<11;k++){
            if(dim){lo[j][k]=c[0];hi[j][10-k]=c[10-k];}
            else{lo[k][j]=c[0];hi[10-k][j]=c[10-k];}
            for(int i=0;i<10-k;i++)c[i]=scalev(I(.5),addv(c[i],c[i+1]));
        }
    }
}
struct MetricLedger{long long eval=0,ok=0,left=0;double worst_certified=0;};
MetricLedger ledger;ofstream missing;
void gap_test(const P&pos,const Grid10&R,const Rem&er,Address q,I Cmin){
    ledger.eval++;I hs=(I(sr[q.i+1])-I(sr[q.i]))*I(ldexp(1.,-q.a)),hu=(2*PI/I(nu))*I(ldexp(1.,-q.b));
    V range=R[0][0];for(auto&row:R)for(auto v:row)cover(range,v);
    array<V,5> dw{};close_edge(dw,er,q,false);
    V dA=addv(scalev(I(1)/hs,dw[0]),gcor(1,0,q.i)),dB=addv(scalev(I(1)/hu,dw[1]),gcor(0,1,q.i));
    auto jw=jets(pos);V A=scalev(I(1)/hs,jw[0]),B=scalev(I(1)/hu,jw[1]);
    range[0]=range[0]+2*dot3(A,dA)+length_sq(dA);
    range[1]=range[1]+dot3(A,dB)+dot3(dA,B)+dot3(dA,dB);
    range[2]=range[2]+2*dot3(B,dB)+length_sq(dB);
    range[1]=range[1]/Cmin;range[2]=range[2]/sq(Cmin);
    // C may exceed Cmin. Dividing the magnitude by Cmin is safe for absolute-value estimates,
    // but a signed interval must also include contraction toward zero.
    range[1]=hull(0,range[1]);range[2]=hull(0,range[2]);I tol=I(1)/1000000;
    bool ok=true;for(int sign:{-1,1}){
        I a=tol+sign*range[0],c=tol+sign*range[2];
        if(a.l<=0||c.l<=0||(a*c-sq(range[1])).l<=0)ok=false;
    }
    if(ok){ledger.ok++;return;}
    if(q.a+q.b>=12||ledger.eval>1250000){ledger.left++;
        missing<<q.i<<" "<<q.j<<" "<<q.a<<" "<<q.b<<" "<<q.ai<<" "<<q.bi<<" "<<range[0].l<<" "<<range[0].h<<" "<<range[1].l<<" "<<range[1].h<<" "<<range[2].l<<" "<<range[2].h<<"\n";return;}
    int dim=q.a<=q.b?0:1;Address u=q,v=q;if(dim){u.b++;v.b++;u.bi*=2;v.bi=u.bi+1;}else{u.a++;v.a++;u.ai*=2;v.ai=u.ai+1;}
    P l,h;Grid10 ml,mh;divideP(pos,l,h,dim);split_grid(R,ml,mh,dim);gap_test(l,ml,er,u,Cmin);gap_test(h,mh,er,v,Cmin);
}
int grade_main(){
    isSleeve=true;ifstream errors("gamma-bounds.bin",ios::binary);double eb[3][3];readbin(eb,sizeof(eb),errors);
    for(int k=0;k<3;k++)for(int j=0;j<3;j++)gerr[k][j]=I(eb[k][j]);ifstream f("sleeve.bin",ios::binary);
    make_table();weights();input(f);metric_weights();ifstream target("radial-circumference.bin",ios::binary);missing.open("retained-one-ppm-true-shoulder-boxes.txt");
    missing<<setprecision(17);for(int i=0;i<na-1;i++){
        double bounds[12][2];readbin(bounds,sizeof(bounds),target);array<I,11> C;for(int j=0;j<11;j++)C[j]=I(bounds[j][0],bounds[j][1]);I cmin=I(bounds[11][0]);if(cmin.l<=0)throw runtime_error("nonpositive circumference");
        for(int j=0;j<nu;j++){Rem er{};auto p=patch(i,j,er);auto d=make_defect(p,I(sr[i+1])-I(sr[i]),2*PI/I(nu),C);delta_table.clear();gap_test(p,d,er,{i,j,0,0,0,0},cmin);}
    }
    ofstream o("entire-shoulder-directed-gram-receipt.txt");o<<ledger.eval<<" "<<ledger.ok<<" "<<ledger.left<<"\n";
    cout<<"WHOLE GAMMA20 SHOULDER AT ONE PPM "<<ledger.eval<<" "<<ledger.ok<<" "<<ledger.left<<endl;return 0;
}
int main(){return grade_main();}
'''

def main():
    ctx.prec=224
    [src]=list(Path("sleeve").rglob("complete-gamma20-original-waist-negative-annuli-and-canonical-caps.npz"))
    [err]=list(Path("waist-error").rglob("directed-whole-gamma20-minus-frozen-fourier-waist.json"))
    w=json.loads(err.read_text())
    if not w["complete"]:raise ArithmeticError("missing true waist bound")
    with np.load(src) as z,Path("sleeve.bin").open("wb") as f:
        s=z["ell"];j=z["jet"];lo=z["initial_fourier"];hi=z["canonical_edge_fourier"]
        cp=json.loads(str(z["curve_parameters"]));cfg=json.loads(str(z["radial_profile_parameters"]))
        np.asarray([len(s),j.shape[1],len(lo)],dtype="<i4").tofile(f);np.zeros(3,dtype="<f8").tofile(f)
        s.astype("<f8").tofile(f);j.astype("<f8").tofile(f)
        for h in (lo,hi):np.stack((h.real,h.imag),axis=-1).astype("<f8").tofile(f)
        Circumference(cfg,cp).all(s).tofile("radial-circumference.bin")
    np.asarray(w["world_difference_bounds_xyz_by_derivative"],dtype="<f8").tofile("gamma-bounds.bin")
    code=shoulder.source().split("int main(int argc,char**argv){",1)[0]+CPP
    Path("gram.cpp").write_text(code)
    subprocess.run(["g++","-O3","-std=c++17","-fno-fast-math","-ffp-contract=off","gram.cpp","-o","gram"],check=True)
    subprocess.run(["./gram"],check=True)
if __name__=="__main__":main()
