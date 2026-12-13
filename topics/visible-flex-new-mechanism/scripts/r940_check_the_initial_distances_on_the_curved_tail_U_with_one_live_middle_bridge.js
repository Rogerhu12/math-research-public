'use strict';
const pi=3.141592653589793;
const B=2.09,b=1.05,P=1.21,E=P,k=.04,F=1.82,L=2.55,h=.095,R=B+b,r=B-b,T=F+k*L;
const A=250, t=.0054, h0=.10, cut=1.45, RL=1/k+b, rl=1/k-b;
const ao=k*L*RL, ai=k*L*rl, Mo=P+R*F+ao+E, Mi=P+r*F+ai+E;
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

const a=(b-A*(1-cos(t)))/cos(t),g=h0+(A-a)*sin(t),W=2*(cut+a*(pi/2-t));
function z(v) {
  if (v>W/2) return -z(W-v);
  if (v<=cut) return b-A*(1-cos(Math.max(0,(v-h0)/A)));
  return a*cos(t+(v-cut)/a);
}
function height(v) {
  if (v>W/2) return height(W-v);
  if (v<h0) return v;
  if (v<=cut) return h0+A*sin((v-h0)/A);
  return g+a*sin(t+(v-cut)/a);
}
function radius(v){return B+z(v);}
function place(m,q,S){
  const D=S-B,C=1/k+D;
  let x=0,y=-D,ang=0;
  for (const [len,rad] of [[P,0],[q*k*L*C,C],[S*F,S],[(1-q)*k*L*C,C],[E,0]]) {
    const d=Math.min(len,m);
    if (!rad) { x+=d*cos(ang);y+=d*sin(ang); }
    else {
      const th=ang+d/rad;
      x+=rad*(sin(th)-sin(ang));
      y+=rad*(cos(ang)-cos(th));
      ang=th;
    }
    m-=d;
  }
  return [x,y,ang];
}
function rimCheck(n) {
  let least = 1e3;
  const l=W/n, f=Array.from({length:n+1},(_,i)=>z(i*l));
  const S=2*P+B*F+L,[u,v]=place(S,1,B);
  for(let i=0;i<=n;i++)for(let j=0;j<=n;j++){
    const x=u+f[i]*sin(T), y=v+f[j]-f[i]*cos(T);
    const same=hypot(x,y,height(i*l)-height(j*l)),opp=hypot(x,y,height(i*l)+height(j*l));
    least=Math.min(least,hypot(Mi,l*(2*n-i-j))-opp);
    for(let a=Math.max(i,j);a<=n;a++){
      const long=S+T*f[a];
      least=Math.min(least,hypot(long,l*(2*a-i-j))-same,hypot(long,l*(2*a-Math.abs(i-j)))-opp);
    }
  }
  return least;
}
function wallCheck(n) {
  let least = 1e3;
  const u=Mo/n, v=Mi/n;
  const initial = Array.from({length:n+1},(_,i)=>i*u-2*b*place(i*u,0,R)[2]);
  const lengths = initial.map(t=>Float64Array.from(initial,(_,j)=>hypot(W-2*h,t-j*v)));
  for (let j1=0;j1<=n;j1++) {
    const c = j1/n;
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
  let least=1e3;
  const pos=[0,1].map(c=>Array.from({length:n+1},(_,i)=>place(i*Mo/n,c,R)));
  const shift=pos[0].map((_,i)=>b-z(cut+(W-cut)*i/n));
  for(let i=0;i<=n;i++)for(let j=0;j<=i;j++){
    let upper=0;
    for(const p of pos) upper=Math.max(upper,hypot(p[i][0]-p[j][0],p[i][1]-p[j][1],2*h));
    for(let a=0;a<=n;a++){
      const delta=(i-j)*Mo/n-shift[a]*(pos[0][i][2]-pos[0][j][2]);
      least=Math.min(least,hypot(delta,2*(cut-h+(W-cut)*a/n))-upper);
    }
  }
  return least;
}

const gaps = [rimCheck(128),wallCheck(128),outerCheck(128)];
if (!(gaps[0]>.28 && gaps[1]>.41 && gaps[2]>.69)) throw Error('grid '+gaps);

let innerBoxes=0,innerLeaves=0,innerLow=1e3;
const MiN=1<<18;
function innerBox(i,j,l,d) {
  innerBoxes++;
  const lo=(W-h-cut)*l/MiN+cut, hi=(W-h-cut)*(l+d)/MiN+cut;
  const a=i*k*L/MiN, f=j*F/MiN;
  const s=b-z(lo), y=height(lo)-h;
  const S=(lo-h)*(lo-h)-s*s-y*y;
  const x=P+(rl-r)*sin(a)+r*sin(a+f);
  const v=(rl-r)*(1-cos(a))+r*(1-cos(a+f));
  const m=P+rl*a+r*f;
  const C=m*m-x*x-v*v;
  const a1=(i+d)*k*L/MiN,f1=(j+d)*F/MiN;
  const v1=(rl-r)*(1-cos(a1))+r*(1-cos(a1+f1));
  const margin=S+C-2*(b-z(hi))*v1;
  if (margin>3e-7) {
    innerLeaves++;
    innerLow=Math.min(innerLow,margin);
    return;
  }
  if (d===1) throw Error('inner: '+[lo,a,f,C,S,margin,innerBoxes]);
  for(const e of [0,d/2])for(const p of [0,d/2])for(const q of [0,d/2])innerBox(i+e,j+p,l+q,d/2);
}
innerBox(0,0,0,MiN);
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
  const [x,y] = place(m,1,R);
  return hypot(x,y+z(v),height(v)-h);
}
let boxes=0, leaves=0, low=100;
function splitBound(A,D,x,y) {
  if (x*D>=A*y) return hypot(A,x)+hypot(D,y);
  return hypot(A+D,x+y);
}
function box(pre,i,j,k,d) {
  if ((k+d)*step < cut-h-1e-8) return;
  boxes++;
  const start = pre ? P+R*F : P, size = (pre?ao+E:R*F)/n;
  const m0=start+i*size, mid=m0+size*d/2, vc=h+(j+d/2)*step;
  const target = terminal(mid,vc)+(size+step)*d/2;
  const f = pre?(ao+E)*i/n:0, a = pre?F:F*i/n, q=k+d;
  const U=f-(R-radii[q])*Math.min(f,ao)/RL,V=a*radii[q];
  const A=U+V, u=k*step, u2=Math.max(0,u-(j+d)*step);
  let lower = hypot(A+P,Math.max(j,2*k-j-d)*step);
  const late=pre?splitBound(U,P+V,u,u2):1e3;
  lower=Math.max(lower,splitBound(A,P,u,u2));
  for (let j1=0; j1<scales.length && lower-target <= .001 && late-target>.001;j1++) {
    const {t,G} = setUp(q,j1);
    const g1 = pre?leg(U,0,0,G,q):G[0];
    const g2 = leg(P,j,j+d,G,q);
    lower = Math.max(lower,Math.min(late,g1+g2+a*t-2*G[k]));
  }
  if (lower-target>.001) { leaves++; low=Math.min(low,lower-target); return; }
  if (d===1) throw Error('unpaid '+[pre,i,j,k,mid,vc,u+h,lower-target,late-target,boxes,packets]);
  for (const a of [0,d/2]) for (const b of [0,d/2]) for (const c of [0,d/2])
    box(pre,i+a,j+b,k+c,d/2);
}
box(false,0,0,0,n);
box(true,0,0,0,n);
console.log(JSON.stringify({gaps1e5:gaps.map(x=>Math.floor(x*1e5)),innerBoxes,innerLeaves,innerLow1e9:Math.floor(1e9*innerLow),n,boxes,leaves,packets,low1e6:Math.floor(1e6*low)}));
