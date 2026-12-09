"""Check the oriented first-contact vectors on the exact retained open-cap boundary boxes."""
from pathlib import Path
import inspect,sys
import r940_refine_only_the_retained_positive_cap_boundary_feet_with_signed_fourier_two_jets_and_stable_normal_derivatives as prior

ORIENTED=r'''
bool restrict_scalar(I &t,I x,I y){
    if(misses_zero(x-t*y))return false;
    if(misses_zero(y)){I z=x/y;t.l=max(t.l,z.l);t.h=min(t.h,z.h);}
    return t.l<=t.h;
}
bool has_oriented_contact(const TwoJet&p,const TwoJet&q,int c,int k){
    V d=subv(q.e.x,p.e.x),n=p.e.n,m=q.e.n;
    I D=length_sq(d),mn=both(dot3(n,m),I(1)-length_sq(subv(n,m))/2);
    V v=addv(scalev(I(c),n),scalev(I(k),m));I t(0,r.h);
    I norm=both(length_sq(v),I(c*c+k*k)+I(2*c*k)*mn);
    if(norm.l>0){I z=root(D/norm);t.l=max(t.l,z.l);t.h=min(t.h,z.h);if(t.l>t.h)return false;}
    for(int pass=0;pass<2;pass++){
        for(int j=0;j<3;j++)if(!restrict_scalar(t,d[j],v[j]))return false;
        if(!restrict_scalar(t,dot3(d,n),I(c)+k*mn)||!restrict_scalar(t,dot3(d,m),I(k)+c*mn))return false;
        for(auto axis:{q.e.es,q.e.eu}){
            if(!restrict_scalar(t,dot3(d,axis),I(c)*dot3(n,axis)))return false;
        }
        if(!restrict_scalar(t,dot3(d,p.e.eu),I(k)*dot3(m,p.e.eu)))return false;
        if(c==0){if(misses_zero(dot3(m,p.e.eu)))return false;}
        else if(p.valid&& !restrict_scalar(t,dot3(m,p.e.eu),I(-c)*dot3(m,p.bu)))return false;
    }
    return true;
}
bool oriented_separates(const TwoJet&p,const TwoJet&q,bool edge){
    if(edge||!p.valid||!q.valid)return false;
    V d=subv(q.e.x,p.e.x);if(length_sq(d).l<=0)return false;
    for(int s:{-1,1}){
        if(has_oriented_contact(p,q,0,-2*s))return false;
        for(int k:{-s,s,3*s})if(has_oriented_contact(p,q,s,k))return false;
    }return true;
}
bool specific_segment(const TwoJet&z,const TwoJet&q,Site p,Site b){
    if(!z.valid)return false;
    double a=ldexp(1.,-p.b),h=ldexp(1.,-b.b),rs=ldexp(1.,-b.a);
    I du=(I(b.j+b.bi*h,b.j+(b.bi+1)*h)-I(p.j+p.bi*a,p.j+(p.bi+1)*a));
    int shift=(int)lround(mid(du)/nu);du=(du-I(shift*nu))*(2*PI/I(nu));
    I ds(0);if(!b.edge){
        if(b.i>=na-1)return false;
        ds=I(sr[b.i])+(I(sr[b.i+1])-I(sr[b.i]))*I(b.ai*rs,(b.ai+1)*rs)-I(sr[0]);
    }
    // The inequalities below are homogeneous of degree two in the actual material direction.
    if(misses_zero(ds)&&(!misses_zero(du)||mag(ds)>=mag(du))){du=du/ds;ds=I(1);}
    else if(misses_zero(du)){ds=ds/du;du=I(1);}
    else return false;
    V e=addv(scalev(ds,z.e.es),scalev(du,z.e.eu)),bvec=addv(scalev(ds,z.bs),scalev(du,z.bu));
    V atq=addv(scalev(ds,q.e.es),scalev(du,q.e.eu));I en=length_sq(e),EBB=dot3(e,bvec);
    if(!b.edge){
        I d0=dot3(atq,e),d1=dot3(atq,bvec);
        if((d0-r*I(mag(d1))).l>0)return true;
    }
    return (en-r*I(mag(EBB))).l>0&&(en-sq(r)*length_sq(bvec)-r*osc(EBB)).l>0;
}
bool witness(const TwoJet&p,const TwoJet&q){
    V d=subv(q.e.x,p.e.x);I D=length_sq(d);
    if(D.l<=0)return false;
    for(int c:{-1,1}){
        I x=D-2*c*r*dot3(d,p.e.n),y=D+2*c*r*dot3(d,q.e.n);
        I op=D-2*c*r*dot3(d,addv(p.e.n,q.e.n))-sq(r)*length_sq(subv(p.e.n,q.e.n));
        if(x.h<0||y.h<0||op.h<0)return true;
    }return false;
}
Site centerpiece(Site p){
    int k=3;p.bi=(p.bi<<k)+(1<<(k-1));p.b+=k;
    if(!p.edge){p.ai=(p.ai<<k)+(1<<(k-1));p.a+=k;}return p;
}
'''
def revised_main(group):
    if not 0<=group<4:raise ValueError("invalid group")
    source=prior.EXTRA
    source=source.replace("bool local_union(Site p",ORIENTED+"\\nbool local_union(Site p".replace("\\n","\n"))
    source=source.replace("if(!q.edge&&end_monotone(z,v.e))return true;","if(specific_segment(z,v,p,q))return true;\n    if(!q.edge&&end_monotone(z,v.e))return true;")
    source=source.replace("if(h-l>36||(!q.edge&&q.i>32))","if(h-l>75||(!q.edge&&q.i>64))").replace("rlast)>220","rlast)>650")
    source=source.replace("ofstream residual_file;","ofstream residual_file,witness_file;long long tight_n=0,shown=0;")
    source=source.replace("if(necessary(a,b,q.edge)){st++;return;}","if(necessary(a,b,q.edge)){st++;return;}\n    if(oriented_separates(a,b,q.edge)){tight_n++;return;}")
    source=source.replace("if(depth>=9||nx>=2300000){","""if(depth==0&&shown<24){
        Site P=centerpiece(p),Q=centerpiece(q);
        if(witness(momentjet(P),momentjet(Q))){
            shown++;witness_file<<P.j<<" "<<P.b<<" "<<P.bi<<" "<<Q.i<<" "<<Q.j<<" "<<Q.a<<" "<<Q.b<<" "<<Q.ai<<" "<<Q.bi<<" "<<int(Q.edge)<<"\\\\n";
        }
    }
    if(depth>=9||nx>=1900000){""".replace("\\\\n","\\n"))
    start=source.index('string id=to_string(group);ifstream pending')
    end=source.index('    ofstream out(',start)
    source=source[:start]+r'''string id=to_string(group);
    ifstream pending("original-boundary-"+id+".txt");residual_file.open("oriented-remainder-"+id+".txt");
    witness_file.open("oriented-negative-witness-"+id+".txt");
    int j,jb,jbi,i,k,a,b,ai,bi,ed;long long parent=0;map<int,long long> histogram;
    while(pending>>j>>jb>>jbi>>i>>k>>a>>b>>ai>>bi>>ed){
        histogram[ed?-1:i]++;parent++;
        detail({0,j,0,jb,0,jbi,true},{i,k,a,b,ai,bi,(bool)ed},0);
    }
    int expected[]={6270,0,22,6262};if(parent!=expected[group])throw runtime_error("incomplete exact retained stream");
'''+source[end:]
    source=source.replace('sharp-cap-boundary-count','oriented-cap-count').replace('<<lo<<" "<<le','<<lo<<" "<<tight_n<<" "<<shown<<" "<<le')
    runner=inspect.getsource(prior.main)
    runner=runner.replace('def main(group):','def run(group):').replace('Path("old-boundary").rglob("exact-boundary-soft-rolling-unresolved-"','Path("old-boundary").rglob("retained-sharp-cap-boundary-"')
    scope=dict(vars(prior),EXTRA=source);exec(compile(runner,__file__,"exec"),scope);scope["run"](group)
if __name__=="__main__":revised_main(int(sys.argv[1]))
