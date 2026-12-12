// Centered interval second derivatives for the two coordinates of a geometric cube face.
// Pairs (cp,cu,cv) are independent interval values at the cell midpoint.
static thread_local double coordinate_radius=0.;
I intersection(I x,I y){
    I z(std::max(x.l,y.l),std::min(x.h,y.h));
    if(z.l>z.h)throw std::runtime_error("disjoint valid centered enclosures");
    return z;
}
I centered(I center,I a,I b){
    double aa=std::max(std::abs(a.l),std::abs(a.h)),bb=std::max(std::abs(b.l),std::abs(b.h));
    double e=up(coordinate_radius*up(aa+bb));
    return center+I(-e,e);
}
struct J{
    I p,u,v,uu,uv,vv,cp,cu,cv;
    J(double x=0):p(x),cp(x){}
    J(I x):p(x),cp(x){}
    // The three-argument constructor is used only for dyadic planar coordinates.
    J(I x,I a,I b):p(x),u(a),v(b),cp(.5*(x.l+x.h)),cu(a),cv(b){}
    J(I x,I a,I b,I aa,I ab,I bb,I center,I ac,I bc):
        p(x),u(a),v(b),uu(aa),uv(ab),vv(bb),cp(center),cu(ac),cv(bc){
        u=intersection(u,centered(cu,uu,uv));
        v=intersection(v,centered(cv,uv,vv));
        p=intersection(p,centered(cp,u,v));
    }
};
J operator+(const J& x,const J& y){
    return J(x.p+y.p,x.u+y.u,x.v+y.v,x.uu+y.uu,x.uv+y.uv,x.vv+y.vv,
             x.cp+y.cp,x.cu+y.cu,x.cv+y.cv);
}
J operator-(const J& x){return J(-x.p,-x.u,-x.v,-x.uu,-x.uv,-x.vv,-x.cp,-x.cu,-x.cv);}
J operator-(const J& x,const J& y){return x+(-y);}
J operator*(const J& x,const J& y){
    return J(x.p*y.p,x.u*y.p+x.p*y.u,x.v*y.p+x.p*y.v,
             x.uu*y.p+I(2)*x.u*y.u+x.p*y.uu,
             x.uv*y.p+x.u*y.v+x.v*y.u+x.p*y.uv,
             x.vv*y.p+I(2)*x.v*y.v+x.p*y.vv,
             x.cp*y.cp,x.cu*y.cp+x.cp*y.cu,x.cv*y.cp+x.cp*y.cv);
}
J chain(const J& x,I f,I d,I dd,I fc,I dc){
    return J(f,d*x.u,d*x.v,dd*sq(x.u)+d*x.uu,dd*x.u*x.v+d*x.uv,
             dd*sq(x.v)+d*x.vv,fc,dc*x.cu,dc*x.cv);
}
J inverse(const J& x){I y=inv(x.p),c=inv(x.cp);return chain(x,y,-sq(y),I(2)*sq(y)*y,c,-sq(c));}
J operator/(const J& x,const J& y){return x*inverse(y);}
J square(const J& x){return chain(x,sq(x.p),I(2)*x.p,I(2),sq(x.cp),I(2)*x.cp);}
J square_root(const J& x){
    I y=root(x.p),d=I(.5)/y,c=root(x.cp);
    return chain(x,y,d,-I(2)*d*sq(d),c,I(.5)/c);
}
J expneg(const J& x){I y=ex(x.p),c=ex(x.cp);return chain(x,y,y,y,c,c);}
