'use strict';
const I=require('../threefold_interval_v2'),{add:A,sub:S,mul:M,div:D,sqrt:R,frac:F,out}=I,one=F(1),sq=x=>M(x,x),lt=(x,y)=>x[1]<y[0];
function certificate(){
 const a=F(17,10),y=F(13,30),yy=sq(y),k=S(one,yy),tr=A(a,D(one,a)),u=M(a,y),v=D(y,a),W=S(k,sq(u)),V=S(k,sq(v));
 if(!lt(F(0),W)||!lt(F(0),V))throw Error('cap domain');
 const X=M(M(F(2),y),S(S(one,D(yy,F(3))),D(M(F(2),sq(u)),F(3)))),Y=M(M(F(2),y),S(S(one,D(yy,F(3))),D(M(F(2),sq(v)),F(3)))),z=D(M(F(4),S(M(W,R(W)),one)),M(F(3),tr)),w=D(M(F(4),S(M(V,R(V)),one)),M(F(3),tr)),C=D(a,M(sq(k),R(W))),delta=S(Y,X),height=S(z,w),b=S(F(0),A(z,w)),ordinary=R(A(sq(delta),sq(height))),reflected=D(A(sq(b),sq(delta)),M(F(2),b));
 if(!lt(F(0),delta)||!lt(delta,b)||!lt(D(sq(height),F(2)),M(X,Y))||!lt(M(F(2),M(z,w)),M(X,Y))||!lt(ordinary,reflected)||!lt(F(501,250),M(C,ordinary)))throw Error('five-mark inequality');
 return{bits:112,X:out(X),Y:out(Y),z:out(z),w:out(w),C:out(C),ordinary:out(ordinary),reflected:out(reflected),curvatureTimesPrice:out(M(C,ordinary)),strict:true};
}
module.exports={certificate};if(require.main===module)console.log(JSON.stringify(certificate()));
