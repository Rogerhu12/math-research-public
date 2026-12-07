// Arithmetic in Q(sqrt(-3)). A tuple [a,b,c] represents (a+b*delta)/c.
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b];}return a;}
function K(a,b=0,c=1){a=BigInt(a);b=BigInt(b);c=BigInt(c);if(!c)throw Error("zero denominator");if(c<0n){a=-a;b=-b;c=-c;}const d=gcd(gcd(a,b),c);return [a/d,b/d,c/d];}
const kadd=([a,b,c],[d,e,f])=>K(a*f+d*c,b*f+e*c,c*f);
const kneg=([a,b,c])=>K(-a,-b,c);
const ksub=(x,y)=>kadd(x,kneg(y));
const kmul=([a,b,c],[d,e,f])=>K(a*d-3n*b*e,a*e+b*d,c*f);
const kinv=([a,b,c])=>K(c*a,-c*b,a*a+3n*b*b);
const kdiv=(x,y)=>kmul(x,kinv(y));
const kconj=([a,b,c])=>K(a,-b,c);
const kz=k=>k[0]===0n&&k[1]===0n;
const keq=(a,b)=>kz(ksub(a,b));
const kpow=(x,n)=>n===0?K(1):kmul(x,kpow(x,n-1));
const ksum=xs=>xs.reduce(kadd,K(0));
const ks=x=>"("+x[0]+"+"+x[1]+"d)/"+x[2];
const addp=(a,b)=>Array.from({length:Math.max(a.length,b.length)},(_,i)=>kadd(a[i]||K(0),b[i]||K(0)));
const scalep=(a,s)=>a.map(x=>kmul(x,s));
function mulp(a,b){if(!a.length||!b.length)return [];const p=Array.from({length:a.length+b.length-1},()=>K(0));for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)p[i+j]=kadd(p[i+j],kmul(a[i],b[j]));return p;}
function trim(p){while(p.length&&kz(p[p.length-1]))p.pop();return p;}
function divp(a,b){let r=trim(a.slice());const den=trim(b.slice());if(!den.length)throw Error("divide by zero");const q=Array.from({length:Math.max(0,r.length-den.length+1)},()=>K(0));while(r.length>=den.length){const j=r.length-den.length,c=kdiv(r.at(-1),den.at(-1));q[j]=c;for(let i=0;i<den.length;i++)r[i+j]=ksub(r[i+j],kmul(c,den[i]));trim(r);}return [trim(q),r];}
const rem=(a,b)=>divp(a,b)[1];
function invp(a,f){let u=trim(a.slice()),v=f,s=[K(1)],t=[];while(v.length){const [q,r]=divp(u,v);[u,v]=[v,r];[s,t]=[t,addp(s,scalep(mulp(q,t),K(-1)))];}if(u.length!==1)throw Error("not invertible");return rem(scalep(s,kinv(u[0])),f);}
function trace(a,f){const deriv=f.slice(1).map((c,i)=>kmul(c,K(i+1)));const r=rem(mulp(rem(a,f),deriv),f);return r[f.length-2]||K(0);}
const one=K(1),zero=K(0),d=K(0,1),lambda=K(2,1),bar=kconj(lambda),L=kmul(lambda,lambda),a=K(2,6,7),aa=kconj(a);
function N(a){return [kadd(kmul(K(7),kmul(a,a)),kmul(K(24),a)),kadd(kmul(K(28),a),K(12)),one];}
function lift(p){let v=Array.from({length:3*(p.length-1)+1},()=>zero);p.forEach((e,i)=>v[3*i]=e);return v;}
const V=[kneg(a),zero,zero,one],W=[kneg(aa),zero,zero,one],NX=lift(N(a)),NB=lift(N(aa));

function pp(a,n,f){if(n===0)return [one];let b=[one];for(let j=0;j<n;j++)b=rem(mulp(b,a),f);return b;}
const targets=[1,2,3,4,5,6], samples=[];
for(const v of targets){
 const f=addp([zero,...NX],scalep(mulp(V,V),kneg(kmul(K(v),L))));const frac=(aa,bb)=>rem(mulp(aa,invp(bb,f)),f);
 const xb=frac([zero,...NB],scalep(mulp(W,W),kconj(L))),D=frac(scalep(W,kdiv(bar,lambda)),V);
 const powers=pp(D,26,f);
 samples.push(Array.from({length:5},(_,j)=>trace(rem(mulp(powers,pp(xb,1+3*j,f)),f),f)));
}

const candidates = [
  [one,[K(16,0,7),K(12,0,7),K(3,0,7),one,zero]],
  [one,[K(4992,0,7),K(-7904,0,7),K(-7800,0,7),zero,one]],
  [K(-1),[-128,-32,888,64,1].map(x=>K(x))],
  [K(-1,1,2),[256,1120,96,-38,1].map(x=>K(x))],
  [K(1,-1,2),[-1280,-1760,-1056,154,1].map(x=>K(x))]
];
for (const [relative,coeffs] of candidates) {
  const eigenvalue=kmul(kneg(lambda),relative);
  for (let i=0;i<targets.length;i++) {
    const atTarget=ksum(coeffs.map((t,j)=>kmul(t,kpow(K(targets[i]),1+3*j))));
    const traced=ksum(coeffs.map((t,j)=>kmul(t,samples[i][j])));
    if(!keq(traced,kmul(eigenvalue,atTarget))) throw Error("eigenvalue at target "+targets[i]);
  }
}
console.log("Five degree-26 eigenvectors verified on six full degree-seven fibers.");
