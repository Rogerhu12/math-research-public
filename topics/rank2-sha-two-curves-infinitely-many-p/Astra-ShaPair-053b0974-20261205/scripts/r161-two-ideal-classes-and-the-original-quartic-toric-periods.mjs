// R161. Quartic class labels, mixed 11 functionals, the primitive q=157
// angular matrix, and the actual Tian--Yuan--Zhang dyadic vector.
function mod(a, n) {
  return ((a % n) + n) % n;
}
function times(r, s) {
  const [a,b,c,d] = r, [e,f,g,h] = s;
  return [a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
          a*g+c*e+d*f-b*h, a*h+d*e+b*g-c*f];
}
const bar = g => [g[0], -g[1], -g[2], -g[3]];
const norm = g => g.reduce((sum, a) => sum+a*a, 0);
function rotate(g, m) {
  return times(times(bar(g), [0,...m]), g).slice(1).map(v=>v/norm(g));
}
function colour(m) {
  return m.reduce((sum,v,j)=>sum ^ ([3,5].includes(mod(v,8)) ? j+1 : 0), 0);
}
function oldColour(g, m) {
  return colour(times(times(g,[0,...m]),bar(g)).slice(1));
}
function assert(ok, name) {
  if (!ok) throw Error(name);
}
const pivot = [-5,5,-13], frames = [[1,0,0,0]];
for (const g of [[1,0,0,2],[1,2,0,0],[1,0,0,2]]) {
  frames.push(times(frames.at(-1),g));
}
const marks = new Map();
for (let t=0;t<4;t++) {
  const m = rotate(frames[t],pivot);
  for (let shift=0;shift<3;shift++) {
    for (const a of [-1,1]) for (const b of [-1,1]) {
      const v = [a*m[shift],b*m[(shift+1)%3],a*b*m[(shift+2)%3]];
      for (const half of [0,1]) {
        const w = v.map(x=>half ? -x : x);
        assert(!marks.has(String(w)),'distinct mark');
        marks.set(String(w),{m:w,c:colour(w),t:half ? mod(-t,4) : t,half});
      }
    }
  }
}
const end = [...marks.values()].filter(mark=>mark.half===1);
const counts = Array.from({length:4},()=>[0,0,0,0]);
for (const v of end) counts[v.t][v.c]++;
assert(String(counts)==='12,0,0,0,0,4,4,4,0,4,4,4,0,4,4,4','old classes');

// At each pivot use both integral norm-11 frames. Their ordinary class
// indices distinguish the two ideals at 11, which are inverse generators.
const lifts = [[[3,-1,1],[1,-3,1]],[[3,-1,-1],[1,-1,3]],
               [[1,3,-1],[1,-3,-1]],[[3,-1,1],[1,1,-3]]];
const paths = [frames,[],[]];
for (let t=0;t<4;t++) {
  for (const g of lifts[t]) {
    const step = times(frames[t],[0,...g]);
    const u = marks.get(String(rotate(step,pivot)));
    assert(u && !u.half,'mixed pivot');
    const dir = mod(u.t-t,4);
    assert(dir===1 || dir===3,'11 orientation');
    paths[dir===1 ? 1 : 2][t]=step;
  }
}
function endpointKey(m,h) {
  const shape = m.map(Math.abs).sort((a,b)=>a-b).join('.');
  return 'F/'+shape+'/'+(h ? Math.abs(m[h-1]) : 0);
}
function compare(rows,expected,name) {
  assert(JSON.stringify(rows)===JSON.stringify(expected),name);
}
for (const path of paths.slice(1)) {
  for (let alpha=0;alpha<4;alpha++) for (let sector=0;sector<4;sector++) {
    const ledger = new Map();
    function record(key, mag, power) {
      const v = ledger.get(key) || [0,0], component = power%2;
      v[component] += (power<2 ? mag : -mag);
      ledger.set(key,v);
    }
    for (const g of path) {
      const u = marks.get(String(rotate(g,pivot)));
      for (const v of end) {
        const power=mod(sector*u.t+alpha*(u.t+v.t),4);
        for (let h=0;h<4;h++) {
          const weight = h===oldColour(g,v.m) ? 3 : -1;
          record('L/'+Number(h!==0),weight,power);
          record(endpointKey(u.m,h),weight,power);
          record(endpointKey(v.m,h),weight,power);
        }
      }
    }
    assert([...ledger.values()].every(v=>v[0]===0 && v[1]===0),'mixed functional');
  }
}
const q=157, p=13, d=219, log=Array(q).fill(-1);
for (let a=1,e=0;e<q-1;e++,a=a*5%q) log[a]=e;
function J(a) {
  const v=log[mod(a,q)];
  assert(v>=0,'angle on a unit');
  return v%p;
}
const betas=[];
for(let a=-13;a<=13;a++) for(let b=-12;b<=12;b+=2) {
  if(mod(a,4)!==1) continue;
  for(let c=-12;c<=12;c+=2) for(let e=-12;e<=12;e+=2) {
    if(norm([a,b,c,e])===q) betas.push([a,b,c,e]);
  }
}
assert(betas.length===q+1,'normalized q rows');
const zeta=[1,5,12,8], projected=[];
for (const path of paths) {
  const matrix=[];
  for (let alpha=0;alpha<4;alpha++) {
    const moments = path.map(g=>{
      const u=marks.get(String(rotate(g,pivot)));
      let moment=0;
      for (const v of end) for (const beta of betas) {
        const n=times(times(bar(beta),[0,...v.m]),beta).slice(1);
        const r=n.reduce((s,x,i)=>s+x*u.m[i],0), A=(d*q-r)/2;
        assert(A>0 && Number.isInteger(A) && A%2===1,'actual odd half');
        const weight=oldColour(g,n)===0 ? 3 : -1;
        moment+=weight*zeta[mod(alpha*(u.t+v.t),4)]*J(A);
      }
      return mod(moment,p);
    });
    matrix.push([0,1,2,3].map(sector=>{
      let sum=0;
      for(let t=0;t<4;t++) {
        const u=marks.get(String(rotate(path[t],pivot)));
        sum+=moments[t]*zeta[mod(sector*u.t,4)];
      }
      return mod(10*sum,p); // 1/4 modulo 13
    }));
  }
  projected.push(matrix);
}
compare(projected[0], [[0,2,2,2],[0,12,0,2],[11,12,2,12],[0,2,0,12]], 'angular matrix');
assert(projected.slice(1).flat(2).every(x=>x===0),'mixed q check');

// Exact arithmetic: every number in the Hurwitz calculation has
// denominator a power of 2 and all numerators are small integers.
const hu=[];
for(let i=0;i<4;i++) for(const a of [-1,1]) {
  const h=[0,0,0,0]; h[i]=a;hu.push(h);
}
for(let s=0;s<16;s++) hu.push([0,1,2,3].map(i=>(s>>i)&1 ? 0.5 : -0.5));
const deltas=[[1,-1,0],[1,1,0],[0,1,-1],[0,1,1],[-1,0,1],[1,0,1]];
function inHurwitz(v) {
  return v.every(Number.isInteger) || v.every(x=>Number.isInteger(x-0.5));
}
function basisValue(v,D) {
  const ans=new Set();
  for(const u of hu) {
    let z=times(bar(u),v); z[0]-=1; z=z.map(x=>x/2);
    if(!inHurwitz(z)) continue;
    const trace=-D.reduce((sum,x,j)=>sum+x*z[j+1],0);
    assert(Number.isInteger(trace),'integral trace');
    ans.add((-1)**mod(trace,2));
  }
  assert(ans.size===1,'independent Hurwitz unit lift');
  return [...ans][0];
}
const torus=[], om=[0.5,-2.5,2.5,-6.5];
for(let a=0;a<4;a++) for(let b=0;b<4;b++) if(a%2||b%2) {
  const u=om.map(x=>x*b); u[0]+=a; torus.push(u);
}
const f=v=>[1,3,4].reduce((sum,i)=>sum+basisValue(v,deltas[i]),0);
for(let i=0;i<2;i++) for(let j=0;j<2;j++) for(let k=0;k<2;k++) {
  const v=[1+k,2*i+k,2*j+k,k];
  for(const u of torus) assert(f(times(v,u))===f(v),'dyadic toric invariant');
}
const sums=frames.map(g=>deltas.map(D=>
  torus.reduce((n,e)=>n+basisValue(times(bar(g),e),D),0)));
compare(sums, [12,-4,-4,-4].map(a=>[0,a,0,a,a,0]),'period matrix');
compare(frames.map(g=>f(bar(g))),[3,-1,-1,-1],'primitive test vector');
console.log(JSON.stringify({rows:betas.length, projected:projected[0], oldUnitSums:sums}));
