// Dyadic intervals. All operations are outward rounded on a fixed BigInt grid.
const bits=145n,one=1n<<bits;
const z0=[0n,0n],uno=[one,one];
function num(a,b=1){let x=BigInt(a)*one,y=BigInt(b),t=x/y; return [t-(t*y>x?1n:0n),t+(t*y<x?1n:0n)]}
function mm(a,b=a){return [num(a,1000)[0],num(b,1000)[1]]}
function add(a,b){return [a[0]+b[0],a[1]+b[1]]}
function sub(a,b){return [a[0]-b[1],a[1]-b[0]]}
function neg(a){return [-a[1],-a[0]]}
function scale(a,n){n=BigInt(n);return n>=0n?[a[0]*n,a[1]*n]:[a[1]*n,a[0]*n]}
function mul(a,b){
 let [x,y]=a,[u,v]=b,p,q;
 if(x>=0n){if(u>=0n){p=x*u;q=y*v}else if(v<=0n){p=y*u;q=x*v}else{p=y*u;q=y*v}}
 else if(y<=0n){if(u>=0n){p=x*v;q=y*u}else if(v<=0n){p=y*v;q=x*u}else{p=x*v;q=x*u}}
 else if(u>=0n){p=x*v;q=y*v}else if(v<=0n){p=y*u;q=x*u}
 else{p=x*v<y*u?x*v:y*u;q=x*u>y*v?x*u:y*v}
 return [p>>bits,-((-q)>>bits)]
}
function inv(a){if(a[1]<0n)return neg(inv(neg(a)));if(a[0]<=0n)throw Error("zero divisor");
 return [one*one/a[1],(one*one+a[0]-1n)/a[0]]}
function div(a,b){return mul(a,inv(b))}
function sq(a){let c=mul(a,a);if(c[0]<0n)c[0]=0n;return c}
function isqrt(x){if(x<=1n)return x;let z=1n<<BigInt((x.toString(2).length+1)>>1);
 for(;;){let y=(z+x/z)>>1n;if(y>=z)return z;z=y}}
function sqrt(a){if(a[0]<0n)throw Error("negative");return [isqrt(a[0]*one),isqrt(a[1]*one)+1n]}
function pos(a){return a[0]>0n}
function out(a){return a.map(v=>Number(v)/Number(one))}
// Parameters: c, d in that order. The third shot is recovered by linearity.
const R=mm(3249),h=mm(4373),a=mm(2300),V=mm(146),W=mm(203);
function integrate(sign,c,d,dual=false,N=21,stepden=128){
 const dim=dual?(sign===1?2:3):1;
 const cn=(v,i=-1)=>Array.from({length:dim},(_,j)=>j===0?v:(i===j?uno:z0)),zero=cn(z0);
 const plus=(a,b)=>a.map((q,j)=>add(q,b[j]));
 const negD=a=>a.map(neg);
 const mulI=(a,b)=>a.map(q=>mul(q,b));
 function prod(a,b){let c=[mul(a[0],b[0])];for(let i=1;i<dim;i++)c.push(add(mul(a[i],b[0]),mul(a[0],b[i])));return c}
 function invD(a){let t=inv(a[0]),n=[t];for(let i=1;i<dim;i++)n.push(neg(mul(sq(t),a[i])));return n}
 const C=cn(c,1),D=cn(d,2);
 const coeff=[cn(R),cn(scale(a,sign)),cn(V),sign===1?negD(C):C,cn(W),sign===1?D:negD(D),zero,cn(mm(sign===1?-440:-761)),zero,cn(mm(sign===1?387:-35)),zero,cn(mm(sign===1?-1897:-206))];
 let initial=[zero,cn(uno),cn(div(num(-2,5),R)),zero,zero,cn(uno)];
 function series(X,t0,step,order,start){
  function memo(f){let y=[];return j=>y[j]??(y[j]=f(j))}
  let constD=a=>j=>j===0?a:zero,cs=v=>constD(cn(v)),id=cs(uno);
  let sum=(...a)=>memo(j=>a.reduce((v,b)=>plus(v,b(j)),zero)),
  scalar=(v,b)=>memo(j=>mulI(b(j),v)),times=(n,b)=>scalar(num(n),b),
  mult=(a,b)=>memo(j=>{let v=zero;for(let i=0;i<=j;i++){let ai=a(i);if(ai.some(([x,y])=>x||y))v=plus(v,prod(ai,b(j-i)))};return v});
  let recip=a=>{let u=memo(j=>{if(!j)return invD(a(0));let v=zero;for(let i=1;i<=j;i++)v=plus(v,prod(a(i),u(j-i)));return negD(prod(u(0),v))});return u};
  const ts=j=>j===0?cn(t0):j===1?cn(step):zero;
  let t2=mult(ts,ts), w0=recip(sum(id,t2)),x=times(2,mult(ts,w0)),p2=mult(w0,w0);
  let dx=times(2,mult(sum(id,times(-1,t2)),p2)),w=scalar(scale(h,-4),p2),v=mult(ts,w);
  let rr=constD(coeff[11]),pr=constD(coeff[11].map(q=>scale(q,11)));
  for(let j=10;j>=0;j--){
   rr=sum(mult(rr,x),constD(coeff[j]));
   if(j>0)pr=sum(mult(pr,x),constD(coeff[j].map(q=>scale(q,j))));
  }
  let u=mult(dx,pr),ir=recip(rr),iw=recip(w);
  let out=X.map(q=>[q]),[A,Y,P,T,H,I]=out.map(b=>j=>{if(!b[j])throw Error("rec");return b[j]});
  function bend(k,U,Z){let b=mult(ir,sum(times(1-k,mult(u,U)),times(-k,mult(w,Z))));return [b,times(-1,mult(mult(u,iw),b))]}
  let [abar,y]=bend(4,A,Y),[hbar,i]=bend(16,H,I);
  let M=sum(scalar(num(9,4),mult(t2,mult(A,A))),times(4,mult(Y,Y)));
  let G=sum(scalar(num(3,4),mult(t2,mult(abar,abar))),mult(y,y));
  let J=sum(scalar(num(-15,8),mult(t2,mult(A,abar))),times(-2,mult(Y,y)),scalar(num(-1,2),mult(mult(u,ir),M)));
  let pp=mult(ir,sum(J,times(-15,mult(u,P)),times(-16,mult(v,T))));
  let tp=mult(iw,sum(scalar(num(-1,4),G),times(-1,mult(u,pp))));
  if(start){
   for(let j=1;j<=order;j++){
    for(let [l,rhs] of [[0,abar],[1,y],[2,pp],[4,hbar],[5,i]])out[l][j]=mulI(rhs(j-1),div(step,num(j+((l===0||l===4)?1:0))));
    out[3][j]=mulI(tp(j),num(1,j));
   }
  }else{
   let it=recip(ts),f=[sum(abar,times(-1,mult(it,A))),y,pp,mult(it,tp),sum(hbar,times(-1,mult(it,H))),i];
   for(let j=1;j<=order;j++)for(let l=0;l<6;l++)out[l][j]=mulI(f[l](j-1),div(step,num(j)));
  }
  return out;
 }
 const tail=1n<<(bits+14n-5n*BigInt(N+1));
 let init=series(initial,z0,num(1,4096),N,true);
 let U=init.map(s=>s.reduce(plus,zero).map(a=>[a[0]-tail,a[1]+tail]));
 let count=0;
 const end=32768n;
 function cover(U,l,r){
   let h=num(r-l,end),a=num(l,end),b=[a[0],num(r,end)[1]];
   let app=series(U,a,h,N-1,false);
   let P=app.map(c=>c.reduce(plus,zero));
   // Picard enclosure
   let bound=U.map((v,i)=>v.map(([lo,hi],k)=>{
     let [low,high]=P[i][k],cap=(hi-lo)+(high-low)+(lo>low?lo-low:high-lo)+1n;
     return [lo-2n*cap,hi+2n*cap]
   }));
   for(let round=0;;round++){
    let v=series(bound,b,h,1,false),valid=true;
    for(let i=0;i<6;i++)for(let k=0;k<dim;k++){
     let [a,b]=v[i][1][k], old=bound[i][k], [A,B]=U[i][k];
     if(A+a<=old[0]){old[0]=A+2n*a-1n;valid=false}
     if(B+b>=old[1]){old[1]=B+2n*b+1n;valid=false}
    }
    if(valid)break;
    if(round>=5){if(r-l<=1n)throw Error("step");let mid=(l+r)>>1n;return cover(cover(U,l,mid),mid,r)}
   }
   if(dual){
    // Same whole-step boxes as in the Taylor remainder.
    const limits=[17n,5n,180n,59n,1235n,408n];
    for(let i=0;i<6;i++){
     const [lo,hi]=bound[i][0],cap=limits[i]*one;
     if(lo<=-cap||hi>=cap)throw Error("field bound");
    }
   }
   let rem=series(bound,b,h,N,false);
   count++;
   let W=P.map((v,i)=>plus(v,rem[i][N]));

   return W;
 }
 for(let a=8n;a<end;){let step=a/8n;if(step>end/BigInt(stepden))step=end/BigInt(stepden);let b=a+step>end?end:a+step;
   U=cover(U,a,b);a=b;
 }
 let t=negD(prod(U[3],invD(U[5])));
 return {Y:U[1],T:t,U,count};
}
// Krawczyk enclosure, with a fixed rational preconditioner and a uniform cube.
const x0=[-283886803568188,263147865016769,-1387160207298857].map(x=>num(x,1e15)),rad=num(1,1e11);
function shots(jac){
 let [c,g,k]=x0.map(x=>jac?[x[0]-rad[1],x[1]+rad[1]]:x);
 let left=integrate(1,c,mm(96),jac,jac?18:25,jac?96:128);
 let right=integrate(-1,g,k,jac,jac?18:25,jac?96:128);
 console.log(jac?'box':'center',left.count,right.count);
 if(jac){
  if(left.U[0][0][0]<=15n*one || left.U[0][0][1]>=16n*one || right.U[0][0][0]<=0n || right.U[0][0][1]>=one)throw Error('waist');
  const p=[left,right].map(m=>add(m.U[2][0],mul(m.U[4][0],m.T[0])));
  if(p[0][0]<=33n*one||p[0][1]>=34n*one||p[1][0]<=-one||p[1][1]>=0n)throw Error("fourth mode");
  if(left.T[0][0]<=mm(-141)[0]||left.T[0][1]>=mm(-140)[1])throw Error("common axial value");
  console.log("fourth radial modes",p.map(out));
  console.log('first radial modes',out(left.U[0][0]),out(right.U[0][0]));
 }
 if(jac)return [[left.Y[1],z0,z0],[z0,right.Y[1],right.Y[2]],[left.T[1],neg(right.T[1]),neg(right.T[2])]];
 return [left.Y[0],right.Y[0],sub(left.T[0],right.T[0])];
}
let value=shots(false),J=shots(true);
console.log('residual',value.map(out),'Jacobian',J.map(row=>row.map(out)));
const S=[[-325,0,0],[ -9,3054,551],[ -15,-4896,935]].map(row=>row.map(t=>mm(t)));

for(let i=0;i<3;i++){
 let r=z0;
 for(let j=0;j<3;j++)r=sub(r,mul(S[i][j],value[j]));
 for(let j=0;j<3;j++){
  let a=i===j?uno:z0;
  for(let k=0;k<3;k++)a=sub(a,mul(S[i][k],J[k][j]));
  r=add(r,mul(a,[-rad[1],rad[1]]));
 }
 console.log(i,out(div(r,rad)));
 if(20n*r[0]<=-rad[0]||20n*r[1]>=rad[0])throw Error('no inclusion on '+i);
}
