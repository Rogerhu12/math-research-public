'use strict';

// The constants in bounds() use analytic inequalities. Quadrature only draws
// the material curves in sector(), straightSide() and trumpet().
const half = Math.PI / 6, Q = Math.PI / 2;
const b = 1.6, R = .65, L = 1.56, sideMass = .0001;
const capFlat = .004, endAngle = .0001, endMass = .0001;
const bendRadius = .70, bendRamp = .005, lip = .01;

function integrate(f, a, z, panels=128) {
  if (a === z) return 0;
  let sum = f(a)+f(z);
  for (let j=1;j<panels;j++) sum += (j%2?4:2)*f(a+(z-a)*j/panels);
  return sum*(z-a)/(3*panels);
}
function cornerMass(theta, f) {
  return sideMass/Math.sqrt(half)*integrate(t => f(half-t*t),
    Math.sqrt(Math.max(0,half-theta)), Math.sqrt(half));
}
const cornerShift=(1+b+cornerMass(half,u=>Math.sin(half-u)))/Math.cos(half);
function gamma(phi) {
  const t=Math.abs(phi), s=Math.sign(phi);
  const h=cornerShift*Math.cos(t)-b-cornerMass(t,u=>Math.sin(t-u));
  const hp=s*(-cornerShift*Math.sin(t)-cornerMass(t,u=>Math.cos(t-u)));
  const theta=Math.PI/3+phi;
  return [h*Math.cos(theta)-hp*Math.sin(theta), h*Math.sin(theta)+hp*Math.cos(theta)];
}
function meridianMass(theta, f) {
  if (theta<=Q-endAngle) return 0;
  return endMass/endAngle*integrate(t => (2*Math.sqrt(endAngle)-2*t)*f(Q-t*t),
    Math.sqrt(Math.max(0,Q-theta)),Math.sqrt(endAngle));
}
function cross(alpha) {
  const A=Math.abs(alpha);
  const width=capFlat+Math.cos(A)+meridianMass(Q,Math.sin)-meridianMass(A,Math.sin);
  const z=Math.sign(alpha)*(Math.sin(A)+meridianMass(A,Math.cos));
  return [width,z];
}
function rotate(p,i) {
  const c=Math.cos(2*Math.PI*i/3),s=Math.sin(2*Math.PI*i/3);
  return [c*p[0]-s*p[1],s*p[0]+c*p[1],p[2]];
}
function sector(i,alpha,phi) {
  const g=gamma(phi),[w,z]=cross(alpha);
  return rotate([w*g[0],w*g[1],z],i);
}
function straightSide(i,alpha,u,sign=1) {
  const [w,z]=cross(alpha);
  return rotate([u,sign*w,z],i);
}
const bendLength=bendRadius*Q+bendRamp;
function angle(s) {
  if (s<=bendRamp) return s*s/(2*bendRadius*bendRamp);
  if (s<=bendLength-bendRamp) return (s-bendRamp/2)/bendRadius;
  return Q-(bendLength-s)**2/(2*bendRadius*bendRamp);
}
function bend(s,f) {
  const cuts=[0,bendRamp,bendLength-bendRamp,bendLength];
  let value=0;
  for(let k=1;k<cuts.length;k++) {
    const last=Math.min(cuts[k],s);
    if(last>cuts[k-1]) value+=integrate(l=>f(angle(l)),cuts[k-1],last);
  }
  return value;
}
// Signed cross section half, outward normal (sign*cos alpha, sin alpha).
function trumpet(i,alpha,s,sign=1,lipExtension=0) {
  const [w,z]=cross(alpha), radial=bend(s,Math.sin)+lipExtension;
  return rotate([L+bend(s,Math.cos),sign*(w+radial*Math.cos(alpha)),
    z+radial*Math.sin(alpha)],i);
}
// Fill each top/bottom flat cross segment with p in [-capFlat,capFlat].
function trumpetFlat(i,p,top,s,lipExtension=0) {
  const radial=bend(s,Math.sin)+lipExtension;
  return rotate([L+bend(s,Math.cos),p,top*(cross(Q)[1]+radial)],i);
}
function bounds() {
  const c=(1+b+sideMass)/Math.cos(half), h=c-b, hp=c/2+sideMass;
  const radial=1+capFlat+2*endMass, B=bendRadius+2*bendRamp;
  const U=L+B, mouth=radial+B+lip;
  return {R,L,h,hp,normalHeightMargin:1-R*h,
    arcMargin:b-R*(1+hp*hp/(1+R)),
    poleArcMargin:b*capFlat-R*endAngle*(1+hp*hp),
    centralRayLimit:hp*radial, crossRadius:radial,
    distinctSpokeOppositeCenters:Math.sqrt(3)*L-radial-lip-R/2,
    rawDiameter:2*Math.hypot(U,mouth),
    initialInteriorBallHull:2*R+2*Math.hypot(U-R,mouth)};
}
if(require.main===module) {
  const q=bounds();
  if(!(q.normalHeightMargin>.088 && q.arcMargin>.062 && q.poleArcMargin>.0061 &&
      q.centralRayLimit<L && q.distinctSpokeOppositeCenters>1.3627 &&
      q.rawDiameter<5.70115 && q.initialInteriorBallHull<6.03172)) throw Error('failed bound');
  console.log(JSON.stringify(q,null,2));
}
module.exports={R,L,half,Q,capFlat,lip,bendLength,gamma,cross,sector,straightSide,trumpet,trumpetFlat,bounds};
