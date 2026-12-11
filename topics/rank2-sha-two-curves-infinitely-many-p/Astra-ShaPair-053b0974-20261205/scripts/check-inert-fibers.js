"use strict";
// F_p[i] encoded by a+p*b for a+ib, each component in [0,p).
function check(d,p) {
 const N=4*d, n=d+1, I=p;
 function need(b){if(!b)throw Error("check failed");}
 need(p===9619);
 for(let j=2;j*j<=p;j++)need(p%j!==0);
 function mod(t){t%=p;return t<0?t+p:t;}
 const inv=new Int32Array(p),root=new Int32Array(p).fill(-1);
 inv[1]=1;
 for(let a=2;a<p;a++) inv[a]=p-mod(Math.floor(p/a)*inv[p%a]);
 for(let a=p-1;a>=0;a--)root[mod(a*a)]=a;
 const re=x=>x%p, im=x=>Math.floor(x/p);
 const elt=(a,b)=>mod(a)+p*mod(b);
 const add=(x,y)=>elt(re(x)+re(y),im(x)+im(y));
 const sub=(x,y)=>elt(re(x)-re(y),im(x)-im(y));
 const mul=(x,y)=>elt(re(x)*re(y)-im(x)*im(y),re(x)*im(y)+im(x)*re(y));
 const sq=x=>mul(x,x);
 function div(x,y){
   need(y!==0);
   const a=re(y),b=im(y),t=inv[mod(a*a+b*b)];
   return mul(x,elt(a*t,-b*t));
 }
 function pow(x,k){let z=1;for(;k;k>>=1){if(k&1)z=mul(z,x);x=sq(x);}return z;}
 const ip=P=>P&&[sub(0,P[0]),mul(I,P[1])];
 function plus(P,Q){
   if(!P)return Q;
   if(!Q)return P;
   let [x,y]=P,[u,v]=Q;
   if(x===u && add(y,v)===0)return null;
   let t=x===u?div(sub(mul(3,sq(x)),1),add(y,y)):div(sub(y,v),sub(x,u));
   let X=sub(sub(sq(t),u),x);
   return [X,sub(mul(t,sub(x,X)),y)];
 }
 function times(k,P){
   if(k<0)return P&&times(-k,[P[0],sub(0,P[1])]);
   let Z=null;
   for(;k;k>>=1){if(k&1)Z=plus(Z,P);P=plus(P,P);}
   return Z;
 }
 const cm=(a,b,P)=>plus(times(a,P),times(b,ip(P)));
 function pt(x){let y=root[mod(x*mod(x*x)-x)];return y<0?null:[x,y];}
 function gen(a,b){
   const h=a*a+b*b;
   for(let x=2;x<p;x++){
     const T=cm(a,-b,times((p+1)/h,pt(x)));
     if(T){need(!cm(a,b,T));return T;}
   }
   throw Error("kernel");
 }
 const basis=Array(n);
 function insert(r) {
   for(let j=0;j<n;j++) if(r[j]) {
     let c=r[j],b=basis[j];
     if(!b){
       let u=inv[c];
       for(let k=j;k<n;k++)r[k]=mod(r[k]*u);
       basis[j]=r;return;
     }
     for(let k=j;k<n;k++)r[k]=mod(r[k]-c*b[k]);
   }
 }
 let ranks=[];
 for(const [a,b] of [[-1,2],d===137?[-1,6]:[3,2]]){
   const h=a*a+b*b,ar=elt(a,b),br=elt(a,-b);
   const T=gen(a,b),S=gen(a,-b);
   const Ts=Array.from({length:h},(_,j)=>times(j,T));
   const roots=V=>Array.from({length:(h-1)/2},(_,j)=>times(j+1,V)[0]);
   const g=(rs,x)=>rs.reduce((v,t)=>mul(v,sub(x,t)),1);
   let gs=roots(T),gb=roots(S),e=1;
   for(let j=0;j<(h-1)/2;j++)e=e*d%h;
   need(e===1||e===h-1);
   const coeff=div(mod(e===1?-h:h),br);
   let count=0;
   for(let x=2;x<p && count<n+12;x++){
     const P=pt(x);
     if(!P)continue;
     let A=cm(a,b,P);
     if(!A)continue;
     let z=sq(A[0]),v=coeff,r=new Float64Array(n);
     for(let j=0;j<n;j++){r[j]=v;v=mul(v,z);}
     let good=true;
     for(const U of Ts){
       let Y=plus(P,U),W=cm(a,-b,Y);
       if(!W){good=false;break;}
       let ga=g(gs,Y[0]),gc=g(gb,Y[0]);
       if(!ga||!gc){good=false;break;}
       z=sq(W[0]);v=pow(div(mul(br,gc),mul(ar,ga)),N);
       for(let j=0;j<n;j++){r[j]=add(r[j],v);v=mul(v,z);}
     }
     if(good){insert(r.map(re));insert(r.map(im));count++;}
   }
   need(count===n+12);
   ranks.push(basis.filter(Boolean).length);
 }
 need(ranks[1]===d && !basis[d-1]);
 const c=new Int32Array(n);c[d-1]=1;
 for(let j=d;j>=0;j--)if(basis[j]){
   for(let k=j+1;k<n;k++)c[j]=mod(c[j]-basis[j][k]*c[k]);
 }
 const val=(a,z)=>a.reduceRight((u,t)=>mod(u*z+t),0);
 const deriv=a=>a.slice(1).map((u,j)=>mod(u*(j+1)));
 need(c[d]===0 && c[0]===0 && c[1]===1 && !val(c,1) && !val(deriv(c),1));
 need(val(deriv(deriv(c)),1)===mod((d===137?1:-1)*pow(2,d-3)));
 let all=[];
 for(let x=0;x<p;x++){
    let z=mod(x*x);
    if(val(c,z))continue;
    all.push(x);

 }
 need(all.join(",")==="0,1,9618");
 return [d,p,...ranks,all];
}
console.log(JSON.stringify([check(137,9619),check(219,9619)]));
