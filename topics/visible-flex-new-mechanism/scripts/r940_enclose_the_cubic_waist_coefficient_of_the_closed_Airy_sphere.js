'use strict';
/* Directed cubic solvability coefficient on the Airy sphere. Uses the
   interval for the tuned T proved by the low-mode Airy certificate.
   node (no dependencies). Every assertion uses integer interval endpoints. */
const scale=1n<<224n;
function assert(b,msg='assertion') { if(!b)throw new Error(msg); }
const min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b;
function floor(a,b){assert(b>0n);return a>=0n?a/b:-((-a+b-1n)/b);}
function frac(n,d=1){const a=BigInt(n)*scale,b=BigInt(d);return [floor(a,b),-floor(-a,b)];}
const zero=frac(0),one=frac(1);
const add=([a,b],[c,d])=>[a+c,b+d], neg=([a,b])=>[-b,-a];
const sub=(a,b)=>add(a,neg(b));
function mul([a,b],[c,d]){
 const e=a*c,f=a*d,g=b*c,h=b*d;
 return [min(min(e,f),min(g,h))>>224n,-((-max(max(e,f),max(g,h)))>>224n)];
}
function div(a,[b,c]){
 if(c<0n)return div(neg(a),[-c,-b]);
 assert(b>0n,'division by zero');return mul(a,[floor(scale*scale,c),-floor(-scale*scale,b)]);
}
const half=frac(1,2), pi=[frac(3141592653589793238462643383279n,10n**30n)[0],
                           frac(3141592653589793238462643383280n,10n**30n)[1]];
function arctan(n){
 let p=BigInt(n),ans=zero;
 for(let k=0;k<31;k++){ans=add(ans,frac(1-2*(k%2),p*BigInt(2*k+1)));p*=BigInt(n*n);}
 return [sub(ans,frac(1,p*63n))[0],ans[1]];
}
const checkpi=sub(mul(frac(16),arctan(5)),mul(frac(4),arctan(239)));
assert(pi[0]<=checkpi[0]&&pi[1]>=checkpi[1],'Machin');
function fmt([a,b],n=12){const S=10n**BigInt(n);return [floor(a*S,scale),-floor(-b*S,scale)].map(i=>i+'e-'+n).join(' .. ');}
const radius=([a,b])=>max(-a,b);
function check(x,a,b,d=1000000){
 assert(x[0]>frac(a,d)[1]&&x[1]<frac(b,d)[0],fmt(x)+' out');
}


function root([a,b],n=2){
  assert(a>=0n);
  let den=scale**BigInt(n-1);
  function floorRoot(z) {
    let lo=0n,hi=max(scale,z)+1n;
    while(hi-lo>1n){
      let v=(lo+hi)>>1n;
      if(v**BigInt(n)<=z*den)lo=v;else hi=v;
    }
    return lo;
  }
  return [floorRoot(a),floorRoot(b)+1n];
}
const square=x=>mul(x,x),alpha=mul(half,sub(root(frac(89)),frac(9))),gamma=mul(half,mul(pi,alpha));
const a=root(square(mul(frac(3,2),gamma)),3),sigma=frac(8,5);
const left=frac(8606005,10000000),right=frac(8606006,10000000),T=[left[0],right[1]];
check(a,639393,639394);check(gamma,340847,340849);
const include=([a,b],[c,d])=>a<=c&&d<=b;
function build(){
 const ops=[],state=[],eq=[];
 const node=(op,i,j)=>{ops.push([op,i,j]);return ops.length-1;};
 function variable(){const v=node('v',state.length);state.push(v);return v;}
 const cn=v=>node('k',v), k=n=>cn(frac(n)), a=(i,j)=>node('+',i,j),m=(i,j)=>node('*',i,j),s=(i,j)=>node('-',i,j);

 const [t,f,y,P,Q,Z,U,R,L,H,K,D]=Array.from({length:12},()=>variable());
 const o=k(1),two=k(2),four=k(4),hh=cn(half),sigma2=cn(square(sigma));
 const S=m(sigma2,m(f,y)),g=a(o,m(sigma2,m(y,y))),w=m(hh,a(m(t,m(P,P)),m(Q,Q))),h=m(hh,s(m(t,m(P,P)),m(Q,Q)));
 const E=s(m(S,Q),m(two,m(g,P)));
 const W2=s(a(a(m(two,m(t,m(P,Z))),m(t,m(P,U))),m(Q,R)),m(g,m(P,a(w,m(hh,h)))));
 eq.push(o,y,m(t,f),m(two,Q),m(two,m(t,P)),m(k(-1),m(S,w)),s(m(four,R),m(S,h)),
         m(four,s(m(t,U),m(g,h))),m(four,H),m(four,m(t,L)),m(E,W2),m(E,a(m(t,m(P,L)),m(Q,H))));
 assert(eq.length===state.length);
 return function jet(y,K){
   const vals=ops.map(()=>[]),yy=y.map(x=>[x]);
   for(let l=0;l<K;l++){
     let ix=0;
     for(const [op,i,j] of ops){
       let z=zero;
       if(op==='v')z=yy[i][l];
       if(op==='k'&&l===0)z=i;
       if(op==='+')z=add(vals[i][l],vals[j][l]);
       if(op==='-')z=sub(vals[i][l],vals[j][l]);
       if(op==='*')for(let m=0;m<=l;m++)z=add(z,mul(vals[i][m],vals[j][l-m]));
       vals[ix++].push(z);
     }
     for(let i=0;i<eq.length;i++)yy[i].push(mul(vals[eq[i]][l],frac(1,l+1)));
   }
   return yy;
 };
}

function step(jet,y,h,K=16) {
 let range=[0n,h[1]];
 {
   let box=y;
   for(let k=0;;k++){
     assert(k<30,'Picard');
     let test=jet(box,1).map((p,i)=>add(y[i],mul(range,p[1])));
     if(test.every((z,i)=>include(box[i],z)))break;
     box=test.map(([a,b],i)=>{
       let u=min(a,box[i][0]),v=max(b,box[i][1]),e=(v-u)/4n+1n;
       return include(box[i],[a,b])?box[i]:[u-e,v+e];
     });
   }
   let series=jet(y,K-1),last=jet(box,K);
   y=series.map((p,i)=>{
     let v=last[i][K];
     for(let n=K-1;n>=0;n--)v=add(mul(h,v),p[n]);
     return v;
   });
 }
 return y;
}

let jet=build(),state=[neg(a),one,zero,one,zero,zero,zero,zero,one,zero,zero,zero];
for(let i=0;i<95;i++)state=step(jet,state,frac(1,64));
let last=sub(add(T,a),frac(95,64));assert(last[0]>0n&&last[1]<frac(1,64)[0]);
let [t,f,y,P,Q,Z,U,R,L,H,K,D]=step(jet,state,last);
let b=root(T),A=mul(half,add(f,div(y,b))),B=mul(half,sub(f,div(y,b))),c=mul(square(sigma),T);
let d=sub(one,mul(frac(2),mul(c,mul(A,B))));
let lambda=neg(div(add(R,mul(b,U)),add(H,mul(b,L)))),U4=add(U,mul(lambda,L)),I0=add(K,mul(lambda,D));
let I1=zero;
for(let i=0;i<3;i++){
 let x=[mul(frac(3),mul(c,square(A))),mul(frac(2),d),mul(c,square(B))][i];
 let z=sub(mul(frac(1,6+2*i),sub(mul(frac(2),U4),mul(d,square(P)))),
           mul(frac(4,3*(10+2*i)),mul(c,mul(square(B),square(P)))));
 I1=sub(I1,mul(mul(b,square(P)),mul(x,z)));
}
let C=add(I0,I1);
for(const [k,v] of Object.entries({lambda,U4,I0,I1,C}))console.log(k,fmt(v));
check(C,745,749);
