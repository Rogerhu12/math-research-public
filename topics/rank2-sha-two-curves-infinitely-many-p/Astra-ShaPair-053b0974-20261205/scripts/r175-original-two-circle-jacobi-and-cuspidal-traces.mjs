// Recompute the finite-field factors of the original two-circle period at q=157.
const q = 157;
const p = 13;
const residue = (a, m = q) => ((a % m) + m) % m;
function power(a, exponent, modulus = q) {
  let value = 1;
  while (exponent > 0) {
    if (exponent % 2) value = residue(value * a, modulus);
    a = residue(a * a, modulus);
    exponent = Math.floor(exponent / 2);
  }
  return value;
}
function check(passed, label) {
  if (!passed) throw Error(label);
}
const inverse = Array.from({length:q}, (_, i) => power(i, q-2));
const root = new Map(Array.from({length:q}, (_, i) => [residue(i*i), i]));
const quadratic = x => !residue(x) ? 0 : root.has(residue(x)) ? 1 : -1;
let generator = 2;
while ([2,3,13].some(l => power(generator, (q-1)/l) === 1)) generator++;
const log = new Map;
for (let x=1, j=0; j<q-1; j++, x=residue(x*generator)) log.set(x,j);
const zero = () => Array(p).fill(0);
function addTerm(coefficients, exponent, value=1) {
  coefficients[residue(exponent,p)] += value;
}
function multiply(a,b) {
  const c=zero();
  for (let j=0;j<p;j++) for (let k=0;k<p;k++) addTerm(c,j+k,a[j]*b[k]);
  return c;
}
function sameAtNontrivial(a,b) {
  return a.every((v,i)=>v-b[i]===a[0]-b[0]);
}
function jacobi(a,b,quadraticOnFirst=false) {
  const coeffs=zero();
  for(let x=2;x<q;x++)
    addTerm(coeffs,a*log.get(x)+b*log.get(residue(1-x)),quadraticOnFirst?quadratic(x):1);
  return coeffs;
}
const D=2;
const d0=q-D;
check(quadratic(D)===-1,'nonsplit coordinate');
const inner=zero();
for(let y=1;y<q;y++) addTerm(inner,-2*log.get(residue(1+d0*y*y)));
const j2=jacobi(0,-2,true);
const predictedInner=j2.map((v,i)=>-v-(i===0?1:0));
check(sameAtNontrivial(inner,predictedInner),'entire nonzero residue sum');
const direct=zero();
for(let x=2;x<q;x++) for(let y=1;y<q;y++)
  addTerm(direct,2*log.get(x)-2*log.get(residue((x-1)**2+d0*y*y)));
check(sameAtNontrivial(direct,multiply(jacobi(2,-4),inner)),'open two-dimensional sum');
const slope=residue(-j2.reduce((acc,v,j)=>acc+v*j,0),p);
check(slope===residue(-4*log.get(2),p),'first Jacobi coefficient');
const torus=zero();
for(let t=1;t<q;t++) {
  const x=residue((1-t*t)*inverse[t]);
  if(x) addTerm(torus,2*log.get(x));
}
const a1=jacobi(-1,2),a2=jacobi(-1,2,true);
check(sameAtNontrivial(torus,a1.map((v,i)=>v+a2[i])),'original F rational torus sum');
check(residue(torus.reduce((a,b)=>a+b,0),p)===11,'toric Jacobi numerator unit');

// In T_n = F_(q^2)^*/F_q^*, label b+t0 by b and 1 by q.
const nonsplitIndex=(x,y)=>residue(y)?residue(x*inverse[residue(y)]):q;
function nonsplitProduct(b,c) {
  if(b===q)return c;
  if(c===q)return b;
  return nonsplitIndex(b*c+D,b+c);
}
let nonsplitLog;
for(let g=0;g<q;g++) {
  const logs=new Map;
  let u=q;
  while(!logs.has(u)){logs.set(u,logs.size);u=nonsplitProduct(u,g);}
  if(logs.size===q+1){nonsplitLog=logs;break;}
}
check(nonsplitLog.size===q+1,'nonsplit generator');
const nonsplitSqrt=Array.from({length:q},(_,j)=>root.has(j)?null:root.get(residue(j*inverse[D])));
const coeffs=Array(q+1).fill(0);
let scalar=0,unipotent=0,regularSplit=0;
for(let c=0;c<=q;c++) {
  if(c===1||c===q-1)continue;
  for(let a=1;a<q;a++) for(let b=0;b<=q;b++) {
    // u_c n_b diag(a,1); index q means the identity in either torus.
    let A=b===q?a:a*b, B=b===q?0:D, C=b===q?0:a, H=b===q?1:b;
    if(c!==q) [A,B,C,H]=[c*A+C,c*B+H,A+c*C,B+c*H];
    A=residue(A);B=residue(B);C=residue(C);H=residue(H);
    const tr=residue(A+H), disc=residue((A-H)**2+4*B*C);
    if(disc===0) {
      if(!B&&!C&&A===H){coeffs[0]+=q-1;scalar++;}
      else {coeffs[0]--;unipotent++;}
      continue;
    }
    if(nonsplitSqrt[disc]===null){regularSplit++;continue;}
    const index=nonsplitIndex(tr,nonsplitSqrt[disc]);
    const j=nonsplitLog.get(index);
    coeffs[j]--;coeffs[residue(-j,q+1)]--;
  }
}
const half=(q+1)/2;
const reduced=Array.from({length:half},(_,j)=>residue(coeffs[j]-coeffs[j+half],p));
const remainder=reduced.slice(0,half-1).map((v,j)=>residue(v-reduced[half-1]*(j%2?-1:1),p));
let trace=0;
for(let j=0;j<q+1;j++){
  const ramanujan=(j%half===0?half-1:-1)*(j%2?-1:1);
  trace+=coeffs[j]*ramanujan;
}
trace/=2;
check([scalar,unipotent,regularSplit,trace,remainder[0]].join(',')==='2,24352,1910210,26288,11','full positive cuspidal character trace');
check(residue(-trace*power(residue(q*(q+1),p),p-2,p),p)===p-1,'full unnormalized F-unit evaluation');
let order=1;
while(power(p,order,q+1)!==1)order++;
check(order===39,'two inverse conjugate factors');
const roots=[residue(11-6*5,p),residue(11+6*5,p)];
const triple=roots.map(x=>residue(-3*power(residue(x-1,p),3,p)*(x*x+x+1)*power(x,p-3,p),p));
check(triple.every(Boolean),'both genuine rational triple residues');
console.log(JSON.stringify({q,p,generator,slope,toricMass:torus.reduce((a,b)=>a+b,0),triple,scalar,unipotent,regularSplit,trace,cuspidalCoordinate:p-1,remainder:remainder[0],order}));
