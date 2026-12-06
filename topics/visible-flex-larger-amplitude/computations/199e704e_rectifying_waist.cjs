"use strict";
// Fixed point intervals for the complete rectifying strip of a rational Fourier space curve.
function certificate(n,swNumer=14, parameters=[110,-4,10,-1]) {
const P=1n<<84n, floor=(a,b)=>{if(b<=0n)throw Error('denominator');return a>=0n?a/b:-((-a+b-1n)/b);},ceil=(a,b)=>-floor(-a,b),
rat=(n,d=1)=>[floor(BigInt(n)*P,BigInt(d)),ceil(BigInt(n)*P,BigInt(d))],zero=rat(0),one=rat(1),add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b)),
lo=a=>a.reduce((x,y)=>x<y?x:y),hi=a=>a.reduce((x,y)=>x>y?x:y),
mul=(a,b)=>{const c=[a[0]*b[0],a[1]*b[0],a[0]*b[1],a[1]*b[1]];return [floor(lo(c),P),ceil(hi(c),P)];},
sq=a=>{const l=a[0]*a[0],u=a[1]*a[1];return [a[0]<=0n&&a[1]>=0n?0n:floor(l<u?l:u,P),ceil(l>u?l:u,P)];},
inv=a=>{if(a[0]<=0n)throw Error('interval reciprocal');return [floor(P*P,a[1]),ceil(P*P,a[0])];},div=(a,b)=>mul(a,inv(b)),
isqrt=a=>{if(a<0n)throw Error('negative square root');if(a<2n)return a;let x=1n<<BigInt((a.toString(2).length+1)>>1);while(true){let z=(x+a/x)>>1n;if(z>=x)return x;x=z;}},
root=a=>{const u=isqrt(a[1]*P);return [isqrt(a[0]*P),u*u===a[1]*P?u:u+1n];},ab=a=>[a[0]<0n&&a[1]>0n?0n:lo([a[0]<0n?-a[0]:a[0],a[1]<0n?-a[1]:a[1]]),hi([-a[0],a[1]])],
prod=(a,b)=>add(add(mul(a[0],b[0]),mul(a[1],b[1])),mul(a[2],b[2])),norm2=a=>add(add(sq(a[0]),sq(a[1])),sq(a[2])),cross=(a,b)=>[sub(mul(a[1],b[2]),mul(a[2],b[1])),sub(mul(a[2],b[0]),mul(a[0],b[2])),sub(mul(a[0],b[1]),mul(a[1],b[0]))];
const factorial=n=>{let f=1n;for(let j=2;j<=n;j++)f*=BigInt(j);return f;};
const co=Array.from({length:16},(_,j)=>rat(j%2?-1:1,factorial(2*j))),si=Array.from({length:16},(_,j)=>rat(j%2?-1:1,factorial(2*j+1)));
function horner(cs,u){let z=cs.at(-1);for(let j=cs.length-2;j>=0;j--)z=add(cs[j],mul(u,z));return z;}
const atan=(q,terms)=>{let a=zero;for(let j=0;j<terms;j++)a=add(a,rat(j%2?-1:1,BigInt(2*j+1)*BigInt(q)**BigInt(2*j+1)));let b=rat(1,BigInt(2*terms+1)*BigInt(q)**BigInt(2*terms+1));return [a[0]-b[1],a[1]+b[1]];};
const pi=sub(mul(rat(16),atan(5,25)),mul(rat(4),atan(239,9))),eps=[-1n,1n];
function modes(m,i){const l=BigInt(m*i),u=BigInt(m*(i+1)),quad=Math.round(m*(2*i+1)/(4*n)),qq=BigInt(2*n*quad),th=mul(pi,[rat(l-qq,4*n)[0],rat(u-qq,4*n)[1]]);if(ab(th)[1]>rat(1)[1])throw Error('Taylor reduction');const t2=sq(th),S=add(mul(th,horner(si,t2)),eps),C=add(horner(co,t2),eps);
return [C,neg(S),neg(C),S].map((_,j)=>[C,neg(S),neg(C),S][(j+quad)%4]);}
const R=rat(22,25),H=rat(17,50),[b,c,d,e]=parameters.map(x=>rat(x,10000)),half=rat(1,2),zmag=div(H,add(sub(one,d),e)),basis=[[1,R,R,zero],[3,mul(R,mul(half,b)),neg(mul(R,mul(half,b))),zero],[5,mul(R,mul(half,b)),mul(R,mul(half,b)),zero],[7,mul(R,mul(half,c)),neg(mul(R,mul(half,c))),zero],[9,mul(R,mul(half,c)),mul(R,mul(half,c)),zero],[2,zero,zero,zmag],[6,zero,zero,mul(zmag,d)],[10,zero,zero,mul(zmag,e)]];
let mins={},maxs={};const record=(name,v)=>{if(mins[name]===undefined||v[0]<mins[name])mins[name]=v[0];if(maxs[name]===undefined||v[1]>maxs[name])maxs[name]=v[1];};
for(let i=0;i<n;i++){let jets=Array.from({length:5},()=>[zero,zero,zero]);for(const [m,x,y,z] of basis){const cm=modes(m,i);for(let j=0;j<5;j++){const cc=mul(cm[j%4],rat(m**j)),ss=mul(cm[(j+3)%4],rat(m**j));jets[j]=[add(jets[j][0],mul(x,cc)),add(jets[j][1],mul(y,ss)),add(jets[j][2],mul(z,ss))];}}
const [X,v,a,j,d4]=jets,Q=cross(v,a),V=norm2(v),W=norm2(Q),A=prod(Q,j),dA=prod(Q,d4),speed=root(V),ql=root(W),k=div(ql,mul(V,speed)),h=div(A,mul(W,k)),
hp=div(mul(V,add(dA,mul(mul(rat(3),A),sub(div(prod(v,a),V),div(prod(Q,cross(v,j)),W))))),mul(W,ql)),
J=sub(one,mul(rat(swNumer,100),ab(hp))),kk=div(mul(k,add(one,sq(h))),J),sup=div(prod(X,cross(v,Q)),mul(speed,ql));
const T=v.map(x=>div(x,speed)),B=Q.map(x=>div(x,ql)),normal=cross(v,Q).map(x=>div(x,mul(speed,ql))),margin=rat(swNumer,100),xyWedge=(a,b)=>sub(mul(a[0],b[1]),mul(a[1],b[0])),phi=sub(xyWedge(X,T),mul(margin,ab(xyWedge(B,T)))),normalXY=sub(add(mul(X[0],normal[0]),mul(X[1],normal[1])),mul(margin,ab(mul(add(B[2],mul(h,T[2])),normal[2]))));record('angular_winding_numerator',phi);record('cylindrical_jac_numerator',normalXY);
record('speed',speed);record('curvature',k);record('hprime',ab(hp));record('J',J);record('principal_abs',kk);record('support',sup);}
const scale=10n**9n,out={};for(const key of Object.keys(mins))out[key]=[floor(mins[key]*scale,P).toString(),ceil(maxs[key]*scale,P).toString()];return {cells_on_one_eighth:n,width_hundredths:swNumer,parameters,Pbits:84,decimal_denominator:'1000000000',bounds:out};
}
const cells=8192,result=certificate(cells),a=result.bounds;
if(BigInt(a.principal_abs[1])>=3215125000n||BigInt(a.J[0])<=636970000n||BigInt(a.support[0])<=699950000n||BigInt(a.angular_winding_numerator[0])<=0n||BigInt(a.cylindrical_jac_numerator[0])<=0n)throw Error('A required whole-strip interval gate did not pass');
console.log(JSON.stringify(result));
