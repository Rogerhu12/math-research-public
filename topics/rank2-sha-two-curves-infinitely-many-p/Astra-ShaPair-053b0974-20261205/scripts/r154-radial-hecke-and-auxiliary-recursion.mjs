// Direct ternary layers for the normalized weight-two q series.
// The study exponent in this test is 13, and 5 generates F_157^*.
const q=157, p=13, d=219, mod=(n,m)=>(n%m+m)%m, m0=[-5,5,-13];
const J=new Int16Array(q);
for(let j=0,x=1;j<q-1;j++,x=x*5%q)J[x]=j%p;
const eta=x=>[1,7].includes(mod(x,8))?1:-1;
const c=n=>n.reduce((s,x,i)=>eta(x)<0?s^(i+1):s,0);
const w=c=>c===0?3:-1;
const ag=[];
for(let A=-12;A<=12;A++)if(mod(A,4)===1)
for(let x=-12;x<=12;x+=2)for(let y=-12;y<=12;y+=2){
 const zz=Math.sqrt(q-A*A-x*x-y*y);
 if(!Number.isInteger(zz)||zz%2)continue;
 for(const z of new Set([zz,-zz])){
  const v=[x,y,z],R=Array.from({length:3},()=>Array(3).fill(0));
  for(let i=0;i<3;i++){
   for(let j=0;j<3;j++) R[i][j]=(i===j?2*A*A-q:0)+2*v[i]*v[j];
   R[i][(i+1)%3]+=2*A*v[(i+2)%3];R[i][(i+2)%3]-=2*A*v[(i+1)%3];
  }
  const h=v.reduce((t,e,j)=>(e/2)%2?t^(j+1):t,0);
  ag.push({R,h});
 }
}
function allTriples(k) {
 const M=d*k*k, out=[];
 for(let x=1;3*x*x<=M;x+=2)for(let y=x;x*x+2*y*y<=M;y+=2){
  const z=Math.sqrt(M-x*x-y*y);
  if(!Number.isInteger(z)||z<y)continue;
  const entries=new Map();
  for(const v of [[x,y,z],[x,z,y],[y,x,z],[y,z,x],[z,x,y],[z,y,x]])
   for(let i=0;i<8;++i){const n=v.map((t,j)=>i&(1<<j)?-t:t);entries.set(n.join(","),n);}
  out.push(...entries.values());
 }
 return out;
}
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
const cache=new Map(), first=[];
function output(input,save=false){
 let x=0,y=0,count=0;
 for(const n of input) for(const {R,h} of ag){
  const z=R.map(row=>mod(dot(row,n),8*q)),r=mod(dot(m0,z),q);
  if(!r){if(z.some(t=>t%q))throw Error("bad supposedly nilpotent row");continue;}
  let cc=c(z);x+=w(cc)*J[r];y+=w(cc^h)*J[r];count++;
  if(save)first.push(z);
 }
 return {x:mod(x*7,p),y:mod(y*7,p),count};
}
function firstLayer(k){
 if(!cache.has(k))cache.set(k,output(allTriples(k),k===1));
 return cache.get(k).x;
}
function leg(a,l){
 if(!mod(a,l))return 0;
 for(let j=1;j<l;j++)if(j*j%l===mod(a,l))return 1;
 return -1;
}
function char(n){
 let s=1;
 for(let l=3;l*l<=n;l+=2)while(n%l===0){s*=leg(-d,l);n/=l;}
 return n>1?s*leg(-d,n):s;
}
function coeff(k){
 let x=0;for(let t=1;t<=k;t++)if(k%t===0)x+=char(t)*firstLayer(k/t);
 return mod(x,p);
}
function al(l){
 let s=0;for(let x=0;x<l;x++)s-=leg(x*x*x-x,l);return s;
}
const init=coeff(1);if(init!==J[75]||cache.get(1).y!==0)throw Error("first");
for(const l of [3,5,7,13,17,73]){
 let x=coeff(l),e=al(l);if(x!==mod(e*init,p))throw Error("Hecke "+l);
 console.log(JSON.stringify({index:l,trace:e,coefficient:x}));
}
if(coeff(25)!==mod((al(5)**2-5)*init,p))throw Error("prime squared");
const second=output(first);
if(second.x!==mod(al(q)*init,p)||second.y!==mod(q*init,p)||
   second.count!==96*q*(q+1))throw Error("moving auxiliary prime");
console.log(JSON.stringify({q,first:cache.get(1),second}));
