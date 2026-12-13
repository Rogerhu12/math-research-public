'use strict';
// One quarter of the long, inward-turning U. All grids include their endpoints.
const pi = 3.141592653589793;
const B = 2.24, b = 1.01, H = 1.30, E = 1.24, P = 1.29, L = 2.20, turn = 1.95;
const h = .10, R = B+b, r = B-b, ell = E+L, end = P+L, W = 2*H+b*pi;
const Mo = P+ell+R*turn, Mi = P+ell+r*turn;
function root(x) {
  const y = Math.sqrt(x);
  if (!(y >= 0 && Math.abs(y*y-x) <= 2e-14*(1+x))) throw Error('root');
  return y;
}
function hypot(x,y,z=0) { return root(x*x+y*y+z*z); }
function trig(x,m) {
  if (!(x >= -1e-9 && x <= pi+1e-9)) throw Error('angle');
  let a = m ? x : 1, value = a;
  for (let j=2+m;j<=24+m;j+=2) {
    a *= -x*x/(j*(j-1));
    value += a;
  }
  return value;
}
const sin = x=>trig(x,1), cos = x=>trig(x,0);
const st = sin(turn), ct = cos(turn);
function angle(v) { return Math.min(pi,Math.max(0,(v-H)/b)); }
function radius(v) { return B+b*cos(angle(v)); }
function height(v) { return Math.min(v,H,W-v)+b*sin(angle(v)); }
function place(m,c,S) {
  const t = Math.max(0,m-c), a = Math.min(turn,t/S), e = Math.max(0,t-S*turn);
  return [Math.min(c,m)+S*sin(a)+e*ct, B-S*cos(a)+e*st];
}
function rimCheck(n) {
  let least = 1e3;
  const l = W/n, z = Array.from({length:n+1},(_,k)=>radius(k*l));
  for (let i=0;i<=n;i++) for (let j=0;j<=n;j++) {
    const x = end+z[i]*st+E*ct, y = z[j]-z[i]*ct+E*st;
    const same = hypot(x,y,height(i*l)-height(j*l));
    const opp = hypot(x,y,height(i*l)+height(j*l));
    least = Math.min(least,hypot(ell+P+r*turn,l*(2*n-i-j))-opp);
    for (let k=Math.max(i,j);k<=n;k++) {
      const long = ell+P+turn*z[k];
      least = Math.min(least,hypot(long,l*(2*k-i-j))-same,
                         hypot(long,l*(2*k-Math.abs(i-j)))-opp);
    }
  }
  return least;
}
function wallCheck(n) {
  let least = 1e3;
  const u=Mo/n, v=Mi/n;
  const initial = Array.from({length:n+1},(_,i)=>i*u-2*b*Math.max(0,Math.min(turn,(i*u-P)/R)));
  const lengths = initial.map(t=>Float64Array.from(initial,(_,j)=>hypot(W-2*h,t-j*v)));
  for (let k=0;k<=n;k++) {
    const c = P+L*k/n;
    const inner = initial.map((_,j)=>place(j*v,c,r));
    for (let i=0;i<=n;i++) {
      const [x,y] = place(i*u,c,R);
      for (let j=0;j<=n;j++) {
        least = Math.min(least,lengths[i][j]-hypot(x-inner[j][0],y-inner[j][1],2*h));
      }
    }
  }
  return least;
}
function outerCheck(n) {
  let least = 1e3;
  const pos = [P,end].map(c=>Array.from({length:n+1},(_,i)=>place(i*Mo/n,c,R)));
  const ang = pos[0].map((_,i)=>Math.max(0,Math.min(turn,(i*Mo/n-P)/R)));
  const shift = pos[0].map((_,k)=>b*(1-cos(pi*k/n)));
  for (let i=0;i<=n;i++) for (let j=0;j<=i;j++) {
    let upper = 0;
    for (const p of pos) upper = Math.max(upper,hypot(p[i][0]-p[j][0],p[i][1]-p[j][1],2*h));
    for (let k=0;k<=n;k++) {
      const delta = (i-j)*Mo/n-shift[k]*(ang[i]-ang[j]);
      least = Math.min(least,hypot(delta,2*(H-h+b*pi*k/n))-upper);
    }
  }
  return least;
}
const gaps = [rimCheck(96), wallCheck(320), outerCheck(96)];
if (!(gaps[0]>.4 && gaps[1]>.075 && gaps[2]>.55)) throw Error('grid '+gaps);

// From the outer wall edge to the middle section, through the bend.
const n = 4096, step = (W-2*h)/n;
const radii = Array.from({length:n+1},(_,i)=>radius(h+i*step));
const scales = [1,.97,.915,.87,.82,.75,.70,.6,.5,.4,.3,.2,.1,.988,.946,.933,.899,
 .887,.86,.84,.8,.78,.725,.66,.55,.475,.45,.35,.25,.15,.05,0];
const tables = new Map();
let packets = 0;
function setUp(k,j) {
  const key = j+scales.length*k;
  if (tables.has(key)) return tables.get(key);
  const t = scales[j]*radii[k], G = new Float64Array(k+1);
  let slope = 0;
  for (let a=k;a>0;a--) {
    const x = t/radii[a];
    slope = Math.max(slope,root(Math.max(0,1-x*x)));
    G[a-1] = G[a]+step*slope;
  }
  const val = {t,G};
  if (tables.size>3000) tables.clear();
  tables.set(key,val); packets++;
  return val;
}
function leg(length,lo,hi,G,k) {
  function cost(u) { return G[u]+hypot(length,Math.max(0,u-hi,lo-u)*step); }
  let l=0, r=k;
  while (r>l+1) {
    const m = (r+l)>>1;
    if (cost(m)<cost(m+1)) r=m;
    else l=m;
  }
  const best = cost(l)<cost(r)?l:r;
  const y = cost(best);
  if ((best && cost(best-1)<y-1e-10) || (best<k && cost(best+1)<y-1e-10))
    throw Error('nonconvex minimum');
  return y-step;
}
function terminal(m,v) {
  const [x,z] = place(m,end,R);
  return hypot(x,z+radius(v)-B,height(v)-h);
}
let boxes=0, leaves=0, low=100;
function box(pre,i,j,k,d) {
  if ((k+d)*step < H-h-1e-8) return;
  boxes++;
  const start = pre ? P+R*turn : P, size = (pre?ell:R*turn)/n;
  const m0=start+i*size, mid=m0+size*d/2, vc=h+(j+d/2)*step;
  const target = terminal(mid,vc)+(size+step)*d/2;
  const f = pre?ell*i/n:0, a = pre?turn:turn*i/n, q=k+d;
  const A=f+a*radii[q], z=k*step, z2=Math.max(0,z-(j+d)*step);
  let lower = hypot(A+P,Math.max(j,2*k-j-d)*step);
  if (z*P >= A*z2) lower = Math.max(lower,hypot(A,z)+hypot(P,z2));
  for (let j1=0; j1<scales.length && lower-target <= .002;j1++) {
    const {t,G} = setUp(q,j1);
    const g1 = pre?leg(f,0,0,G,q):G[0];
    const g2 = leg(P,j,j+d,G,q);
    lower = Math.max(lower,g1+g2+a*t-2*G[k]);
  }
  if (lower-target>.002) { leaves++; low=Math.min(low,lower-target); return; }
  if (d===1) throw Error('unpaid '+[pre,i,j,k,lower-target]);
  for (const a of [0,d/2]) for (const b of [0,d/2]) for (const c of [0,d/2])
    box(pre,i+a,j+b,k+c,d/2);
}
box(false,0,0,0,n);
box(true,0,0,0,n);
console.log(JSON.stringify({grid100000:gaps.map(x=>Math.floor(x*1e5)),n,boxes,leaves,packets,minimum100000:Math.floor(1e5*low)}));
