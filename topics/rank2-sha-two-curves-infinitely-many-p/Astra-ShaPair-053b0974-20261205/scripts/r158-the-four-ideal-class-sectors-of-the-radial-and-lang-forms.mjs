// Finite dyadic stabilizer and the actual split-5 geodesic.
const mod=(x,l)=>(x%l+l)%l, eta=x=>[1,7].includes(mod(x,8))?1:-1;
const mul=(r,s)=>[
 r[0]*s[0]-r[1]*s[1]-r[2]*s[2]-r[3]*s[3],
 r[0]*s[1]+r[1]*s[0]+r[2]*s[3]-r[3]*s[2],
 r[0]*s[2]+r[2]*s[0]+r[3]*s[1]-r[1]*s[3],
 r[0]*s[3]+r[3]*s[0]+r[1]*s[2]-r[2]*s[1]
];
const bar=g=>g.map((x,j)=>j?-x:x), m=[0,-5,5,-13];
const chain=[[1,0,0,2],[1,2,0,0],[1,0,0,2],[1,2,0,0]];
const all=[[1,0,0,0]];
for(const g of chain)all.push(mul(all[all.length-1],g));
const frames=all.map((G,t)=>mul(mul(bar(G),m),G).map(x=>x/(5**t)));
const labels=all.map(G=>G.slice(1).reduce((v,x,j)=>v^(mod(x/2,2)?j+1:0),0));
if(String(labels)!=="0,3,2,1,0" ||
 String(frames)!=="0,-5,5,-13,0,7,1,-13,0,7,-11,7,0,-13,1,7,0,-13,5,-5")
 throw Error("oriented pivot chain");
for(const G of all)if(G.every(x=>x%5===0))throw Error("backtracking lattice");

const oldWeight=(X,Y)=>{const norm=X*X+X*Y+55*Y*Y,r=2*norm-1;
 const x=r-2*X,y=2*X+2*Y-r,z=r+4*X+2*Y;
 return eta(x)*eta(y)+eta(x)*eta(z)+eta(y)*eta(z);};
const units=[];for(let x=0;x<4;x++)for(let y=0;y<4;y++)
 if((x*x+x*y+55*y*y)%2 && oldWeight(x,y)===3)units.push([x,y]);
if(String(units)!=="2,1,3,0,3,3")throw Error("old dyadic orbit");
for(let x=0;x<8;x++)for(let y=0;y<8;y++){
 const val=oldWeight(x,y);
 for(const [a,b] of [[1,0],[2,3],[1,1]]) // three cube roots of unity mod 4
   if(oldWeight(a*x-55*b*y,b*x+(a+b)*y)!==val)
     throw Error("missing dyadic invariance");
}

const q=157,p=13,I=28,d=219, log=Array(q).fill(-1);
for(let e=0,u=1;e<156;e++,u=mod(5*u,q))log[u]=e;
const J=n=>{const e=log[mod(n,q)];if(e<0)throw Error("zero angular numerator");return e%p;};
const inverse=n=>{let u=1;for(let i=0;i<155;i++)u=mod(n*u,q);return u;};
const chi=n=>{const x=mod(n,q);return x?(-1)**log[x]:0;};
const zp=mod((14973-37440*I)*inverse(mod(121*d,q)),q);
const zm=mod((14973+37440*I)*inverse(mod(121*d,q)),q);
function target([x,y,z]){
 x=mod(x,q);y=mod(y,q);
 const g=u=>mod(mod(x*x+y*y,q)**2-4*mod(u*u,q)*mod(x*x,q)*mod(y*y,q),q);
 return -chi(x*y)*(J(g(zp))-J(g(zm)));
}
const WS=all.map(()=>0),LS=all.map(()=>0);let count=0;
const K=219*q*q, bound=Math.floor(Math.sqrt(K)),squares=new Map();
for(let x=1;x<=bound;x+=2)squares.set(x*x,x);
for(let x=1;3*x*x<=K;x+=2)for(let y=x;x*x+2*y*y<=K;y+=2){
 const z=squares.get(K-x*x-y*y);if(z===undefined||z<y||!(x%q||y%q||z%q))continue;
 const orbit=new Set();
 for(const s of [[x,y,z],[y,z,x],[z,x,y],[y,x,z],[x,z,y],[z,y,x]])
  for(let j=0;j<8;j++)orbit.add(s.map((u,k)=>j&(1<<k)?-u:u).join(","));
 for(const v of orbit){
  const nPrime=[0,...v.split(",").map(Number)];count++;
  for(let t=0;t<5;t++){
   const G=all[t],r=frames[t].reduce((vv,s,j)=>vv+s*nPrime[j],0);
   // Scalar (5^t)^-1 drops from all the pair characters and target quotients.
   const nOld=mul(mul(G,nPrime),bar(G)).slice(1);
   const [a,b,c]=nOld.map(eta);
   WS[t]+=(a*b+a*c+b*c)*J(r);
   LS[t]+=target(nOld);
  }
 }
}
const W=WS.map(v=>mod(v*7,p)), L=LS.map(v=>mod(v,p));
if(count!==15168||String(W)!=="6,11,11,11,6"||!L.every(v=>v===J(108)))
 throw Error("original marked series");
console.log(JSON.stringify({q,count,pivots:frames.map(x=>x.slice(1)),labels,W,L}));

const n11cases=[[[3,-1,1],[1,-3,1]],[[3,-1,-1],[1,-1,3]],[[1,3,-1],[1,-3,-1]],[[3,-1,1],[1,1,-3]]];
for(let t=0;t<4;t++)for(const v of n11cases[t]){
 const g=[0,...v],G=mul(all[t],g);
 if(mul(mul(bar(g),frames[t]),g).some(x=>x%11!==0))throw Error("invalid 11 branch");
 let sum=0;
 for(let j=0;j<8;j++){
  const e=[0,...[0,1,2].map(k=>j&(1<<k)?-1:1)];
  const [x,y,z]=mul(mul(G,e),bar(G)).slice(1).map(eta);
  sum+=x*y+y*z+z*x;
 }
 if(sum)throw Error("nonzero mixed 5,11 comparison");
}
