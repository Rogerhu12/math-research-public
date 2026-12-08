// Affine Taylor models on the material square, with one uniform quadratic remainder.
// Included in the directed Bernstein stage before its recursive traversal.
namespace second {
struct T { ::I a{},x{},y{};double r=0; T()=default;T(double z):a(z){} T(::I z):a(z){} T(::I p,::I b,::I c,double d):a(p),x(b),y(c),r(d){} };
inline double mag(::I a){return max(-::lo(a),::hi(a));}
inline double dev(T a){return grow(mag(a.x)+mag(a.y)+a.r);}
inline double lo(T a){return ::lo(a.a)-dev(a)-1.e-14*(mag(a.a)+dev(a))-tiny;}
inline double hi(T a){return ::hi(a.a)+dev(a)+1.e-14*(mag(a.a)+dev(a))+tiny;}
inline T operator+(T a,T b){return {a.a+b.a,a.x+b.x,a.y+b.y,grow(a.r+b.r)};}
inline T operator-(T a){return {-a.a,-a.x,-a.y,a.r};}
inline T operator-(T a,T b){return a+(-b);}
inline T operator*(T a,T b){return {a.a*b.a,a.a*b.x+b.a*a.x,a.a*b.y+b.a*a.y,
  grow(mag(a.a)*b.r+mag(b.a)*a.r+dev(a)*dev(b))};}
inline T inv(T z){double l=lo(z);if(l<=0)throw 2;auto c=::inv(z.a);double ca=mag(c);
  return {c,-(c*c*z.x),-(c*c*z.y),grow(ca*ca*(z.r+dev(z)*dev(z)/l)*(1+3.e-14))};}
inline T operator/(T a,T b){return a*inv(b);}
inline T sq(T a){return a*a;}
inline T rt(T z){double l=lo(z);if(l<=0)throw 2;auto c=::rt(z.a),d=::inv(::I(2)*c);
 double root=sqrt(l)*(1-1.e-14);return {c,d*z.x,d*z.y,grow((mag(d)*z.r+dev(z)*dev(z)/(8*l*root))*(1+3.e-14))};}
inline T gaussian(T z){
 // The argument is exactly nonpositive geometrically (including at the center).
 // Use the derivative on the segment joining z.a to the actual value; an
 // interval center a may differ from the exact center constant by its tiny radius.
 ::I c=::box(::lo(::exppoint(::lo(z.a))),::hi(::exppoint(::hi(z.a))));
 double upper=::hi(::exppoint(min(0.,hi(z))));
 return {c,c*z.x,c*z.y,grow((mag(c)*z.r+.5*upper*dev(z)*dev(z))*(1+3.e-14))};
}
@VECTOR@
@TRANSPORT@
@COORDS@
inline ::I avgline(const ::Net&m,int coordinate,int i,int j){
    return m.a[i][j][coordinate];
}
inline ::I midbern(const ::Net&m,int k,int a,int b){
 static constexpr int comb[6][6]={{1,0,0,0,0,0},{1,1,0,0,0,0},{1,2,1,0,0,0},{1,3,3,1,0,0},{1,4,6,4,1,0},{1,5,10,10,5,1}};
 int x=m.na-1,y=m.nb-1;::I z=0;
 for(int i=0;i<=x-a;i++)for(int j=0;j<=y-b;j++){
    ::I f=avgline(m,k,i,j);
    if(a)f=avgline(m,k,i+1,j)-f;else if(b)f=avgline(m,k,i,j+1)-f;
    z=z+::I(comb[x-a][i]*comb[y-b][j])*f;
 }
 // Unit square in [-1,1]; derivative is half of the derivative in [0,1].
 double factor=double((a?x:1)*(b?y:1))/double(1<<(x+y));return ::I(factor)*z;
}
inline T affine_hull(const ::Net&m,int k){
 ::I a=midbern(m,k,0,0),x=midbern(m,k,1,0),y=midbern(m,k,0,1);double err=0;
 for(int i=0;i<m.na;i++)for(int j=0;j<m.nb;j++){
   ::I u=::I(2*i-m.na+1)/::I(m.na-1),v=::I(2*j-m.nb+1)/::I(m.nb-1);
   ::I d=m.a[i][j][k]-(a+u*x+v*y);err=max(err,mag(d));
 }
 return {a,x,y,grow(err)};
}
inline J hull(const ::Cell&m){J q;for(int i=0;i<6;i++)for(int k=0;k<3;k++)q[i][k]=affine_hull(m.nets[i],k);return q;}
@TEST@
inline V lift(const ::V&a){return {T(a[0]),T(a[1]),T(a[2])};}
inline M lift(const ::M&a){return {lift(a[0]),lift(a[1]),lift(a[2])};}
void init(){for(int i=0;i<2;i++){A[i]=lift(::A[i]);for(const auto&g: ::ga[i])ga[i].push_back({lift(g.c),lift(g.b),lift(g.B),T(g.inv)});}
    scaleSize=T(::scaleSize);for(const auto&v: ::quad)quad.push_back({lift(v.c),lift(v.n),T(v.inv),T(v.k)});}
}
