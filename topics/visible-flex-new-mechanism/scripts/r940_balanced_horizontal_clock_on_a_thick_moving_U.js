'use strict';

// Geometry of the actual regular closed level and its material flow.
// Q is the average of (-v-w)_+^2 for w/eta of density 30u^2(1-u)^2.
const a=2.05, b=1, H=5.12, last=.04, W=.70, eta=1e-10;
const omega=(H-last)/a;
function profile(v) {
  if(v>=0) return [0,0,0];
  if(v<=-eta) return [v*v+eta*v+2*eta*eta/7,2*v+eta,2];
  const s=-v/eta;
  return [eta*eta*s**5*(1-s+2*s*s/7),
          -eta*s**4*(5-6*s+2*s*s),
          s**3*(20-30*s+12*s*s)];
}
function legHeight(t,x) {
  const h=H+(last-H)*t;
  return x<0 ? h : 2*H-h;
}
function level(t,x,y,z) {
  const q=profile(W-Math.abs(z))[0];
  if(y<0) return (Math.hypot(x,Math.sqrt(profile(y)[0]))-a)**2+q;
  return (Math.abs(x)-a)**2+profile(legHeight(t,x)-y)[0]+q;
}
function velocity(t,x,y) {
  if(y<0) return [-omega*profile(y)[1]/2,omega*x,0];
  return [omega*profile(legHeight(t,x)-y)[1]/2,omega*x,0];
}
function shearCoefficient(t,x,y) {
  const v=y<0?y:legHeight(t,x)-y;
  return omega*(1-profile(v)[2]/2);
}
function flow(p,time,steps=4096) {
  // Fourth-order Runge--Kutta for visualization, not for the proof.
  let [x,y,z]=p;
  const ds=time/steps;
  for(let i=0;i<steps;i++){
    const t=i*ds, k1=velocity(t,x,y);
    const k2=velocity(t+ds/2,x+ds*k1[0]/2,y+ds*k1[1]/2);
    const k3=velocity(t+ds/2,x+ds*k2[0]/2,y+ds*k2[1]/2);
    const k4=velocity(t+ds,x+ds*k3[0],y+ds*k3[1]);
    x+=ds*(k1[0]+2*k2[0]+2*k3[0]+k4[0])/6;
    y+=ds*(k1[1]+2*k2[1]+2*k3[1]+k4[1])/6;
  }
  return [x,y,z];
}
function trig(x,odd) {
  if(Math.abs(x)>3.142) throw Error('angle range');
  let term=odd?x:1,sum=term;
  for(let j=odd?3:2;j<=41;j+=2) {term*=-x*x/((j-1)*j);sum+=term;}
  return sum;
}
function squareRootUpper(x) {const s=Math.sqrt(x)+1e-10;if(s*s<x+1e-12)throw Error('root upper');return s;}
function squareRootLower(x) {const s=Math.sqrt(x)-1e-10;if(s*s>x-1e-12)throw Error('root lower');return s;}
function bounds() {
  const P=4*H+2*Math.PI*(a+b), R=a+b, So=2*H+Math.PI*R;
  const si=.47*P, sj=.04*P;
  const p0=[R,si-H-Math.PI*R], q0=[-R,H-sj];
  const t1=si+omega-So, t2=(sj+omega-last)/R;
  if(!(t1>.1 && t1<3 && t2>0 && t2<3))throw Error('marks left their specified arcs');
  const p1=[a+trig(t1,false),2*H-last+trig(t1,true)];
  const q1=[-R*trig(t2,false),-R*trig(t2,true)];
  const sqd=(p,q)=>(p[0]-q[0])**2+(p[1]-q[1])**2;
  const d0=squareRootUpper(sqd(p0,q0))+2e-8, d1=squareRootLower(sqd(p1,q1))-2e-8;
  const diam=(l,upper)=>{
    const root=upper?squareRootUpper:squareRootLower;
    return 2*b+root((a+root(a*a+l*l))**2+4*W*W);
  };
  const upper=diam(H,true)+1e-7, lower=diam(2*H-last,false)-1e-7;
  if(!(upper<9.694 && lower>14.532 && (d1-d0)/2>4.167 && (lower-upper)/2>2.419))
    throw Error('strict window');
  return {initialDiameterUpper:upper,finalDiameterLower:lower,initialChordUpper:d0,
          finalChordLower:d1,materialLower:(d1-d0)/2,unmarkedLower:(lower-upper)/2};
}
if(typeof require!=='undefined'&&require.main===module)console.log(JSON.stringify(bounds()));
if(typeof module!=='undefined')module.exports={profile,level,velocity,shearCoefficient,flow,bounds};