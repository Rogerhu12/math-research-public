// First time and mixed time/angular derivatives for the same geometric-ray algebra.
struct J {
    I p,u,v,t,ut,vt;
    J(double z=0):p(z){}
    J(I z):p(z){}
    J(I z,I a,I b):p(z),u(a),v(b){}
    J(I z,I a,I b,I c,I d,I e):p(z),u(a),v(b),t(c),ut(d),vt(e){}
};
J operator+(J x,J y){return {x.p+y.p,x.u+y.u,x.v+y.v,x.t+y.t,x.ut+y.ut,x.vt+y.vt};}
J operator-(J x){return {-x.p,-x.u,-x.v,-x.t,-x.ut,-x.vt};}
J operator-(J x,J y){return x+(-y);}
J operator*(J x,J y){
    return {x.p*y.p,x.u*y.p+x.p*y.u,x.v*y.p+x.p*y.v,x.t*y.p+x.p*y.t,
            x.ut*y.p+x.u*y.t+x.t*y.u+x.p*y.ut,
            x.vt*y.p+x.v*y.t+x.t*y.v+x.p*y.vt};
}
J unary_clock(J x,I value,I prime,I second){
    return {value,prime*x.u,prime*x.v,prime*x.t,
            prime*x.ut+second*x.u*x.t,prime*x.vt+second*x.v*x.t};
}
J inverse(J x){I v=inv(x.p);return unary_clock(x,v,-sq(v),I(2)*v*sq(v));}
J operator/(J x,J y){return x*inverse(y);}
J square(J x){return unary_clock(x,sq(x.p),I(2)*x.p,I(2));}
J square_root(J x){I v=root(x.p),a=I(.5)/v;return unary_clock(x,v,a,-a/(I(2)*x.p));}
J expneg(J x){I v=ex(x.p);return unary_clock(x,v,v,v);}
