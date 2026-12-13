'use strict';
// No dependencies. Work at the discontinuous block limit.
// All variables are intervals of integers in units of 10^(-46).
const S=10n**46n,D=32;
const I=n=>Array.isArray(n)?n:[BigInt(n)*S,BigInt(n)*S],Z=I(0);
const abs=n=>n<0n?-n:n;
function floor(x,d){if(d<0n)return floor(-x,-d);return x/d-(x%d<0n?1n:0n)}
function plus(a,b){a=I(a);b=I(b);return [a[0]+b[0],a[1]+b[1]]}
function neg(a){a=I(a);return [-a[1],-a[0]]}
function sub(a,b){return plus(a,neg(b))}
function prod(a,b){
 let [x,y]=a,[u,v]=b;
 if(x>=0n)return u>=0n?[x*u,y*v]:v<=0n?[y*u,x*v]:[y*u,y*v];
 if(y<=0n)return u>=0n?[x*v,y*u]:v<=0n?[y*v,x*u]:[x*v,x*u];
 if(u>=0n)return [x*v,y*v];
 if(v<=0n)return [y*u,x*u];
 let lo=x*v,hi=x*u,b1=y*u,b2=y*v;return [lo<b1?lo:b1,hi>b2?hi:b2]
}
function round([x,y]){return [floor(x,S),-floor(-y,S)]}
function mul(a,b,...t){let r=round(prod(I(a),I(b)));for(let v of t)r=round(prod(r,I(v)));return r}
function div(a,b){
 let [x,y]=I(b);if(x<=0n&&y>=0n)throw Error("zero denominator");
 return mul(a,[floor(S*S,y),-floor(-S*S,x)])
}
function root(x){
 function r(v){if(v<0n)throw Error("negative");if(!v)return v;let a=v,b;while((b=(a+v/a)>>1n)<a)a=b;return a}
 return [r(S*x[0]),r(S*x[1])+1n]
}
function upper(a){a=I(a);return -a[0]>a[1]?-a[0]:a[1]}
function sym(a){let t=upper(a);return [-t,t]}
function series(){return Array(D+1).fill(Z)}
function add(a,b){return a.map((v,j)=>plus(v,b[j]))}
function scale(a,t){return a.map(v=>mul(v,t))}
function total(a){return a.reduce(plus,Z)}
function conv(a,b,shift=0){
 // On a finite step entry D is a symmetric upper bound for the
 // remainder after division by t^D. shift=1 is only for a finite
 // polynomial in y^2 on the pole, with no truncation error.
 let z=series(),tail=0n,partial=0n;
 for(let j=0;j<=D;j++){
   let p=0n,q=0n;
   for(let i=0;i<=j;i++){
     let u=a[i],v=b[j-i];if(u===Z||v===Z)continue;
     let [l,h]=prod(u,v);p+=l;q+=h
   }
   if(j>=shift&&j<D)z[j-shift]=round([p,q]);
   if(!shift){partial+=upper(b[D-j]);tail+=upper(a[j])*partial}
 }
 z[D]=sym(round([0n,tail]));
 if(shift){
   let m=0,n=0;for(let j=0;j<=D;j++){if(upper(a[j]))m=j;if(upper(b[j]))n=j}
   if(m+n>=D)throw Error("pole degree")
 }
 return z
}
function ode(j,L,r,u0,v0,a=series(),b=series()){
 // derivatives j*h*v + h*a and j*h*L*u + h*b
 const x=series(),y=series(),J=mul(j,r),K=mul(J,L);
 x[0]=I(u0);y[0]=I(v0);
 for(let l=1;l<=D;l++){
   x[l]=div(plus(mul(J,y[l-1]),mul(r,a[l-1])),l);
   y[l]=div(plus(mul(K,x[l-1]),mul(r,b[l-1])),l);
 }
 let m=div(sym(J),D),n=div(sym(K),D),den=sub(1,mul(m,n));
 if(den[0]<=0n)throw Error("step");
 let p=plus(sym(x[D]),sym(div(mul(r,a[D]),D+1))),q=plus(sym(y[D]),sym(div(mul(r,b[D]),D+1)));
 x[D]=div(plus(p,mul(m,q)),den);y[D]=div(plus(q,mul(n,p)),den);
 return [x,y]
}
function run(t,b,N,detail=false){
 const cells=[[div(-3,2),div(215,1000),2],[div(185,100),div(63,100),4],[-1,t,6]];
 let finite=[],blocks=[],F=I(1),P=Z,z=Z,w=I(1),v=Z;
 function forward(x,y,c,s,L){
   return [plus(mul(x,c),mul(y,div(s,L))),plus(mul(y,c),mul(x,s))]
 }
 for(let [a,d,k] of cells){
   let l=mul(a,b);let dir=l[0]>0n?1:-1;l=mul(l,dir);
   let L=mul(dir,l,l),r=div(d,mul(l,k));
   for(let i=0;i<k;i++){
     let [f,p]=ode(1,L,r,F,P),[c,s]=ode(1,L,r,1,0);
     let h={L,r,g:conv(p,p),fp:conv(f,p),basis:[],data:[]};
     h.g[0]=plus(h.g[0],1);
     let f1=total(f),p1=total(p);
     z=plus(z,div(total(s),mul(L,F,f1)));
     F=f1;P=p1;
     for(let j=1;j<=(detail?6:Math.ceil(N/2));j++){
       let [a,b]=ode(2*j,L,r,1,0);h.basis[j]=[a,b,total(a),total(b)];
     }
     [w,v]=forward(w,v,...h.basis[1].slice(2),L);
     finite.push(h);
     if(i===k-1)blocks.push([F,P,z])
   }
 }
 let q=div(neg(v),w),Q=mul(q,q);
 if(q[0]<=0n)throw Error("end");
 let a=div(plus(F,div(P,q)),2),c=div(sub(F,div(P,q)),2);
 let tail={L:Q,fp:series(),g:series(),data:[],end:true};
 tail.g[0]=mul(Q,a,a);tail.g[1]=sub(1,mul(2,Q,a,c));tail.g[2]=mul(Q,c,c);
 tail.fp[0]=mul(q,a,a);tail.fp[2]=mul(-1,q,c,c);
 function source(h,d,k){
  let H=series(),qH=series(),r=h.end?1:0;
  for(let e=1;e<d;e++)for(let i=-e;i<=e;i+=2){
    let j=k-i,f=d-e;if(Math.abs(j)>f)continue;
    let x=h.data[e][Math.abs(i)],y=h.data[f][Math.abs(j)];
    H=add(H,scale(conv(x.U,y.U),h.L));
    if(i&&j)H=add(H,scale(conv(x.V,y.V),-Math.sign(i*j)));
    if(f>1)qH=add(qH,conv(x.U,y.H))
  }
  if(d>2)H=add(H,scale(conv(h.g,qH,r),-1));
  if(h.end&&(upper(H[0])||upper(H[1])))throw Error("source degree");
  return {H,A:scale(conv(h.fp,H,r),-1),B:scale(conv(h.g,H,r),-2*k)}
 }
 let J=Z,C=Z,M=Z;
 for(let d=1;d<=N;d++){
   for(let h of [...finite,tail])h.data[d]=[];
   for(let k=d%2;k<=Math.min(d,N+1-d);k+=2){
     let x=d===1?div(-1,2):Z,y=Z,l=2*k,m=I(1),n=Z;
     for(let h of finite){
       let {H,A,B}=source(h,d,k),[U,V]=ode(l,h.L,h.r,x,y,A,B);
       h.data[d][k]={U,V,H};x=total(U);y=total(V);
       if(k>1)[m,n]=forward(m,n,...h.basis[k].slice(2),h.L)
     }
     let {H,A,B}=source(tail,d,k),U=series(),V=series();
     for(let j=1;j<D;j++){
       let w=div(neg(plus(B[j],mul(q,A[j]))),mul(q,2*j+l));
       let zz=sub(mul(q,A[j]),B[j]);
       if(j===k&&(zz[0]>0n||zz[1]<0n))throw Error("log term");
       let v=j===k?Z:div(zz,mul(q,2*j-l));
       U[j]=div(sub(w,v),mul(2,q));V[j]=div(plus(w,v),2);
     }
     let delta=sub(plus(y,mul(q,x)),plus(total(V),mul(q,total(U))));
     let s=k>1?div(neg(delta),plus(n,mul(q,m))):Z;
     let inc=sub(plus(x,mul(m,s)),total(U));
     if(k>0){U[k]=plus(U[k],inc);V[k]=sub(V[k],mul(q,inc))}
     tail.data[d][k]={U,V,H};
     if(k>1){
       let X=s,Y=Z;
       for(let h of finite){
         let z=h.data[d][k],[A,B,c,dd]=h.basis[k];
         z.U=add(z.U,add(scale(A,X),scale(B,div(Y,h.L))));
         z.V=add(z.V,add(scale(A,Y),scale(B,X)));
         [X,Y]=forward(X,Y,c,dd,h.L)
       }
     }
     if(d===2&&k===2)C=sub(1,mul(2,s));
     if(d===3&&k===1)M=delta;
     if(d===N&&k===1)J=delta;
   }
 }
 const out={q,b,C,M,J};
 if(detail){
  let top=plus(z,div(1,mul(F,plus(P,mul(q,F)))));
  Object.assign(out,{top,phi:w});
  blocks.forEach(([f,p,z],i)=>{out['f'+i]=f;out['p'+i]=p;out['z'+i]=z});
  for(let j=2;j<=6;j++){
   let a=I(1),c=Z;
   for(let h of finite)[a,c]=forward(a,c,...h.basis[j].slice(2),h.L);
   out['d'+(2*j)]=plus(c,mul(q,a))
  }
 }
 return out
}
function solve(t,details=false){
 const A=run(t,1,3).M,B=mul(8,run(t,div(1,2),3).M);
 let b=root(sub(1,div(mul(3,A),mul(4,sub(A,B)))));
 if(!details)return {...run(t,b,5),A,B};
 let g=run(t,1,3,true),out={b,A,B,phi:g.phi,q:mul(b,g.q),C:mul(b,b,g.C),top:div(g.top,b)};
 for(let j=0;j<3;j++){
   out['f'+j]=g['f'+j];out['p'+j]=mul(b,g['p'+j]);out['z'+j]=div(g['z'+j],b)
 }
 for(let j=2;j<=6;j++)out['d'+(2*j)]=mul(b,g['d'+(2*j)]);
 return out
}
function write(v){
 let w=abs(v).toString().padStart(16,'0');
 return (v<0n?'-':'')+w.slice(0,-15)+'.'+w.slice(-15);
}
function show(results){
 for(let [key,[a,b]] of Object.entries(results))console.log(key,write(floor(a,10n**31n)),write(-floor(-b,10n**31n)))
}
const t0=div(8955665818,10000000000),t1=div(8955665820,10000000000);
show(solve([t0[0],t1[1]],true));show(solve(t0));show(solve(t1));
