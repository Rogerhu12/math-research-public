'use strict';
const pi=3.141592653589793,B=2.011,b=1.005,F=2.02,L=3.115,P=1.554,H=1.765,G=0.9,h=.05;
const R=B+b,r=B-b,D=B*F,S=P+D+L,T=S+b*F,Mi=S-b*F,Q=pi*b,W=2*H+Q,A=W/2;
function root(x) {
  const y = Math.sqrt(x);
  if (!(y >= 0 && Math.abs(y*y-x) <= 2e-14*(1+x))) throw Error('root');
  return y;
}
function hypot(x,y,z=0) { return root(x*x+y*y+z*z); }
function trig(x,m) {
  if (!(x >= -1e-9 && x <= 5.17)) throw Error('angle');
  let a = m ? x : 1, value = a;
  for (let j=2+m;j<=36+m;j+=2) {
    a *= -x*x/(j*(j-1));
    value += a;
  }
  return value;
}
const sin = x=>trig(x,1), cos = x=>trig(x,0);


const radial=v=>B+b*cos(Math.min(pi,Math.max(0,(v-H)/b)));
const turns=[4.9454,4.9133,4.8811,4.8490,4.8136,4.7782,4.7396,4.6978,4.6495,4.5949,4.5337,4.4630,4.3793,4.2796,4.1574,3.9998,3.7843];
const l=2.905,m=P+R*F+l,d=1.30,q=W-h-d,phi=(m-S)/b;
const r0=.995, N=256;
let upper=hypot(P,q-turns[0])+hypot(l,turns[16]-h);
for(let i=0;i<16;i++){
 const w=turns[i],dv=(turns[i+1]-w)/N;
 for(let j=1;j<=N;j++)upper+=hypot(dv,F*radial(w+j*dv)/(16*N));
}
const ex=P+D*sin(G)/G+L*cos(G),ey=D*(1-cos(G))/G+L*sin(G);
const s=sin(phi),c=-cos(phi),e=.0064;
const growth=root((1+e)/(1-e)),reach=x=>r0*(1-cos(x/r0));
const needed=g=>b+s*ex+c*(ey-b-reach(g*d))+r0*(pi/2-1);
const margin=needed(growth)-growth*upper;
if(!(upper<8.911&&phi>pi/2&&growth*d<1.31&&margin>.0003))throw Error('gate '+[upper,margin]);
console.log(JSON.stringify({upper:Math.ceil(1e7*upper),growth:Math.ceil(1e7*growth),unitNeed:Math.floor(1e7*needed(1)),expandedNeed:Math.floor(1e7*needed(growth)),margin:Math.floor(1e7*margin)}));