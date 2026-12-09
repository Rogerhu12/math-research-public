// Verify the local divisor frames on every true old-order generator at 19*59.
import assert from "node:assert/strict";

const m = 5;
const aux = [19, 59];
function local(q) {
  const mod = x => (x % q + q) % q;
  const f = (x, y=0) => [mod(x),mod(y)];
  const add = (a,b) => f(a[0]+b[0],a[1]+b[1]);
  const mul = (a,b) => f(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]);
  const bar = x => f(x[0],-x[1]);
  const norm = x => mul(x,bar(x))[0];
  const zero = x => x[0]===0 && x[1]===0;
  function inverse(x) {
    assert.notEqual(norm(x),0);
    let b=1;
    while(mod(b*norm(x))!==1) b++;
    return mul(f(b),bar(x));
  }
  const ray = x => mul(x,inverse(bar(x))).join(",");
  let epsilon=null, logs=null;
  for(let a=0;a<q;a++) for(let b=0;b<q;b++) {
    const x=f(a,b);
    if(epsilon===null && norm(x)===q-3) epsilon=x;
    if(logs!==null || zero(x)) continue;
    const table=new Map();
    let y=f(1);
    while(!table.has(ray(y))) {
      table.set(ray(y),table.size % m);
      y=mul(y,x);
    }
    if(table.size===q+1) logs=table;
  }
  assert.ok(epsilon && logs);
  const log=x=>logs.get(ray(x));
  const half=f((q+1)/2);
  function parts([a,c,b,d]) {return [mul(f(a,c),half),mul(f(b,d),half)];}
  function act(g,w) {
    const [x,y]=parts(g);
    return add(mul(x,w),mul(mul(epsilon,y),bar(w)));
  }
  function adj(g,w) {
    const [x,y]=parts(g);
    return add(mul(bar(x),w),mul(mul(f(-1),mul(epsilon,y)),bar(w)));
  }
  function image(g) {
    const u=act(g,f(1));
    return zero(u)?act(g,f(0,1)):u;
  }
  return {q,f,mul,bar,inverse,ray,log,epsilon,parts,act,adj,image};
}
function generators(n) {
  const result=[];
  const bound=Math.floor(Math.sqrt(4*n));
  const bBound=Math.floor(Math.sqrt(4*n/3));
  for(let a=-bound;a<=bound;a++) for(let c=-bound;c<=bound;c++) {
    for(let b=-bBound;b<=bBound;b++) {
      if((a-b)%2) continue;
      const d2=(4*n-a*a-c*c-3*b*b)/3;
      if(d2<0 || !Number.isInteger(Math.sqrt(d2))) continue;
      const root=Math.sqrt(d2);
      for(const d of new Set([root,-root])) if((c-d)%2===0) result.push([a,c,b,d]);
    }
  }
  return result;
}
const fields=aux.map(local);
const single=fields.map(F=>{
  const choices=new Map();
  for(const gamma of generators(F.q)) choices.set(F.ray(F.image(gamma)),gamma);
  assert.equal(choices.size,F.q+1);
  return choices;
});
const counts=new Map();
const frames=[0,0];
const two=generators(aux[0]*aux[1]);
for(const gamma of two) {
  const directions=fields.map(F=>F.image(gamma));
  const pair=fields.map((F,i)=>F.ray(directions[i]));
  const key=pair.join("|");
  counts.set(key,(counts.get(key)??0)+1);
  fields.forEach((F,i)=>{
    const [x,y]=F.parts(gamma);
    const u=directions[i];
    assert.equal((F.log(F.mul(x,y))+F.log(F.epsilon))%m,2*F.log(u)%m);
    const other=single[1-i].get(pair[1-i]);
    const newDirection=F.adj(other,u);
    const forward=F.act(other,newDirection);
    const ratio=F.mul(forward,F.inverse(F.bar(forward)));
    assert.equal(F.log(ratio),2*F.log(u)%m);
    frames[i]++;
  });
}
assert.equal(counts.size,1200);
assert.equal(two.length,14400);
assert.ok([...counts.values()].every(n=>n===12));
assert.deepEqual(frames,[14400,14400]);
console.log({aux,m,ideals:counts.size,generators:two.length,frames});
