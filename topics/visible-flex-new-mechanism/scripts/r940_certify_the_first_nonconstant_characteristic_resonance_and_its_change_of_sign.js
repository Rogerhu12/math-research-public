'use strict';
/* Directed Taylor solve for highest positive harmonics in the two return maps.
   node (no dependencies). Every assertion uses integer interval endpoints. */
const scale=1n<<128n;
function assert(b,msg='assertion') { if(!b)throw new Error(msg); }
const min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b;
function floor(a,b){assert(b>0n);return a>=0n?a/b:-((-a+b-1n)/b);}
function frac(n,d=1){const a=BigInt(n)*scale,b=BigInt(d);return [floor(a,b),-floor(-a,b)];}
const zero=frac(0),one=frac(1);
const add=([a,b],[c,d])=>[a+c,b+d], neg=([a,b])=>[-b,-a];
const sub=(a,b)=>add(a,neg(b));
function mul([a,b],[c,d]){
 const e=a*c,f=a*d,g=b*c,h=b*d;
 return [min(min(e,f),min(g,h))>>128n,-((-max(max(e,f),max(g,h)))>>128n)];
}
function div(a,[b,c]){
 if(c<0n)return div(neg(a),[-c,-b]);
 assert(b>0n,'division by zero');return mul(a,[floor(scale*scale,c),-floor(-scale*scale,b)]);
}
const half=frac(1,2), pi=[frac(3141592653589793238462643383279n,10n**30n)[0],
                           frac(3141592653589793238462643383280n,10n**30n)[1]];
const rootHalf=[frac(707106781186547524400844362104n,10n**30n)[0],
                frac(707106781186547524400844362105n,10n**30n)[1]];
assert(mul([rootHalf[0],rootHalf[0]],[rootHalf[0],rootHalf[0]])[1]<half[0]&&
       mul([rootHalf[1],rootHalf[1]],[rootHalf[1],rootHalf[1]])[0]>half[1]);
function arctan(n){
 let p=BigInt(n),ans=zero;
 for(let k=0;k<31;k++){ans=add(ans,frac(1-2*(k%2),p*BigInt(2*k+1)));p*=BigInt(n*n);}
 return [sub(ans,frac(1,p*63n))[0],ans[1]];
}
const checkpi=sub(mul(frac(16),arctan(5)),mul(frac(4),arctan(239)));
assert(pi[0]<=checkpi[0]&&pi[1]>=checkpi[1],'Machin');
const w=frac(1,100000);
function fmt([a,b],n=12){const S=10n**BigInt(n);return [floor(a*S,scale),-floor(-b*S,scale)].map(i=>i+'e-'+n).join(' .. ');}
const radius=([a,b])=>max(-a,b);
const include=([a,b],[c,d])=>a<=c&&d<=b;
function check(x,a,b,d=1000000){
 assert(x[0]>frac(a,d)[1]&&x[1]<frac(b,d)[0],fmt(x)+' out');
}

// A polynomial graph in the real unknowns. Pair nodes are complex values.
function build(b,q,N,angles,kind,X){
 const ops=[],state=[],eq=[];
 const node=(op,i,j)=>{ops.push([op,i,j]);return ops.length-1;};
 function variable(){const v=node('v',state.length);state.push(v);return v;}
 const cn=v=>node('k',v), k=n=>cn(frac(n)), a=(i,j)=>node('+',i,j),m=(i,j)=>node('*',i,j),s=(i,j)=>node('-',i,j);
 const O=k(0),I=k(1),ng=i=>s(O,i),ca=([x,y],[u,v])=>[a(x,u),a(y,v)],cm=([x,y],[u,v])=>[s(m(x,u),m(y,v)),a(m(x,v),m(y,u))];
 const cs=(f,[x,y])=>[m(f,x),m(f,y)];
 const t=variable(),f=variable(),p=variable();
 let dx,B,b0;
 if(kind===0){dx=cn(sub(div(pi,mul(frac(8),b)),mul(w,frac(4,5))));b0=cn(b);B=ng(m(b0,b0));}
 if(kind===1){let h=s(I,t);dx=m(cn(mul(frac(4),w)),m(m(h,h),h));b0=m(cn(b),h);B=ng(m(b0,b0));}
 if(kind===2){dx=cn(X);B=O;}
 if(kind===3){dx=cn(w);B=m(cn(mul(q,q)),t);}
 eq.push(I,m(dx,p),m(dx,m(B,f)));
 const g=a(I,m(p,p)),pf=m(p,f),u=[O],r=[O],W=[O];
 for(let n=1;n<=N;n++){
   u.push(variable());r.push(variable());
   let h=O;
   for(let j=1;j<n;j++)h=a(h,s(s(m(B,m(u[j],u[n-j])),m(r[j],r[n-j])),m(g,m(u[j],W[n-j]))));
   W.push(h);
   eq.push(m(dx,s(m(k(-2*n),r[n]),m(pf,h))),m(dx,m(k(2*n),s(m(g,h),m(B,u[n])))));
 }
 // Homogeneous derivative of terminal defect w.r.t. highest initial mode.
 if(!angles){
   const v=variable(),l=variable();eq.push(m(dx,m(k(-2*N),l)),m(dx,m(k(-2*N),m(B,v))));
 } else {
   const H=[[b0,O]],c=[null],E=[null];
   for(let n=1;n<=N;n++){
     let h=[O,ng(r[n])];
     for(let j=1;j<=n;j++)h=ca(h,cs(ng(u[j]),H[n-j]));
     H.push(cs(g,h));
     c.push([variable(),variable()]);
   }
   for(let j=1;j<=N;j++){
     E[j]=[];
     for(let l=0;l<=N-j;l++)E[j].push([variable(),variable()]);
   }
   const F=[[b0,O]];
   for(let n=1;n<=N;n++){
     let h=[O,O];for(let j=1;j<=n;j++)h=ca(h,cm(H[j],E[j][n-j]));
     F.push(h);eq.push(...cs(dx,h));
   }
   for(let j=1;j<=N;j++)for(let l=0;l<=N-j;l++){
     let h=[O,O];for(let i=0;i<=l;i++)h=ca(h,cm(E[j][l-i],F[i]));
     eq.push(...cs(m(dx,k(2*j)),[ng(h[1]),h[0]]));
   }
 }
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

function flow(jet,y,steps,K=14) {
 let h=frac(1,steps),range=[0n,h[1]];
 for(let t=0;t<steps;t++){
   y[0]=frac(t,steps);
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
function solve(b,q){
 let X=zero,u=[zero,neg(half)],d=[],N=4;
 function stage(j,n,angles,y){
   y[0]=zero;
   return flow(build(b,q,n,angles,j,X),y,[32,4,16,4][j],16);
 }
 function run(n,angles){
   let y=[zero,one,zero];
   for(let j=1;j<=n;j++)y.push(u[j],zero);
   if(!angles)y.push(one,zero);
   else{
     for(let j=1;j<=n;j++)y.push(zero,zero);
     for(let j=1;j<=n;j++)for(let l=0;l<=n-j;l++)y.push(l?zero:one,zero);
   }
   for(let k=0;k<(angles?2:4);k++){
     if(!angles&&n===1&&k===2){
       // X=0 evaluation, and first variation in X at the start of the positive ramp.
       y[5]=mul(frac(-2),y[4]);y[6]=zero;
     }
     y=stage(k,n,angles,y);
   }
   return y;
 }
 for(let n=1;n<=N;n++){
   if(n>1)u.push(zero);
   let y=run(n,false),j=1+2*n,F=sub(y[j+1],mul(q,y[j])),D=sub(y[j+3],mul(q,y[j+2]));
   d.push(D);
   let r=neg(div(F,D));
   if(n===1)X=r;else u[n]=r;
 }
 const y=run(N,true);
 let l=3+2*N,c=[null],E=[null],psi=[zero],alpha=zero;
 for(let j=1;j<=N;j++)c.push([y[l++],y[l++]]);
 for(let j=1;j<=N;j++){
   E[j]=[];
   for(let m=0;m<=N-j;m++)E[j].push([y[l++],y[l++]]);
 }
 for(let n=1;n<=N;n++){
   let r=c[n][0];
   for(let j=1;j<n;j++)r=add(r,mul(half,mul(psi[j],E[j][n-j][1])));
   if(n<N)psi.push(div(mul(frac(-2),r),[null,rootHalf,one,rootHalf][n]));
   else alpha=r;
 }
 let A=mul(frac(-2),y[3]),A2=mul(A,A),drift=div(mul(frac(4),alpha),mul(A2,A2));
 return {X,u,d,A,psi,alpha,drift};
}

for(const [b,q,lo,hi] of [[frac(33,20),frac(11,5),-3879640,-3879638],
                            [one,frac(7,4),-15412,-15411],
                            [one,frac(19,10),12791,12792]]) {
  const {X,u,d,A,psi,alpha,drift}=solve(b,q);
  check(drift,lo,hi,1000000000);
  console.log('b0',fmt(b),'q',fmt(q));
  console.log('X',fmt(X),'A',fmt(A));
  console.log('waist',u.slice(1).map(x=>fmt(x)).join(', '));
  console.log('pivots',d.map(x=>fmt(x)).join(', '));
  console.log('edge gauges',psi.slice(1).map(x=>fmt(x)).join(', '));
  console.log('alpha',fmt(alpha),'one-return cosine coefficient',fmt(drift));
}
