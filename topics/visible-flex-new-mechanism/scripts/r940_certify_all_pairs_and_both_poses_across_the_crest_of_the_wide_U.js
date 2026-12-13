"use strict";
// All ordered source and target poses. Coordinates and directed bounds in the
// accompanying proof. No external dependencies. Use node on this file.
const a=2.04,b=1.005,H=3.65,e=.04,W=2.49,Z=.30;
const pi=3.14159265358979323846,r=a-b,R=a+b;
const Si=2*H+pi*r, So=2*H+pi*R, Sm=2*H+pi*a, D=b*pi/2,
      V=W-Z,U=V+D,P=Si+So+4*D;
const min=Math.min,max=Math.max,abs=Math.abs,sqrt=x=>{const t=Math.sqrt(x);if(!(t>=0&&abs(t*t-x)<1e-10))throw Error('square root');return t};
const norm=(x,y)=>sqrt(x*x+y*y);
const gap=(l,u,m,v)=>max(0,l-v,m-u);
const ang=t=>min(pi,max(0,t));
const offs=[0,So,So+2*D,So+2*D+Si],len=[So,2*D,Si,2*D];
function sin(x){
 let t=1;
 for(let j=32;j>=2;j-=2)t=1-t*x*x/(j*(j+1));
 return x*t
}
const cos=x=>sin(.5*pi-x);
function dest(tag,l,u,m,M) {
 if(tag===0||tag===2) {
   const k=tag===0?R:r,
         t=(tag===0?l:Si-u)-M,T=(tag===0?u:Si-l)-m,
         Y=v=>max(0,-v,v-pi*k)-k*sin(ang(v/k));
   const y=Y(t),y1=Y(T);
   return [-k*cos(ang(t/k)),-k*cos(ang(T/k)),t<=pi*k/2&&T>=pi*k/2?-k:min(y,y1),max(y,y1)];
 }
 const x=tag===1?a:-a,y=tag===1?2*H-M:m,Y=tag===1?2*H-m:M;
 const dl=sin(l/b),du=sin(u/b);
 return [x+b*cos(u/b),x+b*cos(l/b),y+b*min(dl,du),Y+b*(l<=D&&u>=D?1:max(dl,du))];
}
function source(tag,l,u,h,g) {
 if(tag===0) {
   const v=ang((l-g)/R),w=ang((u-h)/R),p=ang((l-h)/R),q=ang((u-g)/R);
   return {v,w,x:l-2*b*p,X:u-2*b*q,y:l-b*p,Y:u-b*q,bias:0}
 }
 if(tag===2)return {v:2*pi,w:2*pi,x:Si-u,X:Si-l,bias:0};
 const c=tag===1?pi:2*pi,z=tag===1?Si:0;
 return {v:c+l/b,w:c+u/b,x:z,X:z,bias:min(l,2*D-u)}
}
let visits=0,leaves=0,noncrest=0,crest=0,depth=0,lowest=1e9;
const strip=Array.from({length:64},(_,i)=>[b*(1-cos((i+1)*pi/128)),2*V+2*b*i*pi/128]);
const reg=(q,h)=>q+b*ang((q-h)/r);
function check(i,j,l,u,v,w,h,g,k,K,d=0){
 visits++;
 depth=max(d,depth);
 if(i===j) {
   if(w<l-1e-7)return;
   u=min(u,w);v=max(l,v)
 }
 const A=dest(i,l,u,k,K),B=dest(j,v,w,k,K);
 const dx=max(A[1]-B[0],B[1]-A[0]),dy=max(A[3]-B[2],B[3]-A[2]),
       chord=sqrt(dx*dx+dy*dy+4*Z*Z);
 const I=source(i,l,u,h,g),J=source(j,v,w,h,g);
 const sx=offs[j]-offs[i]+v-u,sy=P-offs[j]+offs[i]+l-w;
 const b1=J.w-I.v,b2=3*pi-J.v+I.w;
 let t=1e9;
 for(const [c,z] of strip){
    noncrest++;
    const L=max(0,min(sx-b1*c,sy-b2*c));
    t=min(t,norm(L,z));
    if(t<chord+.035)break;
 }
 if(t>chord+.035) {
    let vmin=norm(2*U,gap(I.x,I.X,J.x,J.X));
    if(vmin<=chord+.035&&i===0) {
      const N=192;
      vmin=1e9;
      for(let q=0;q<N;q++){
        crest++;
        let x=Si*q/N,y=Si*(q+1)/N;
        const f=min(gap(I.y,I.Y,reg(x,g),reg(y,h)),I.y+x,Sm-I.Y+Si-y);
        const s=gap(J.x,J.X,x,y);
        const L=norm(U,f)+min(norm(U,s+J.bias),V+norm(D,s));
        vmin=min(vmin,L);
        if(vmin<=chord+.035)break
      }
    }
    t=min(t,vmin);
 }
 if(t>chord+.035) {leaves++; lowest=min(lowest,t-chord);return}
 if(d===48)throw Error(JSON.stringify([i,j,l,u,v,w,h,g,k,K,d,t,chord]));
 const L=max(u-l,w-v,g-h,K-k);
 const q=d+1;
 if(L===u-l){
    const m=(u+l)/2;
    check(i,j,l,m,v,w,h,g,k,K,q);check(i,j,m,u,v,w,h,g,k,K,q)
 }else if(L===w-v){
    const m=(v+w)/2;
    check(i,j,l,u,v,m,h,g,k,K,q);check(i,j,l,u,m,w,h,g,k,K,q)
 }else if(L===g-h){
    const m=(h+g)/2;
    check(i,j,l,u,v,w,h,m,k,K,q);check(i,j,l,u,v,w,m,g,k,K,q)
 }else{
    const m=(k+K)/2;
    check(i,j,l,u,v,w,h,g,k,m,q);check(i,j,l,u,v,w,h,g,m,K,q)
 }
}
for(let i=0;i<4;i++)for(let j=i;j<4;j++){
 check(i,j,0,len[i],0,len[j],e,H,e,H);
 console.log({i,j,visits,leaves,noncrest,crest,depth,lowest});
}