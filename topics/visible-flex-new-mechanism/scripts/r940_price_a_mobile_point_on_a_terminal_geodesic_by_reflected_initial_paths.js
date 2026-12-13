'use strict';
const pi=3.141592653589793,B=2.005,b=1.002,F=2.01,L=2.946,P=1.444,H=1.9817,G=0.8325,h=.05;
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
const turns=[4.9319,4.9216,4.9079,4.8908,4.8703,4.8463,4.8189,4.7847,4.7436,4.6957,4.6375,4.5656,4.48,4.3738,4.2369,4.0555,3.7987];
const phi=1.70,m=S+b*phi,l=m-P-R*F,d=2.05,U=W-2*h;
const r0=.9989,N=1024,e=.00016,growth=root((1+e)/(1-e));
const M=growth*U,extra=(growth*growth-1)*U;
const q=W-h-d,transverse=q-turns[0]+extra;
const deviation2=((U+extra)**2-U*U)/4;
const mx=root(deviation2);
const correction=.5*deviation2*transverse**2/(P-mx)**3;
let upper=hypot(P,transverse)+correction+hypot(l,turns[16]-h);
for(let i=0;i<16;i++){
 const w=turns[i],dv=(turns[i+1]-w)/N;
 for(let j=1;j<=N;j++)upper+=hypot(dv,F*radial(w+j*dv)/(16*N));
}
const ex=P+D*sin(G)/G+L*cos(G),ey=D*(1-cos(G))/G+L*sin(G);
const s=sin(phi),c=-cos(phi),theta=.449;
function f(t){return t>pi/2?1+t-pi/2:1-cos(t);}
const early=r0*(2*f((d/r0+theta)/2)-f(theta));
const late=r0*(2*f(((M-d)/r0-theta)/2)-f(theta))-2*b;
const required=b+s*ex+c*(ey-b-Math.max(early,late))+r0*(pi/2-1);
const delta=required-growth*upper;
if(!(mx<.09&&extra<.00225&&transverse<.082&&Math.max(early,late)<1.271&&delta>.00015))throw Error('geodesic '+delta);
const up=x=>Math.ceil(1e8*x),down=x=>Math.floor(1e8*x);
console.log(JSON.stringify({growth:up(growth),transverse:up(transverse),mx:up(mx),correction:up(correction),early:up(early),late:up(late),required:down(required),upper:up(upper),expanded:up(growth*upper),delta:down(delta)}));