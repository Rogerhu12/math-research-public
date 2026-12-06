"use strict";
// R1979 exact finite algebra certificate. No external packages.
const PHI = (() => {

const assert=(x,m)=>{if(!x)throw Error(m)};
const add=(a,b)=>{let c=new Map(a);for(const [i,v]of b)c.set(i,(c.get(i)||0n)+v);for(const[i,v]of c)if(v===0n)c.delete(i);return c};
const scale=(a,b)=>new Map([...a].map(([i,v])=>[i,v*b]).filter(([i,v])=>v!==0n));
function multiply(a,b,lo,hi){let c=new Map();for(const[i,v]of a)for(const[j,w]of b)if(i+j>=lo&&i+j<=hi)c.set(i+j,(c.get(i+j)||0n)+v*w);for(const[i,v]of c)if(v===0n)c.delete(i);return c}
function tSeries(max){
const n=Math.ceil((max+1)/2), prod=Array(n+1).fill(0n);prod[0]=1n;
for(let j=1;j<=n;j++){let q=prod.slice();let bin=1n;for(let r=1;r*j<=n;r++){bin=bin*BigInt(r+11)/BigInt(r);for(let k=0;k+r*j<=n;k++)q[k+r*j]+=prod[k]*bin;}for(let k=0;k<=n;k++)prod[k]=q[k];}
const sig=Array(n+1).fill(0n);for(let d=1;d<=n;d++)for(let k=d;k<=n;k+=d)sig[k]+=BigInt(d)**5n;
const out=new Map();for(let k=0;k<=n;k++){let c=prod[k];for(let j=1;j<=k;j++)c-=504n*sig[j]*prod[k-j];if(2*k-1<=max&&c)out.set(2*k-1,c);}return out;
}
function phi(l){
 const H=100,lo=-100, max=l*H+l+1,t=tSeries(max);
 const smallT=new Map([...t].filter(([i])=>i<=H));
 const largeT=new Map([...t].map(([i,v])=>[l*i,v]).filter(([i])=>i<=H));
 const ps=[null];let rpow=new Map([[0,1n]]),lpow=new Map([[0,1n]]);
 for(let k=1;k<=l+1;k++){
  rpow=multiply(rpow,t,-l-1,max);lpow=multiply(lpow,largeT,lo,H);
  const tr=new Map();for(const[i,v]of rpow)if(i%l===0&&i/l<=H)tr.set(i/l,BigInt(l)*v);
  ps[k]=add(lpow,tr);
 }
 const es=[new Map([[0,1n]])];
 for(let k=1;k<=l+1;k++){
  let e=new Map();for(let j=1;j<=k;j++)e=add(e,scale(multiply(es[k-j],ps[j],lo,H),j%2?1n:-1n));
  for(const[i,v]of e){if(i>H-l*(k-1)){e.delete(i);continue;}assert(v%BigInt(k)===0n,"Newton divisibility "+l+","+k+","+i);e.set(i,v/BigInt(k));}es.push(e);
 }
 const tp=[new Map([[0,1n]])];for(let j=1;j<=l+1;j++)tp.push(multiply(tp[j-1],smallT,lo,H));
 const rows=[];
 for(let u=0;u<=l+1;u++){
  let f=scale(es[l+1-u],(l+1-u)%2?-1n:1n);const row=Array(l+2).fill(0n);
  for(let j=l+1;j>=0;j--){const c=f.get(-j)||0n;row[j]=c;f=add(f,scale(tp[j],-c));}
  for(const[i,v]of f)if(i<=30&&i>=lo)assert(v===0n,"nonzero residual "+l+","+u+","+i);
  rows.push(row.map(String));
 }
 return rows;
}
return {phi3:phi(3),phi5:phi(5)};

})();
const ROWS = ((PHI) => {

const phi3=PHI.phi3.map(r=>r.map(BigInt)), phi5=PHI.phi5.map(r=>r.map(BigInt));
const cyclo={3:[1n,1n,1n],4:[1n,0n,1n],6:[1n,-1n,1n],12:[1n,0n,-1n,0n,1n]};
const gcd=(a,b)=>{while(b){[a,b]=[b,a%b];}return a<0n?-a:a};
function ring(n){
const f=cyclo[n],d=f.length-1;
const norm=a=>{a=a.slice();while(a.length>d){let k=a.length-1,v=a.pop();for(let i=0;i<d;i++)a[k-d+i]=(a[k-d+i]||0n)-v*f[i];}while(a.length<d)a.push(0n);return a};
const add=(a,b)=>norm(Array.from({length:d},(_,i)=>(a[i]||0n)+(b[i]||0n)));
const scale=(a,z)=>a.map(x=>x*z);
const mul=(a,b)=>{let c=Array(2*d-1).fill(0n);for(let i=0;i<d;i++)for(let j=0;j<d;j++)c[i+j]+=a[i]*b[j];return norm(c)};
const one=norm([1n]), x=norm([0n,1n]);
const pow=(a,k)=>{let b=one;while(k){if(k%2)b=mul(b,a);a=mul(a,a);k=Math.floor(k/2);}return b};
return{d,one,x,norm,add,scale,mul,pow};
}
function det(a){a=a.map(r=>r.slice());const n=a.length;let z=1n,sgn=1n;for(let k=0;k<n-1;k++){let r=k;while(r<n&&a[r][k]===0n)r++;if(r===n)return 0n;if(r!==k){[a[k],a[r]]=[a[r],a[k]];sgn=-sgn;}const pivot=a[k][k];for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){let q=a[i][j]*pivot-a[i][k]*a[k][j];if(q%z)throw Error("Bareiss nonintegral");a[i][j]=q/z;}for(let i=k+1;i<n;i++)a[i][k]=0n;z=pivot;}return sgn*a[n-1][n-1];}
function normvalue(phi,A,n){
const R=ring(n),deg=phi.length-1,P=Array(deg+1).fill(0n);
for(let i=0;i<=deg;i++)for(let j=0;j<phi[i].length;j++)if(phi[i][j]){if((i+j)%2)throw Error("parity");P[i]+=phi[i][j]*A**BigInt((i+j)/2);}
const plus=R.add(R.one,R.x),minus=R.add(R.one,R.scale(R.x,-1n));
let hp=R.norm([]),hm=R.norm([]);
for(let i=0;i<=deg;i++){const term=R.scale(R.mul(R.pow(plus,i),R.pow(minus,deg-i)),P[i]);hp=R.add(hp,term);hm=R.add(hm,R.scale(term,i%2?-1n:1n));}
const a=R.add(R.pow(hp,12),R.scale(R.pow(hm,12),-1n));
const cols=[];for(let j=0;j<R.d;j++)cols.push(R.mul(a,R.pow(R.x,j)));
const ans=det(Array.from({length:R.d},(_,i)=>cols.map(c=>c[i])));
return ans<0n?-ans:ans;
}
const cases=[[7,-3375n],[11,-32768n],[19,-884736n],[43,-884736000n],[67,-147197952000n],[163,-262537412640768000n]];
const rows=[];
for(const [D,j]of cases)for(const n of [3,4,6,12]){
 const n3=normvalue(phi3,j-1728n,n),n5=normvalue(phi5,j-1728n,n);let g=gcd(n3,n5),r=g;const factors=[];
 for(let q=2n;q<=1000n;q++){let e=0;while(r%q===0n){r/=q;e++;}if(e)factors.push([Number(q),e]);}
 if(r!==1n)throw Error("incomplete factor "+D+","+n+","+r);
 rows.push({D,n,factors,norm3:n3.toString(),norm5:n5.toString(),gcd:g.toString()});
}
return rows;

})(PHI);
const finite = ((PHIS, ROWS) => {

const mod=(x,p)=>((x%p)+p)%p;
const pow=(a,e,p)=>{let b=1;a=mod(a,p);while(e){if(e%2)b=b*a%p;a=a*a%p;e=Math.floor(e/2);}return b;};
const leg=(a,p)=>{a=mod(a,p);if(!a)return 0;return pow(a,(p-1)/2,p)===1?1:-1;};
const js={7:-3375n,11:-32768n,19:-884736n,43:-884736000n,67:-147197952000n,163:-262537412640768000n};
const out=[],checks=[];
for(const row of ROWS){
 const {D,n}=row;
 for(const[p]of row.factors){
  if(p<=37||(p+1)%n||leg(-D,p)!==1)continue;
  let w=2;while(leg(w,p)!==-1)w++;
  const add=(a,b)=>[mod(a[0]+b[0],p),mod(a[1]+b[1],p)];
  const neg=a=>[mod(-a[0],p),mod(-a[1],p)];
  const mul=(a,b)=>[mod(a[0]*b[0]+w*a[1]*b[1],p),mod(a[0]*b[1]+a[1]*b[0],p)];
  const inv=a=>{const z=pow(a[0]*a[0]-w*a[1]*a[1],p-2,p);return[mod(a[0]*z,p),mod(-a[1]*z,p)];};
  const pw=(a,k)=>{let b=[1,0];while(k){if(k%2)b=mul(b,a);a=mul(a,a);k=Math.floor(k/2);}return b;};
  const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
  const one=[1,0],A=mod(Number((js[D]-1728n)%BigInt(p)),p);
  if(!A)throw Error("split CM A zero "+D+","+p);
  const poly=PHI=>PHI.map((r,i)=>r.reduce((s,c,j)=>{c=BigInt(c);if(!c)return s;if((i+j)%2)throw Error("parity");return mod(s+Number(c%BigInt(p))*pow(A,(i+j)/2,p),p);},0));
  const p3=poly(PHIS.phi3),p5=poly(PHIS.phi5);
  const evalP=(cs,u)=>{let a=[0,0];for(let i=cs.length-1;i>=0;i--)a=add(mul(a,u),[cs[i],0]);return a;};
  const hits=new Map();let countOrder=0;
  for(let v=1;v<p;v++){
   const u=[0,v],xi=mul(add(u,[-1,0]),inv(add(u,[1,0])));
   if(!eq(pw(xi,n),one))continue;
   let exact=true;for(let d=1;d<n;d++)if(n%d===0&&eq(pw(xi,d),one)){exact=false;break;}
   if(!exact)continue;countOrder++;
   let pass=true;
   for(const cs of[p3,p5]){const z=evalP(cs,u),zb=evalP(cs,neg(u));if(eq(z,[0,0])||eq(zb,[0,0])||!eq(pw(z,12),pw(zb,12))){pass=false;break;}}
   if(!pass)continue;
   const j=mod(1728+A*w*v*v,p);if(j===0||j===1728%p)continue;
   const c=mod(j*pow(j-1728,p-2,p),p);let ap=0;for(let x=0;x<p;x++)ap-=leg(x*x%p*x-3*c*x-2*c,p);
   hits.set(j,{D,p,n,j,ap});
  }
  checks.push({D,p,n,orderRoots:countOrder,hitCount:hits.size});out.push(...hits.values());
 }
}
return {checks,hits:out};

})(PHI, ROWS);
console.log(JSON.stringify({phi: PHI, factors: ROWS.map(({D,n,factors})=>({D,n,factors})), finite}, null, 2));
if (finite.hits.some(x=>x.ap===0)) throw new Error("Unresolved supersingular candidate");
