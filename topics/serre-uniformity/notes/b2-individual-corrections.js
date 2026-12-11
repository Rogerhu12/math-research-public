'use strict';
// Node.js b2-individual-corrections.js 41 113
function quaternionMod(m=9){
let mod=x=>(x%m+m)%m, mul=(a,b,c,d)=>[a*c-b*d,a*d+b*c-b*d], prod=([a,b,c,d],[e,f,g,h])=>{let z=mul(a,b,e,f),w=mul(c,d,g-h,-h),u=mul(a,b,g,h),v=mul(c,d,e-f,-f);return[z[0]-w[0],z[1]-w[1],u[0]+v[0],u[1]+v[1]].map(mod)};
const norm=([a,b,c,d])=>a*a-a*b+b*b+c*c-c*d+d*d;
const span=gs=>{let l=[[1,0,0,0]],s=new Map([[l[0].join(','),[]]]);for(let i=0;i<l.length;i++)for(let j=0;j<gs.length;j++){let a=prod(l[i],gs[j]);if(!s.has(a.join(','))){s.set(a.join(','),[...s.get(l[i].join(',')),j]);l.push(a)}}return s}
return {prod,norm,span}}
function b2weights(){
const {prod,norm}=quaternionMod(9);
function check(cond,msg){if(!cond)throw Error(msg)}
// a+bi is represented by a+3b with 0 <= a,b < 3.
const m=x=>((x%3)+3)%3, c=(a,b)=>m(a)+3*m(b), im=x=>(x/3)|0;
const plus=(x,y)=>c(x%3+y%3,im(x)+im(y)),
  times=(x,y)=>c(x*y-im(x)*im(y),x*im(y)+im(x)*y);
const ff=Array.from({length:9},(_,i)=>i), inv=x=>ff.find(y=>times(x,y)==1);
const ii=3;
const len=13, constant=a=>[a,...Array(len-1).fill(0)], zero=constant(0), one=constant(1), z=[0,1,...Array(len-2).fill(0)];
const add=(f,g)=>f.map((x,i)=>plus(x,g[i])), neg=f=>f.map(x=>times(2,x));
const sub=(f,g)=>add(f,neg(g));
function mul(f,g){
 const a=constant(0);
 for(let i=0;i<len;i++)if(f[i])for(let j=0;j<len-i;j++)
   a[i+j]=plus(a[i+j],times(f[i],g[j]));
 return a;
}
function inverse(f){
 check(f[0]!=0,'pole');
 let a=constant(inv(f[0]));
 for(let i=1;i<len;i++)a[i]=times(times(2,a[0]),mul(a,f)[i]);
 return a;
}
const div=(f,g)=>mul(f,inverse(g)), sq=f=>mul(f,f);
const compose=(f,g)=>f.reduceRight((h,x)=>add(mul(h,g),constant(x)),zero);
const lam=sub(z,one), b2=neg(z), b4=neg(lam), b8=neg(sq(lam));
// Work in F9[z,X]/(z^6,X^2+AX+B), elements displayed as pairs.
function rem(A,B){
 const x=[zero,one], R=f=>[f,zero], plusR=([a,b],[u,v])=>[add(a,u),add(b,v)];
 function mult([a,b],[u,v]){
   let t=mul(b,v);
   return [sub(mul(a,u),mul(t,B)),sub(add(mul(a,v),mul(b,u)),mul(t,A))];
 }
 const ev=cs=>cs.reduceRight((h,y)=>plusR(mult(h,x),R(y)),R(zero));
 const d=ev([zero,lam,b2,one]), p3=ev([b8,zero,zero,b2]);
 const p4=ev([mul(b4,b8),mul(b2,b8),b8,zero,neg(b4),b2,neg(one)]);
 return plusR(mult(mult(d,d),p4),mult(mult(p3,p3),p3).map(neg));
}
let A=constant(0),B=constant(times(times(2,ii),inv(plus(1,ii))));
for(let j=0;j<len;j++){
 let pairs=[];
 for(let a of j?ff:[A[0]])for(let b of j?ff:[B[0]]){
  A[j]=a;B[j]=b;
  if(rem(A,B).every(u=>u[j]==0))pairs.push([a,b]);
 }
 check(pairs.length==1,'kernel lifting');
 [A[j],B[j]]=pairs[0];
}
const roots=[zero,one,lam];
const vals=roots.map((e,k)=>{
 let L=roots.reduce((a,f,j)=>j==k?a:mul(a,sub(e,f)),one);
 let K=add(add(sq(e),mul(A,e)),B), D=sub(A,e);
 return sub(mul(L,div(D,K)),e);
});
const g=add(one,div(sub(vals[2],vals[0]),sub(vals[1],vals[0])));
const h=div(z,sub(one,z)), h2=div(z,add(one,z));
const generators=[[1,0,2,0],[1,0,0,2],[1,0,-2,-2],[-1,0,0,0]];
const genjets=[g,compose(h2,compose(g,h)),compose(h,compose(g,h2)),z];
function getW(a){
 let h=mul(sub(one,sq(z)),sub(one,sq(a))), root=constant(0);
 for(let j=0;j<5;j++)root[j]=times(h[j*3],times(h[j*3],h[j*3]));
 let V=inverse([...a.slice(1),0]),W=mul(root,V);
 return {a,root,V,W,ts:[2*V[4]%3,2*W[3]%3,2*W[4]%3]}
}
const identity=[1,0,0,0];
const jets=new Map([[identity.join(),z]]), queue=[identity], weights=new Map();
for(let x of queue){
 let a=jets.get(x.join());
 for(let j=0;j<generators.length;j++){
   let b=prod(x,generators[j]),key=b.join(),t=compose(a,genjets[j]);
   if(!jets.has(key)){jets.set(key,t);queue.push(b)}
   else check(jets.get(key).join()==t.join(),'inconsistent jet '+key);
 }
 if(norm(x)%3==2){
  let {ts}=getW(a);weights.set(x.join(),ts);
 }
}
check(jets.size==5832&&weights.size==2916,'unit group size');
return {weights,jets,genjets,A,B};
}
function coefficients(weights,p) {
 if(!Number.isSafeInteger(p)||p<5||p>100000000||p%3!=2||(p+1)%9==0)
   throw Error("expected a prime <= 10^8, congruent to 2 or 5 modulo 9");
 for(let k=2;k*k<=p;k++) if(p%k==0)throw Error("composite");
 // Only integer powers in the Eisenstein residue field are needed.
 const P=BigInt(p),red=x=>(x%P+P)%P;
 const prod=([a,b],[c,d])=>[red(a*c-b*d),red(a*d+b*c-b*d)];
 function power(a,b){
   let t=[BigInt(a),BigInt(b)],q=[1n,0n];
   for(let j=(p+1)/3;j>0;j=Math.floor(j/2)){if(j%2)q=prod(q,t);t=prod(t,t)}
   return q;
 }
 let right=new Map(),R=Math.ceil(2*Math.sqrt(p/3)),N=(x,y)=>x*x-x*y+y*y;
 const mod=x=>(x%9+9)%9;
 let count=0,s=[0,0,0],block=[0,0,0],sizes=[0,0,0],all=0;
 for(let c=-R;c<=R;c++)if(c%2==0)
   for(let d=-R;d<=R;d++)if(d%2==0&&N(c,d)<p){
     let n=p-N(c,d);
     if(!right.has(n))right.set(n,[]);
     right.get(n).push([c,d]);
   }
 for(let a=-R;a<=R;a++)if(a%2!=0)
   for(let b=-R;b<=R;b++)if(b%2==0&&right.has(N(a,b))){
     let [x,y]=power(-a,-b);
     for(let [c,d] of right.get(N(a,b))){
       let [u,v]=power(c,d), t=weights.get([a,b,c,d].map(mod).join());
       let col=0;
       while(col<3&&(red(u+x)!=0n||red(v+y)!=0n)){
         [u,v]=prod([u,v],[0n,1n]);col++;
       }
       if(col==3)throw Error("no color");
       sizes[col]++;count++;s[col]+=t[0];block[col]+=t[2];
       all+=t[0]==2?-1:t[0];
     }
   }
 if(count!=2*(p+1)||sizes.some(n=>n!=count/3)||all%12||
   s.some(n=>(n-all/12)%3)||block.some(n=>(n-block[0])%3))
     throw Error("orbit identities failed at "+p);
 return {p,G:s[0]%3,D:block[0]%3};
}
const {weights}=b2weights();
for(const p of process.argv.slice(2))console.log(JSON.stringify(coefficients(weights,Number(p))));
