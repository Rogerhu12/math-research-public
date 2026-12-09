'use strict';
const POW=162n,S=1n<<POW,zero=[0n,0n],one=[S,S];
function floor(a,b){let q=a/b;return a%b<0n?q-1n:q;}
function ceil(a,b){return -floor(-a,b);}
const I=(a,b=1)=>[floor(BigInt(a)*S,BigInt(b)),ceil(BigInt(a)*S,BigInt(b))],neg=a=>[-a[1],-a[0]],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>add(a,neg(b)),abs=a=>a[1]>-a[0]?a[1]:-a[0];
function mul(a,b){let z=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]],l=z[0],u=l;for(const x of z){if(x<l)l=x;if(x>u)u=x;}return[floor(l,S),ceil(u,S)];}
function div(a,b){if(b[0]<=0n)throw Error('positive denominator required');return mul(a,[floor(S*S,b[1]),ceil(S*S,b[0])]);}
const sc=(a,n)=> n<0?neg(sc(a,-n)):[a[0]*BigInt(n),a[1]*BigInt(n)];
function sum(a,b){return Array.from({length:Math.max(a.length,b.length)},(_,j)=>add(a[j]??zero,b[j]??zero));}
function prod(a,b){let z=Array.from({length:a.length+b.length-1},()=>zero);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)z[i+j]=add(z[i+j],mul(a[i],b[j]));return z;}
const ds=a=>a.slice(1).map((v,j)=>sc(v,j+1));
function shifted(p,c,r){let out=[];for(let j=p.length-1;j>=0;j--){let x=Array(out.length+1).fill(zero);x[0]=p[j];for(let i=0;i<out.length;i++){x[i]=add(x[i],mul(c,out[i]));x[i+1]=add(x[i+1],mul(r,out[i]));}out=x;}return out;}
function polynomials(first){const vals=[zero,first,I(2,3),I(1,3),I(4,5),I(4,5),I(5,6),I(6,5),I(2)];
 let b=vals.map(a=>[add(one,a)]);const y=[one,I(-2),one];for(let k=8;k>0;k--){b=Array.from({length:k},(_,j)=>sum(b[j],prod(y,sum(b[j+1],b[j].map(neg)))));}
 const u=b[0],w=[zero,I(2),I(-1)],x=[one,I(-1)],A=prod(w,u),B=prod([I(6),I(-2)],u),C=sum(prod(w,ds(ds(u))),prod(x,ds(u)).map(v=>sc(v,2))).map(v=>sc(v,3));return {A,B,C};}
function local(p,center,R,h0,hy,N=45){const orig=p[0],end=p[1],bounds=k=>{const l=shifted(orig[k],center,R),v=shifted(end[k],center,R);return l.map((a,j)=>[a[0]<v[j][0]?a[0]:v[j][0],a[1]>v[j][1]?a[1]:v[j][1]]);};const origin=center[1]===0n,A=bounds('A'),B=bounds('B').map(v=>mul(R,v)),C=bounds('C').map(v=>mul(mul(R,R),v));let h=[h0];if(!origin)h.push(mul(hy,R));
 for(let m=h.length;m<=N;m++){let z=zero;const d0=origin?1:0,n=m-2+d0;for(let i=d0+1;i<A.length&&i<=n;i++)z=add(z,sc(mul(A[i],h[n+2-i]),(n+2-i)*(n+1-i)));for(let i=d0;i<B.length&&i<=n;i++)z=add(z,sc(mul(B[i],h[n+1-i]),n+1-i));for(let i=0;i<C.length&&i<=n;i++)z=add(z,mul(C[i],h[n-i]));const den=origin?add(sc(A[1],m*(m-1)),sc(B[0],m)):sc(A[0],m*(m-1));h.push(div(neg(z),den));}
 const nz=origin?1:0,den=origin?A[1][0]:A[0][0],at=A.slice(nz+1).reduce((s,v)=>s+abs(v),0n),bt=B.slice(nz).reduce((s,v)=>s+abs(v),0n),ct=C.reduce((s,v)=>s+abs(v),0n);if((at-den)*BigInt(N*(N-1))+bt*BigInt(N)+ct>=0n)throw Error('coefficient majorant failed');
 let bound=h.reduce((s,v)=>abs(v)>s?abs(v):s,0n),val=zero,d=zero,all=zero,alld=zero;const t=I(1,4),box=[0n,t[1]];for(let j=h.length-1;j>=0;j--){val=add(mul(val,t),h[j]);all=add(mul(all,box),h[j]);if(j){d=add(mul(d,t),sc(h[j],j));alld=add(mul(alld,box),sc(h[j],j));}}
 const et=ceil(2n*bound,4n**BigInt(N+1)),ed=ceil(2n*BigInt(N+2)*bound,4n**BigInt(N));return{coeff:h,et,ed,h:add(val,[-et,et]),hy:div(add(d,[-ed,ed]),R),all:add(all,[-et,et]),alld:div(add(alld,[-ed,ed]),R)};}
function run(firstLo,firstHi=firstLo,denom=1000000000,N=45,collect=null){const p=[polynomials(I(firstLo,denom)),polynomials(I(firstHi,denom))];let y=0,end=16384,delta=16,h=one,hy=zero,lower=S,upper=S,cells=0;while(y<end){if(y>0){let bit=1;while(2*bit<=y)bit*=2;delta=Math.min(64,Math.max(1,bit/16));}
 delta=Math.min(delta,end-y);const c=I(y,end),rad=I(4*delta,end);let z;if(y===0)z=local(p,c,rad,h,hy,N);else{const v=local(p,c,rad,one,zero,N),w=local(p,c,rad,zero,one,N);z={};for(const k of ['h','hy','all','alld'])z[k]=add(mul(v[k],h),mul(w[k],hy));if(collect){z.coeff=v.coeff.map((b,i)=>add(mul(b,h),mul(w.coeff[i],hy)));z.et=ceil(v.et*abs(h)+w.et*abs(hy),S);z.ed=ceil(v.ed*abs(h)+w.ed*abs(hy),S);}}if(collect)collect({i:y,j:y+delta,D:end,h:z.all,hy:z.alld,h0:h,hy0:hy,coef:z.coeff,et:z.et,ed:z.ed,shift:POW});if(z.all[0]<lower)lower=z.all[0];if(z.all[1]>upper)upper=z.all[1];h=z.h;hy=z.hy;y+=delta;cells++;}
 const d=sub(neg(hy),sc(h,2)),num=a=>a.map(v=>Number(v)/Number(S));return{firstLo,firstHi,denom,N,cells,d:num(d),h:num(h),range:num([lower,upper]),hasGroundState:lower>0n,sign:d[0]>0n?1:d[1]<0n?-1:0};}
module.exports={run};if(require.main===module)console.log(JSON.stringify([run(1317272000,1317272000,1e10,36),run(1317272450,1317272450,1e10,36),run(1317272000,1317272450,1e10,38)]));
