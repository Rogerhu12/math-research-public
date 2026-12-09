// The physical q=157 old Hamilton flags and both residue-projective spheres.
const q=157, p=13, Q=q*q, m=p;
const mod=(x,n=p)=>((x%n)+n)%n;
function check(ok,label){if(!ok)throw Error(label);}
function power(x,n,d){
  let a=1;
  for(;n;n=Math.floor(n/2),x=mod(x*x,d))if(n%2)a=mod(a*x,d);
  return a;
}
const flags=[];
for(let a=-12;a<=12;a++){
  if(mod(a,4)!==1)continue;
  for(let b=-12;b<=12;b+=2)for(let c=-12;c<=12;c+=2)for(let e=-12;e<=12;e+=2){
    if(a*a+b*b+c*c+e*e!==q)continue;
    const bits=[b,c,e].map(t=>mod(t/2,2));
    const h=bits.reduce((u,v)=>u+v,0)===3?0:1+bits.indexOf(1);
    flags.push([1,2,3].map(z=>h===0||h===z?1:-1));
  }
}
check(flags.length===q+1,"complete primitive Hamilton flags");
const roots=[7,2];
const triple=[];
for(const x of roots){
  const xi=power(x,p-2,p);
  let sum=0;
  for(let l=0;l<flags.length;l++)for(let j=0;j<flags.length;j++){
    if(l===j)continue;
    for(let k=0;k<flags.length;k++){
      if(k===l||k===j)continue;
      sum+=(x*flags[l][0]-1)*(x*flags[j][1]-1)*(xi*flags[k][2]-1);
    }
  }
  const actual=mod(6*sum);
  const rhs=mod(6*power(mod(x-1),4,p)*mod(x*x+x+1)*xi*xi);
  check(actual===rhs && actual!==0,"three distinct rational flags");
  triple.push(actual);
}
let gen=2;
while([2,3,13].some(l=>power(gen,(q-1)/l,q)===1))gen++;
const logs=new Map();
for(let j=0,z=1;j<q-1;j++,z=mod(z*gen,q)) logs.set(z,j);
const norms=Array(m).fill(0),thirdOpen=Array(m).fill(0);
let closed=1; // the infinity flag
for(let x=0;x<q;x++)for(let y=0;y<q;y++){
  // z=x+y sqrt(2); real trace selects the complement of the third circle.
  if(x===0)closed++;
  else thirdOpen[mod(2*logs.get(x))]++;
  // In the diagonal M-chart the two deleted horizontal flags are zero,infinity.
  const norm=mod(x*x-2*y*y,q);
  if(x!==0||y!==0){
    check(norm!==0,"nonsplit base-field unit");
    norms[mod(logs.get(norm))]++;
  }
}
check(closed===q+1 && thirdOpen.every(n=>n===q*(q-1)/m),"actual third-circle open weights");
check(norms.every(n=>n===(Q-1)/m),"complete split M test with two flags deleted");
const tOrbit=new Set();
for(let u=1;u<q;u++)tOrbit.add(mod(11*u,q));
check(tOrbit.size===q-1&&!tOrbit.has(0),"rational T_V translates disjoint off the axes");
const aq=(11*11-6*6)*2;
const hilbertRoots=roots.map(x=>mod(x*x));
const horizontal=hilbertRoots.map(r=>mod(r*(Q-1)-(aq-2)));
const oppositeHorizontal=hilbertRoots.map(r=>mod(r*(aq-2)-(Q-1)));
check(aq===170 && horizontal.join(",")==="1,1","physical terminal-base reference after two horizontal terms");
check(oppositeHorizontal.join(",")==="3,9" && hilbertRoots.every((r,i)=>oppositeHorizontal[i]===mod(-r*horizontal[i])),"opposite orientation differs by the predicted unit");
check(mod((Q+1)**2-aq**2)===3,"nondegenerate two Hilbert old endpoints");
const factor=mod(power(mod(q*(q+1)*(q-1)/m),p-2,p));
check(factor===6 && power(2,(q-1)/p,q)===14,"integral coefficient multiplier and nonzero tame log of two");
console.log(JSON.stringify({q,p,rationalFlags:flags.length,triple,hilbertFlags:Q+1,thirdCircle:closed,thirdOpen:thirdOpen.reduce((a,b)=>a+b),splitM:norms.reduce((a,b)=>a+b),horizontal,oppositeHorizontal,coefficientMultiplier:factor,logTwo:mod(logs.get(2))}));
