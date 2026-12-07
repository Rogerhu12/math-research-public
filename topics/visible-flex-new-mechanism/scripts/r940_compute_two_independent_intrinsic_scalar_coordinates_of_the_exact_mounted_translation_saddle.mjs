function invariants(){
 const gcd=(a,b)=>{a=a<0n?-a:a; b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a||1n};
 const f=(a,b=1)=>{a=BigInt(a);b=BigInt(b);const h=gcd(a,b)*(b<0n?-1n:1n);return [a/h,b/h]};
 const add=(x,y)=>f(x[0]*y[1]+x[1]*y[0],x[1]*y[1]),mul=(x,y)=>f(x[0]*y[0],x[1]*y[1]),inv=x=>f(x[1],x[0]),neg=x=>f(-x[0],x[1]),sub=(x,y)=>add(x,neg(y)),sm=(...a)=>a.reduce(add,f(0));
 const j=(x)=>[x,f(0),f(0),f(0),f(0),f(0)],js=(x,y)=>x.map((v,i)=>add(v,y[i]));
 function m(x,y){return [mul(x[0],y[0]),sm(mul(x[1],y[0]),mul(x[0],y[1])),sm(mul(x[2],y[0]),mul(x[0],y[2])),sm(mul(x[3],y[0]),mul(x[1],y[1]),mul(x[1],y[1]),mul(x[0],y[3])),sm(mul(x[4],y[0]),mul(x[1],y[2]),mul(x[2],y[1]),mul(x[0],y[4])),sm(mul(x[5],y[0]),mul(x[2],y[2]),mul(x[2],y[2]),mul(x[0],y[5]))]}
 function recip(x){let a=inv(x[0]),e=x.map((v,i)=>i?mul(v,a):f(0));return m(j(a),js(js(j(f(1)),e.map(neg)),m(e,e)))}
 const k=(a,b)=>j(f(a,b)),sX=f(3,5),cX=f(4,5),sY=f(8,17),cY=f(15,17);
 function angle(x,c,i){let a=j(x);a[i]=mul(f(2),c);a[i===1?3:5]=mul(f(-4),x);return a}
 const X=angle(sX,cX,1),Y=angle(sY,cY,2),C=angle(cX,neg(sX),1),E=angle(cY,neg(sY),2);
 const F=m(k(-9,1600),m(X,Y)),D=js(k(1),m(F,F).map(neg)),di=recip(D),is2=k(625,529);
 const K=m(m(k(-9,400),is2),m(m(C,E),m(di,di)));
 const Kx=[K[1],K[3],K[4],f(0),f(0),f(0)],Ky=[K[2],K[4],K[5],f(0),f(0),f(0)];
 const L=m(m(is2,di),js(js(m(Kx,Kx),m(Ky,Ky)),m(k(-2),m(F,m(Kx,Ky)))));
 const J=sub(mul(Kx[0],L[2]),mul(Ky[0],L[1]));
 return {point_sin_cos:[[3,5,4,5],[8,17,15,17]],wedge:J.map(String),decimal:Number(J[0])/Number(J[1]),K:K[0].map(String),gScale:'23/25'};
}
console.log(JSON.stringify(invariants(),null,2));
