'use strict';
// The two arguments are disk coordinates U=ay/sqrt(1-y*y), V=y/a/sqrt(1-y*y).
// Every quantity below is normalized by the physical rim radius.
const B=1n<<60n,fl=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b),ce=(a,b)=>-fl(-a,b),lit=(a,b=1)=>[fl(BigInt(a)*B,BigInt(b)),ce(BigInt(a)*B,BigInt(b))],min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b;
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[1],a[1]-b[0]],scale=(a,p,q=1)=>mul(a,lit(p,q));
function mul(a,b){const z=a.flatMap(x=>b.map(y=>x*y));return[fl(z.reduce(min),B),ce(z.reduce(max),B)];}
function inv(a){if(a[0]<=0n)throw Error('nonpositive denominator');return[fl(B*B,a[1]),ce(B*B,a[0])];}
const div=(a,b)=>mul(a,inv(b)),sq=a=>a[0]<0n&&a[1]>0n?[0n,max(mul(a,a)[1],0n)]:mul(a,a),pt=a=>[a,a],zero=lit(0),one=lit(1),two=lit(2),four=lit(4),lt=(a,b)=>a[1]<b[0],ab=a=>[a[1]<0n?-a[1]:max(0n,a[0]),max(-a[0],a[1])];
function irr(n){if(n<0n)throw Error('negative square root');if(n<2n)return n;let t=1n<<BigInt((n.toString(2).length+1)>>1);for(;;){const y=(t+n/t)>>1n;if(y>=t)return t;t=y;}}
const rt=a=>{const p=irr(max(0n,a[0])*B),n=max(0n,a[1])*B,q=irr(n);return[p,q*q===n?q:q+1n];};
const F=(a,b)=>div(add(add(sq(a),mul(a,b)),sq(b)),add(a,b)),curve=(h,d)=>h[1]<=d[1]?pt(d[1]):div(add(sq(pt(h[1])),sq(pt(d[1]))),scale(pt(h[1]),2));
function price(U,V){const diff=sub(U,V);if(diff[1]<lit(6,25)[0])return 0;const P=mul(U,V),w=add(one,P),cu=rt(sub(one,sq(U))),cv=rt(sub(one,sq(V))),z=rt(w),delta=scale(mul(diff,add(U,V)),2,3),d=scale(mul(diff,F(cu,cv)),2,3),dh=scale(add(mul(U,F(z,cu)),mul(V,F(z,cv))),2,3);
 const p0=rt(add(sq(delta),sq(d))),p1=curve(dh,delta),t=pt(min(div(cu,scale(mul(U,w),2))[1],fl(min(p0[1],p1[1])+1n,2n)));if(t[1]<lit(1,5)[0])return 1;
 const X=add(one,scale(mul(sub(V,U),U),2,3)),Y=add(one,scale(mul(diff,V),2,3)),c=sub(one,scale(sq(U),2)),C=ab(c),st=scale(mul(U,cu),2),ny=scale(mul(V,cv),2),nz=sub(one,scale(sq(V),2)),pi=lit(22,7);
 function H(t){const h=pt(max(0n,sub(div(Y,t),ny)[0]));if(lt(four,h))return null;return add(sub(nz,div(d,t)),rt(sub(lit(16),sq(h))));}
 let h=H(t);if(!h||lt(h,zero))return 2;
 const lm=add(sub(pi,two),pt(min(sub(scale(pi,1,2),one)[1],mul(C,sub(inv(st),one))[1]))),D=div(d,t);
 if(lt(h,sub(two,C))&&(lt(h,C)||lt(lm,D)))return 3;
 const tl=scale(t,97,100),hh=H(tl);if(c[1]>=0n||!lt(h,sub(two,c))||!lt(lm,D)||hh&&!lt(hh,add(two,c)))return -1;
 const ug=scale(sub(add(two,st),div(X,tl)),1,2);if(ug[0]<=0n||ug[0]>=B)return -1;const v=pt(ug[0]),bb=rt(sub(one,sq(v)));if(!lt(add(h,c),scale(bb,2)))return -1;
 const remaining=pt(max(0n,sub(sub(h,scale(bb,2)),c)[1])),extra=mul(remaining,sub(inv(v),one));if(lt(add(lm,extra),D))return 4;return -1;}
function certificate(depth=34,minDepth=0){const U=[lit(6,25)[0],lit(94,100)[1]],V=[0n,lit(7,10)[1]],stack=[[U,V,0]],counts=Array(5).fill(0);let boxes=0,maxDepth=0;while(stack.length){const [x,y,n]=stack.pop();boxes++;maxDepth=Math.max(n,maxDepth);const z=price(x,y);if(z>=0&&n>=minDepth){counts[z]++;continue;}if(n>=depth)return{strict:false,boxes,counts,maxDepth,unresolved:[x,y].map(a=>a.map(v=>Number(v)/Number(B)))};const which=x[1]-x[0]>=y[1]-y[0],a=which?x:y,m=(a[0]+a[1])>>1n;for(const t of [[a[0],m],[m,a[1]]])stack.push(which?[t,y,n+1]:[x,t,n+1]);}
 return{strict:true,bits:60,boxes,maxDepth,counts};}
module.exports={certificate};if(require.main===module)console.log(JSON.stringify(certificate()));