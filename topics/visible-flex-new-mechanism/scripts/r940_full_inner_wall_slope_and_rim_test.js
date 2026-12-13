// Run under Node without inputs. The accompanying proof gives the error allowances.
"use strict";
// Taylor polynomials through degree 32
function trig(x,k) {
  let a=k?x:1,u=a;
  for(let j=k+2;j<=32;j+=2) {
    a*=(-x*x)/(j*(j-1));u+=a;
  }
  return u
}
function sine(x){return trig(x,1)}
function cosine(x){return trig(x,0)}
function walls(N=120,K=512,h=1.239) {
 const B=2.24,b=1.01,r=B-b,R=B+b,P=1.29,E=1.24,L=2.2,ang=1.95,H=1.30,g=.1,W=2*H+Math.PI*b,V=W-g-h,D=P+E+L;
 const wi=D+ang*r,wo=D+ang*R,oc=wo/N,ic=wi/N,tc=L/N,d=V/K,primitive=[0];
 for(let i=1;i<=K;i++) {
    const f=Math.min(Math.PI,Math.max(0,(g+i*d-H)/b)), A=B+b*cosine(f)
    primitive.push(primitive.at(-1)+d*Math.sqrt(Math.max(0,1-(r/A)**2)))
 }
 function tab(S,i,O) {
   let x=(O?oc:ic)*i,a=Math.min(ang,Math.max(0,(x-P)/S)), f=Math.max(P-x,x-P-S*ang,0);
   let v=100;
   for(let j=0;j<=K;j++) {
     let z=j*d
     v=Math.min(v,Math.sqrt(f*f+z*z)+(O?-primitive[j]:primitive[K-j]));
   }
   return {x,a,n:x-(S-r)*a,v}
 }
 function all(t,S,T) {
   return T.map(p=>{
     const d=Math.min(P+t,p.x),A=Math.min(ang,Math.max(0,(p.x-d)/S)),e=p.x-d-S*A;
     return [d+S*sine(A)+e*cosine(ang),B-S*cosine(A)+e*sine(ang)]
   })
 }
 let I=Array.from({length:N+1},(_,i)=>tab(r,i,false)),O=I.map((_,i)=>tab(R,i,true))
 let stats=[100],where,count=0;
 let price=I.map(i=>O.map(o=>{
   let flat=Math.sqrt((i.n-o.n)**2+V*V)
   if(i.a==o.a)return flat;
   return Math.max(flat,i.v+o.v+r*Math.abs(i.a-o.a)-3*d-.001)
 }))
 for(let k=0;k<=N;k++){
   let i=all(tc*k,r,I),o=all(tc*k,R,O);
   for(let a=0;a<=N;a++)for(let m=0;m<=N;m++){
     let x=i[a][0]-o[m][0],y=i[a][1]-o[m][1],dist=Math.sqrt(x*x+y*y+(g+h)**2);
     let err=price[a][m]-dist
     if(err<stats[0]){stats[0]=err;where=[k,a,m,price[a][m],dist]}
     count++
   }
 }
 if(stats[0]<.215||(wi+wo+L)/N>.171)throw Error("opposite walls")
 console.log([N,count,stats[0],where,(wi+wo+L)/N])
}
function rim() {
 const r=1.23,b=1.01,d=1.239,z=.061
 let nodes=0,leaves=0,depth=0,lowest=100
 function visit(a,A,v,V,k){
   nodes++
   if(k>48)throw Error("rim")
   const val=2*r*d*(a-sine(a))+r*r*(a*a-2+2*cosine(a))
         +2*b*z*(v-sine(v))+b*b*(v*v-2+2*cosine(v))
         -2*r*b*(1-cosine(A))*(1-cosine(V))
   if(val>.00001){lowest=Math.min(lowest,val);leaves++;depth=Math.max(depth,k);return}
   if(A-a>V-v){let m=(a+A)/2;visit(a,m,v,V,k+1);visit(m,A,v,V,k+1)}
   else{let m=(v+V)/2;visit(a,A,v,m,k+1);visit(a,A,m,V,k+1)}
 }
 visit(.44,1.95,.15,Math.PI,0)
 console.log([nodes,leaves,depth,lowest])
}

walls(128,1024,1.239)
rim()
