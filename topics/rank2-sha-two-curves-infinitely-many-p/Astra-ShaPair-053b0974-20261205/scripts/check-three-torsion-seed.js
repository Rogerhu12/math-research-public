"use strict";
// Run with node check-primitive-jets.js. All integer products are below 2^53.
function check(d,p,I,data) {
  const N=4*d,n=d+1;
  function mod(x) { x%=p; return x<0 ? x+p : x; }
  function pow(x,k) {
    let y=1;
    for (;k;k=Math.floor(k/2)) {if(k%2) y=mod(y*x);x=mod(x*x);}
    return y;
  }
  function need(ok) {if (!ok) throw Error("certificate failure");}
  for(let t=2;t*t<=p;t++) need(p%t!==0);
  need(mod(I*I)===p-1);
  const inv=new Int32Array(p),root=new Int32Array(p).fill(-1);
  inv[1]=1;
  for(let k=2;k<p;k++) inv[k]=p-mod(Math.floor(p/k)*inv[p%k]);
  for(let k=p-1;k>=0;k--) root[mod(k*k)]=k;
  const neg=P=>P && [P[0],mod(-P[1])];
  const ip=P=>P && [mod(-P[0]),mod(I*P[1])];
  function add(P,Q) {
    if(!P) return Q;
    if(!Q) return P;
    const [x,y]=P,[u,v]=Q;
    if(x===u && mod(y+v)===0) return null;
    const s=x===u ? mod((3*mod(x*x)-1)*inv[mod(2*y)]) : mod((v-y)*inv[mod(u-x)]);
    const z=mod(s*s-x-u);
    return [z,mod(s*(x-z)-y)];
  }
  function times(k,P) {
    if(k<0) return neg(times(-k,P));
    let S=null;
    for(;k;k=Math.floor(k/2)) {if(k%2) S=add(S,P);P=add(P,P);}
    return S;
  }
  const cm=(a,b,P)=>add(times(a,P),times(b,ip(P)));
  function on(P) {let [x,y]=P;return mod(y*y-x*mod(x*x)+x)===0;}
  function roots(T,h) {return Array.from({length:(h-1)/2},(_,k)=>times(k+1,T)[0]);}
  function g(rs,x) {return rs.reduce((t,u)=>mod(t*(x-u)),1);}
  const basis=Array(n);
  function insert(r) {
    for(let j=0;j<n;j++) if(r[j]) {
      let c=r[j],b=basis[j];
      if(!b) {
        let u=inv[c];
        for(let k=j;k<n;k++) r[k]=mod(r[k]*u);
        basis[j]=r;return;
      }
      for(let k=j;k<n;k++) r[k]=mod(r[k]-c*b[k]);
    }
  }
  const ranks=[];
  for(const [a,b,T,S] of data) {
    const h=a*a+b*b,ar=mod(a+b*I),br=mod(a-b*I);
    need(on(T)&&on(S)&&!cm(a,b,T)&&!cm(a,-b,S));
    const Ts=Array.from({length:h},(_,k)=>times(k,T));
    const gs=roots(T,h),gb=roots(S,h);
    let leg=1;
    for(let j=0;j<(h-1)/2;j++) leg=leg*(d%h)%h;
    need(leg===1 || leg===h-1);
    const hlambda=mod(h*(leg===1 ? 1 : -1)*inv[br]);
    let count=0;
    for(let x=2;x<p && count<n+12;x++) {
      let y=root[mod(x*mod(x*x)-x)];
      if(y<0) continue;
      const P=[x,y],A=cm(a,b,P);
      if(!A) continue;
      let z=mod(A[0]*A[0]),v=mod(-hlambda),r=new Int32Array(n);
      for(let j=0;j<n;j++) {r[j]=v;v=mod(v*z);}
      let good=true;
      for(const t of Ts) {
        let Y=add(P,t),W=Y && cm(a,-b,Y);
        if(!W) {good=false;break;}
        let ga=g(gs,Y[0]),gc=g(gb,Y[0]);
        if(!ga || !gc) {good=false;break;}
        let ratio=mod(mod(br*inv[ar])*mod(gc*inv[ga]));
        z=mod(W[0]*W[0]);v=pow(ratio,N);
        for(let j=0;j<n;j++) {r[j]=mod(r[j]+v);v=mod(v*z);}
      }
      if(good) {insert(r);count++;}
    }
    need(count===n+12);ranks.push(basis.filter(Boolean).length);
  }
  need(ranks[1]===d && !basis[d-1]);
  const c=new Int32Array(n);c[d-1]=1;
  for(let j=d;j>=0;j--) if(basis[j]) {
    for(let k=j+1;k<n;k++) c[j]=mod(c[j]-basis[j][k]*c[k]);
  }
  need(c[d]===0 && c.every((x,j)=>x===c[d-j]));
  const val=(arr,z)=>arr.reduceRight((a,b)=>mod(a*z+b),0);
  const deriv=arr=>arr.slice(1).map((x,j)=>mod(x*(j+1)));
  const cp=deriv(c);
  need([0,1,-1].every(z=>val(c,z)===0));
  need(val(cp,0)===1 && val(cp,1)===0);
  const out=[d,p,...ranks,val(deriv(cp),1),val(cp,-1)];
  need(out.join(",")===(d===137 ? "137,547601,135,137,503665,344525" : "219,67601,208,219,45541,7061"));
  return {out,c:Array.from(c),p};
}
const jets=[
  check(137,547601,740,[
    [-1,2,[396127,320505],[526452,247737]],
    [-1,6,[314713,493497],[178471,39866]]]),
  check(219,67601,260,[
    [-1,2,[2093,40018],[61102,17478]],
    [3,2,[2146,62387],[1141,58785]]])
];
console.log(JSON.stringify(jets.map(x=>x.out)));
for(const z of jets) {
 const p=z.p, mod=x=>((x%p)+p)%p;
 function pow(x,k){let y=1;for(;k;k=Math.floor(k/2),x=mod(x*x))if(k%2)y=mod(y*x);return y;}
 function trim(a){while(a.length&&a[a.length-1]===0)a.pop();return a;}
 function rem(a,b){a=[...a];let iv=pow(b[b.length-1],p-2);while(a.length>=b.length){let c=mod(a[a.length-1]*iv),j=a.length-b.length;for(let k=0;k<b.length;k++)a[j+k]=mod(a[j+k]-c*b[k]);trim(a);}return a;}
 const Q=[p-1,p-6,3], remainder=rem(z.c,Q);let a=z.c,b=Q;
 while(b.length){let c=rem(a,b);a=b;b=c;}
 const expected=z.out[0]===137?"423126,359027":"";
 if(remainder.join(",")!==expected)throw Error("wrong three-torsion remainder");
 if(a.length-1!==(z.out[0]===137?0:2))throw Error("wrong gcd degree");
 console.log(JSON.stringify({d:z.out[0],p,remainder,gcd:a}));
}
