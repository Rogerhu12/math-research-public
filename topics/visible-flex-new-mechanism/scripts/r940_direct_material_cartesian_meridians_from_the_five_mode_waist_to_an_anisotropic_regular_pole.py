from pathlib import Path
import sys,subprocess,hashlib,time,concurrent.futures,json
search=r"""'use strict';
const S=10n**229n,D=155,Z=0n;
function I(x){return typeof x==='number'?BigInt(x)*S:x}
function plus(x,y){return I(x)+I(y)}
function neg(x){return -I(x)}
function sub(x,y){return I(x)-I(y)}
function mul(x,y,...others){let z=I(x)*I(y)/S;for(let t of others)z=z*I(t)/S;return z}
function div(x,y){return I(x)*S/I(y)}
function root(x){let v=x*S,w=v;for(;;){let z=(w+v/w)/2n;if(z>=w)return w;w=z}}
function series(){return Array(D+1).fill(Z)}
function total(x){let u=0n;for(let a of x)u+=a;return u}
function scale(a,t){return a.map(v=>mul(v,t))}
function add(a,b){return a.map((v,j)=>v+b[j])}
function conv(a,b,shift=0){
 let x=series();
 let k=D,l=D;while(k>0&&!a[k])k--;while(l>0&&!b[l])l--;
 for(let j=shift;j<=Math.min(D,k+l);j++){
   let v=0n;
   for(let i=Math.max(0,j-l);i<=Math.min(j,k);i++)v+=a[i]*b[j-i];
   x[j-shift]=v/S
 }
 return x
}
function ode(j,L,r,u0,v0,a=series(),b=series()){
 // derivatives j*h*v + h*a and j*h*L*u + h*b
 const x=series(),y=series(),J=mul(j,r),K=mul(J,L);
 x[0]=I(u0);y[0]=I(v0);
 for(let l=1;l<=D;l++){
   x[l]=div(plus(mul(J,y[l-1]),mul(r,a[l-1])),l);
   y[l]=div(plus(mul(K,x[l-1]),mul(r,b[l-1])),l);
 }
return [x,y]}
function run(t,b,N,detail=false){
 const cells=[
   [div(-136355964628151,100000000000000),t[3],1],
   [div(-170233713071902,100000000000000),div(11030489946282,100000000000000),1],
   [div(176504788815168,100000000000000),div(14598422966035,100000000000000),1],
   [div(200224047438027,100000000000000),div(14786515226489,100000000000000),1],
   [div(182241217525889,100000000000000),div(16846945339751,100000000000000),1],
   [div(173936842664445,100000000000000),div(15849182612424,100000000000000),1],
   [div(-119991118727256,100000000000000),div(14500981199355,100000000000000),1],
   [div(-149855769274882,100000000000000),t[4],1],
   [t[0],div(15191900770549,100000000000000),1],
   [div(-128503231814091,100000000000000),div(13819811714981,100000000000000),1],
   [t[1],div(15119276419990,100000000000000),1],
   [div(-95892030748755,100000000000000),t[2],1]];
 let finite=[],blocks=[],F=I(1),P=Z,z=Z,w=I(1),v=Z;
 function forward(x,y,c,s,L){
   return [plus(mul(x,c),mul(y,div(s,L))),plus(mul(y,c),mul(x,s))]
 }
 for(let [a,d,k] of cells){
   let l=mul(a,b);let dir=l>0n?1:-1;l=mul(l,dir);
   let L=mul(dir,l,l),r=div(d,mul(l,k));
   for(let i=0;i<k;i++){
     let [f,p]=ode(1,L,r,F,P),[c,s]=ode(1,L,r,1,0);
     let h={L,r,g:conv(p,p),fp:conv(f,p),basis:[],data:[]};
     h.g[0]=plus(h.g[0],1);
     let f1=total(f),p1=total(p);
     z=plus(z,div(total(s),mul(L,F,f1)));
     F=f1;P=p1;
     for(let j=1;j<=(detail?14:Math.ceil(N/2));j++){
       let [a,b]=ode(2*j,L,r,1,0);h.basis[j]=[a,b,total(a),total(b)];
     }
     [w,v]=forward(w,v,...h.basis[1].slice(2),L);
     finite.push(h);
     if(i===k-1)blocks.push([F,P,z])
   }
 }
 let q=div(neg(v),w),Q=mul(q,q);
 if(q<=0n)throw Error("end");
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

  return {H,A:scale(conv(h.fp,H,r),-1),B:scale(conv(h.g,H,r),-2*k)}
 }
 let J=Z,C=Z,M=Z,Higher={};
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
     if(k===1&&d>=5)Higher['r'+d]=delta;
   }
 }
 const out={q,b,C,M,...Higher};
 if(detail){
  let top=plus(z,div(1,mul(F,plus(P,mul(q,F)))));
  Object.assign(out,{top,phi:w});cells.forEach(([a,t],i)=>{out["l"+i]=mul(a,b);out["t"+i]=I(t)});
  blocks.forEach(([f,p,z],i)=>{out['f'+i]=f;out['p'+i]=p;out['z'+i]=z});
  for(let j=2;j<=14;j++){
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
 return {...run(t,b,13,details),A,B}
}
function read(s){return BigInt(s.replace('.',''))*(S/(10n**BigInt(s.split('.')[1].length)))}
function val(x){let a=solve(x);return [a.r5,a.r7,a.r9,a.r11,a.r13]}

function inverse(v){
 let z=v.map((a,i)=>a.concat(v.map((_,j)=>i===j?S:0n))),n=v.length;
 const abs=x=>x<0n?-x:x;
 for(let j=0;j<n;j++){
  let p=j;
  for(let i=j+1;i<n;i++)if(abs(z[p][j])<abs(z[i][j]))p=i;
  [z[p],z[j]]=[z[j],z[p]];
  let d=z[j][j];z[j]=z[j].map(v=>v*S/d);
  for(let i=0;i<n;i++)if(i!==j)z[i]=z[i].map((v,k)=>v-z[j][k]*z[i][j]/S)
 }
 return v.map((a,i)=>v.map((b,j)=>z[j][i+n]))
}
function refine(){
 let x=["-0.78382005909698","-0.62736405590012","0.09476186556478","0.11393584229368","0.14274159290346"].map(read);
 let C;
 for(let it=0;it<13;it++){
   let v=val(x);
   let error=Math.max(...v.map(j=>Math.abs(Number(j)/Number(S))));
   console.error('RESIDUAL '+JSON.stringify({it,error}));
   if(error<1.e-133&&C)return {x:x.map(String),C:C.map(r=>r.map(String)),v:v.map(String)}
   if(it===0||it===3||it===6||it===9){
     let h=S/(10n**(it===0?16n:it===3?58n:99n));
     let A=x.map((_,i)=>{
       let w=val(x.map((z,j)=>i===j?z+h:z));
       return w.map((z,j)=>(z-v[j])*S/h)
     });
     C=inverse(A)
   }
   x=x.map((y,i)=>y-total(v.map((z,j)=>z*C[i][j]))/S)
 }
 throw Error('refine')
}
console.log(JSON.stringify(refine()));
"""
bound=r"""'use strict';
// No dependencies. Work at the discontinuous block limit.
// All variables are intervals of integers in units of 10^(-283).
const S=10n**283n,D=158;
const core_I=n=>Array.isArray(n)?n:[BigInt(n)*S,BigInt(n)*S],core_Z=core_I(0);
const abs=n=>n<0n?-n:n;
function floor(x,d){if(d<0n)return floor(-x,-d);return x/d-(x%d<0n?1n:0n)}
function core_plus(a,b){a=core_I(a);b=core_I(b);return [a[0]+b[0],a[1]+b[1]]}
function core_neg(a){a=core_I(a);return [-a[1],-a[0]]}
function core_sub(a,b){return core_plus(a,core_neg(b))}
function core_prod(a,b){
 let [x,y]=a,[u,v]=b;
 if(x>=0n)return u>=0n?[x*u,y*v]:v<=0n?[y*u,x*v]:[y*u,y*v];
 if(y<=0n)return u>=0n?[x*v,y*u]:v<=0n?[y*v,x*u]:[x*v,x*u];
 if(u>=0n)return [x*v,y*v];
 if(v<=0n)return [y*u,x*u];
 let lo=x*v,hi=x*u,b1=y*u,b2=y*v;return [lo<b1?lo:b1,hi>b2?hi:b2]
}
function core_round([x,y]){return [floor(x,S),-floor(-y,S)]}
function core_mul(a,b,...t){let r=core_round(core_prod(core_I(a),core_I(b)));for(let v of t)r=core_round(core_prod(r,core_I(v)));return r}
function core_div(a,b){
 let [x,y]=core_I(b);if(x<=0n&&y>=0n)throw Error("zero denominator");
 return core_mul(a,[floor(S*S,y),-floor(-S*S,x)])
}
function core_root(x){
 function r(v){if(v<0n)throw Error("negative");if(!v)return v;let a=v,b;while((b=(a+v/a)>>1n)<a)a=b;return a}
 return [r(S*x[0]),r(S*x[1])+1n]
}
function core_upper(a){a=core_I(a);return -a[0]>a[1]?-a[0]:a[1]}
function core_sym(a){let t=core_upper(a);return [-t,t]}

// A two-entry jet carries a value interval and one partial derivative.
// Unrounded products in convolution have the same layout.

const I=n=>Array.isArray(n)?n:[core_I(n),core_Z], Z=I(0);
function plus(a,b){a=I(a);b=I(b);return [core_plus(a[0],b[0]),core_plus(a[1],b[1])]}
function neg(a){a=I(a);return [core_neg(a[0]),core_neg(a[1])]}
function sub(a,b){return plus(a,neg(b))}
function prod(a,b){return [core_prod(a[0],b[0]),core_plus(core_prod(a[0],b[1]),core_prod(a[1],b[0]))]}
function round(a){return [core_round(a[0]),core_round(a[1])]}
function mul(a,b,...t){let r=round(prod(I(a),I(b)));for(let v of t)r=round(prod(r,I(v)));return r}
function div(a,b){
 a=I(a);b=I(b);let z=core_div(a[0],b[0]);
 return [z,core_div(core_sub(a[1],core_mul(z,b[1])),b[0])]
}
function root(a){
 let w=core_root(a[0]);return [w,core_div(a[1],core_mul(2,w))]
}
function sym(a){a=I(a);return a.map(core_sym)}
function nz(a){return core_upper(a[0])||core_upper(a[1])}
function series(){return Array(D+1).fill(Z)}
function add(a,b){return a.map((v,j)=>plus(v,b[j]))}
function scale(a,t){return a.map(v=>mul(v,t))}
function total(a){return a.reduce(plus,Z)}

function conv(a,b,shift=0){
 let z=series(),tail=Z,partial=Z;
 let A=D,B=D;while(A>0&&!nz(a[A]))A--;while(B>0&&!nz(b[B]))B--;
 if(shift&&A+B>=D)throw Error("pole degree");
 for(let j=0;j<=D;j++){
   if(j>=shift&&j<D){
    let p=Z;
    for(let i=Math.max(0,j-B);i<=Math.min(j,A);i++){
      let u=a[i],v=b[j-i];if(u===Z||v===Z)continue;
      p=plus(p,prod(u,v))
    }
    z[j-shift]=round(p)
   }
   if(!shift){partial=plus(partial,sym(b[D-j]));tail=plus(tail,prod(sym(a[j]),partial))}
 }
 z[D]=sym(round(tail));return z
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
 if(den[0][0]<=0n)throw Error("step");
 let p=plus(sym(x[D]),sym(div(mul(r,a[D]),D+1))),q=plus(sym(y[D]),sym(div(mul(r,b[D]),D+1)));
 x[D]=div(plus(p,mul(m,q)),den);y[D]=div(plus(q,mul(n,p)),den);
 return [x,y]
}
function run(t,b,N,detail=false){
 const cells=[
   [div(-136355964628151,100000000000000),t[3],1],
   [div(-170233713071902,100000000000000),div(11030489946282,100000000000000),1],
   [div(176504788815168,100000000000000),div(14598422966035,100000000000000),1],
   [div(200224047438027,100000000000000),div(14786515226489,100000000000000),1],
   [div(182241217525889,100000000000000),div(16846945339751,100000000000000),1],
   [div(173936842664445,100000000000000),div(15849182612424,100000000000000),1],
   [div(-119991118727256,100000000000000),div(14500981199355,100000000000000),1],
   [div(-149855769274882,100000000000000),t[4],1],
   [t[0],div(15191900770549,100000000000000),1],
   [div(-128503231814091,100000000000000),div(13819811714981,100000000000000),1],
   [t[1],div(15119276419990,100000000000000),1],
   [div(-95892030748755,100000000000000),t[2],1]];
 let finite=[],blocks=[],F=I(1),P=Z,z=Z,w=I(1),v=Z;
 function forward(x,y,c,s,L){
   return [plus(mul(x,c),mul(y,div(s,L))),plus(mul(y,c),mul(x,s))]
 }
 for(let [a,d,k] of cells){
   let l=mul(a,b);let dir=l[0][0]>0n?1:-1;l=mul(l,dir);
   let L=mul(dir,l,l),r=div(d,mul(l,k));
   for(let i=0;i<k;i++){
     let [f,p]=ode(1,L,r,F,P),[c,s]=ode(1,L,r,1,0);
     let h={L,r,g:conv(p,p),fp:conv(f,p),basis:[],data:[]};
     h.g[0]=plus(h.g[0],1);
     let f1=total(f),p1=total(p);
     z=plus(z,div(total(s),mul(L,F,f1)));
     F=f1;P=p1;
     for(let j=1;j<=(detail?14:Math.ceil(N/2));j++){
       let [a,b]=ode(2*j,L,r,1,0);h.basis[j]=[a,b,total(a),total(b)];
     }
     [w,v]=forward(w,v,...h.basis[1].slice(2),L);
     finite.push(h);
     if(i===k-1)blocks.push([F,P,z])
   }
 }
 let q=div(neg(v),w),Q=mul(q,q);
 if(q[0][0]<=0n)throw Error("end");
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
  if(h.end&&(nz(H[0])||nz(H[1])))throw Error("source degree");
  return {H,A:scale(conv(h.fp,H,r),-1),B:scale(conv(h.g,H,r),-2*k)}
 }
 let J=Z,C=Z,M=Z,Higher={};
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
       if(j===k&&(zz.some(u=>u[0]>0n||u[1]<0n)))throw Error("log term");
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
     if(k===1&&d>=5)Higher['r'+d]=delta;
   }
 }
 const out={q,b,C,M,...Higher};
 if(detail){
  let top=plus(z,div(1,mul(F,plus(P,mul(q,F)))));
  Object.assign(out,{top,phi:w});cells.forEach(([a,t],i)=>{out["l"+i]=mul(a,b);out["t"+i]=I(t)});
  blocks.forEach(([f,p,z],i)=>{out['f'+i]=f;out['p'+i]=p;out['z'+i]=z});
  for(let j=2;j<=14;j++){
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
 return {...run(t,b,13,details),A,B}
}
const fs=require("fs"),data=JSON.parse(fs.readFileSync(process.argv[2],"utf8")),col=+process.argv[3];
function point(x){let z=BigInt(x)*10n**54n;return [z,z]}
const center=data.x.map(point);
const C=data.C.map(row=>row.map(point));
const radius=10n**(283n-BigInt(process.argv[4]));
function image(j){
 const t=center.map(([x],k)=>[[j<0?x:x-radius,j<0?x:x+radius],core_I(k===j?1:0)]);
 return solve(t,j>=0);
}
let results=image(col);
let rows=["r5","r7","r9","r11","r13"].map(k=>results[k][Number(col>=0)]);
let bound=C.map((row,i)=>{
  let z=core_I(i===col?1:0);
  for(let k=0;k<5;k++)z=core_sub(z,core_mul(row[k],rows[k]));
  return core_upper(z)
});
let checkScale=col<0?radius:S;
let ok=bound.every(x=>x*16n<checkScale);
let vals=Object.fromEntries(Object.entries(results).map(([k,x])=>[k,x[0].map(y=>[floor(y,10n**274n).toString(),(-floor(-y,10n**274n)).toString()])]));
let report={col,ok,units:'1e-9',vals,rows:rows.map(r=>r.map(y=>Number(y)/Number(S))),rel:bound.map(z=>Number(z)/Number(checkScale))};
console.log(JSON.stringify(report));

"""
def check(j):
    c=subprocess.run(["node","verify.js",str(d/"point.json"),str(j),str(cfg["decimals"])],capture_output=True,text=True)
    if c.returncode:
        print(c.stderr,flush=True)
        raise ValueError("box")
    result=json.loads(c.stdout)
    f=d/f'column{j}.json'
    f.write_text(c.stdout)
    print("CROSS",json.dumps(dict(j=j,passes=result["ok"],rel=result["rel"],rows=result["rows"],sha=hashlib.sha256(f.read_bytes()).hexdigest(),seconds=time.monotonic()-start)),flush=True)
    if j==0:
        for k,v in result['vals'].items():
            print("GEOM",json.dumps(dict(name=k,lo=v[0][0],hi=v[1][1])),flush=True)
if __name__=='__main__':
    cfg=json.loads(Path(sys.argv[1]).read_text())
    start=time.monotonic()
    d=Path(sys.argv[2]);d.mkdir(exist_ok=True)
    Path("verify.js").write_text(bound)
    Path("witness.js").write_text(search)
    f=d/"point.json"
    f.write_bytes(subprocess.run(["node","witness.js"],check=True,stdout=subprocess.PIPE).stdout)
    print("REFINE",json.dumps(dict(sha=hashlib.sha256(f.read_bytes()).hexdigest(),seconds=time.monotonic()-start)),flush=True)
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        list(pool.map(check,list(range(-1,5))))
