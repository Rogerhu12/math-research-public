// Finite transforms and the nonsplit torus tangent at l=41 and p=5.
const l=41,p=5;
const mod=(x,m)=>(x%m+m)%m;
const jl=Array(l).fill(null);
let generator=0;
for (let g=2; g<l; ++g) {
  const powers=[]; let v=1;
  do { powers.push(v); v=v*g%l; } while(v!==1);
  if(powers.length!==l-1) continue;
  powers.forEach((u,i)=>{jl[u]=i%p;}); generator=g; break;
}
const j=x=>jl[mod(x,l)]??0;
const inv3=14;
const phases=(c,d)=>{
  const a=Array(l).fill(0);
  for(let u=0;u<l;++u) for(let v=0;v<l;++v) {
    const e=mod(u*d-v*c,l);
    a[e]=mod(a[e]+j(u*u+inv3*v*v),p);
  }
  return a;
};
const gauss=phases(0,2); // norm(D+Cs)/4=1, phase Trace(x)
let checks=0;
for(let c=0;c<l;++c) for(let d=0;d<l;++d){
  const a=phases(c,d), b=(c||d) ? gauss.slice() : Array(l).fill(0);
  if(c||d) b[0]+=j(d*d+3*c*c)-j(4);
  const diff=a.map((x,i)=>mod(x-b[i],p));
  if(diff.some(x=>x!==diff[0])) throw new Error('cyclotomic Fourier coefficient');
  ++checks;
}
const rows=[];
for(let x=0;x<l;++x) for(let y=1;y<l;++y) {
  const v=[];
  for(let a=0;a<l;++a) v.push(mod(j((x-a)**2+3*y*y)-j(y),p));
  v.push(mod(-j(y),p));
  if(mod(v.reduce((a,b)=>a+b),p)!==j(12)) throw new Error('constant row sum');
  rows.push([1,...v]);
}
let rank=0;
const inverses=[0,1,3,2,4];
for(let col=0;col<rows[0].length;++col){
  const pivot=rows.findIndex((r,i)=>i>=rank && r[col]!==0);
  if(pivot<0)continue;
  [rows[rank],rows[pivot]]=[rows[pivot],rows[rank]];
  const inv=inverses[rows[rank][col]];
  for(let k=col;k<rows[rank].length;++k) rows[rank][k]=rows[rank][k]*inv%p;
  for(let i=rank+1;i<rows.length;++i) {
    const z=rows[i][col];
    if(z) for(let k=col;k<rows[rank].length;++k) rows[i][k]=mod(rows[i][k]-z*rows[rank][k],p);
  }
  ++rank;
}
if(rank!==l+1) throw new Error('nonsplit tangent dimension');
console.log(JSON.stringify({l,p,generator,dualRows:checks,nonsplitPoints:rows.length,rank}));
