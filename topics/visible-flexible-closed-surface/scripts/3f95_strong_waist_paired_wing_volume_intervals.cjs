'use strict';
// Closed intervals on binary64. Every arithmetic endpoint is enlarged by more
// than four ulps and an absolute error at all subunit magnitudes used here.
const e=2**-49,R=(a,b)=>[a-e*Math.max(1,Math.abs(a)),b+e*Math.max(1,Math.abs(b))];
const p=x=>[x,x],q=(a,b)=>R(a/b,a/b),pi=[3.1415926535897927,3.141592653589794];
const a=(x,y)=>R(x[0]+y[0],x[1]+y[1]),n=x=>[-x[1],-x[0]],s=(x,y)=>a(x,n(y));
const m=(x,y)=>{const t=x[0]*y[0],u=x[0]*y[1],v=x[1]*y[0],w=x[1]*y[1];
 return R(Math.min(t,u,v,w),Math.max(t,u,v,w));};
const d=(x,y)=>{if(y[0]<=0&&y[1]>=0)throw Error('zero denominator');return m(x,R(1/y[1],1/y[0]));};
const k=(t,x)=>m(p(t),x),h=(x,y)=>[Math.min(x[0],y[0]),Math.max(x[1],y[1])];
const abs=x=>Math.max(Math.abs(x[0]),Math.abs(x[1])),sq=x=>{const y=m(x,x);return [Math.max(0,y[0]),y[1]];};
const rt=x=>{if(x[0]<-1e-10)throw Error('negative radicand');const y=R(Math.sqrt(Math.max(0,x[0])),Math.sqrt(x[1]));
 const v=R(y[0],y[1]);
 if(v[0]>0&&v[0]*v[0]>=x[0]||v[1]*v[1]<=x[1])throw Error('square-root rounding enclosure unresolved');
 return [Math.max(0,v[0]),v[1]];};
function pow(x,i){if(i===0)return p(1);if(i===1)return x;const v=pow(x,i>>1),z=sq(v);return i%2?m(z,x):z;}
function trig(x){
 const c=(x[0]+x[1])/2,i=Math.round(c/(Math.PI/2)),z=s(p(c),k(i/2,pi)),zz=sq(z);
 if(abs(z)>1)throw Error('trig center outside Taylor zone');
 let sin=z,cos=p(1),b=z,t=p(1);
 for(let j=1;j<=13;j++){b=d(n(m(b,zz)),p(2*j*(2*j+1)));t=d(n(m(t,zz)),p(2*j*(2*j-1)));sin=a(sin,b);cos=a(cos,t);}
 // At |z|<=1 both remainders are <1/27!<1e-27. The additional
 // displacement to any x in the input box uses the derivative bound one.
 const w=abs(s(x,p(c)))+1e-23,v=R(-w,w);sin=a(sin,v);cos=a(cos,v);
 return [[cos,sin],[n(sin),cos],[n(cos),n(sin)],[sin,n(cos)]][(i%4+4)%4];
}
function jmul(x,y){return [m(x[0],y[0]),a(m(x[1],y[0]),m(x[0],y[1])),
 a(a(m(x[2],y[0]),k(2,m(x[1],y[1]))),m(x[0],y[2]))];}
function jpow(x,t){const y=t===3.5?rt(pow(x[0],7)):pow(x[0],t);
 const b=k(t,d(y,x[0])),c=k(t-1,d(b,x[0]));return [y,m(b,x[1]),a(m(b,x[2]),m(c,sq(x[1])))];}
function profile(j,x,beta,early){
 const zero=p(0),one=p(1),top=j<3,sg=top?1:-1,D=q(9,200),HH=m(q(5,4),a(s(one,D),m(q(2,7),sq(D))));
 if(j===1||j===4){const dx=j===1?q(-3,25):q(3,25);return {r:[a(j===1?q(28,25):one,m(dx,x)),dx,zero],z:[k(sg,HH),zero,zero]};}
 const outer=j===0||j===5,sv=j===0||j===3?-1:1,v=sv===1?x:s(one,x),sign=outer?1:-1,b=outer?beta:q(1,5),R0=outer?q(28,25):one;
 const w=rt(s(p(2),sq(v))),y=k(sign,m(v,w)),yv=k(2*sign,d(s(one,sq(v)),w)),yvv=k(sign,a(k(-4,d(v,w)),k(2,d(m(v,s(one,sq(v))),pow(w,3)))));
 const ry=a(q(3,4),k(6,m(b,pow(y,5)))),r=a(a(R0,m(q(3,4),y)),m(b,pow(y,6))),
 rv=m(ry,yv),rvv=a(m(ry,yvv),k(30,m(b,m(pow(y,4),sq(yv)))));
 let f,fv,fvv;if(early){const u=d(v,D);
 f=m(sq(D),m(pow(u,5),a(s(one,u),m(q(2,7),sq(u)))));
 fv=m(D,m(pow(u,4),a(s(p(5),k(6,u)),k(2,sq(u)))));
 fvv=m(pow(u,3),a(s(p(20),k(30,u)),k(12,sq(u))));}
 else{f=a(s(sq(v),m(D,v)),m(q(2,7),sq(D)));fv=s(k(2,v),D);fvv=p(2);}
 return {r:[r,k(sv,rv),rvv],z:[k(sg,s(HH,m(q(5,4),f))),k(-sg*sv*1.25,fv),k(-sg*1.25,fvv)]};
}
function poly(c,x,der=0){let z=p(0);for(let i=c.length-1;i>=der;i--)z=a(m(z,x),p(c[i]*(der===0?1:der===1?i:i*(i-1))));return z;}
const smooth=[[0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]];
module.exports={p,q,pi,R,a,n,s,m,d,k,h,abs,sq,rt,pow,trig,jmul,jpow,profile,poly,smooth};