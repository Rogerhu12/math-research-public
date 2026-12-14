'use strict';

// Lengths are in units of the offset radius. The planar frame is
// T=(sin(theta),-cos(theta)), n=(cos(theta),sin(theta)).
const pi = 3.141592653589793;
function trig(x, cosine) {
  if (Math.abs(x) > 3.15) throw Error('Taylor range');
  let term = cosine ? 1 : x, sum = term;
  for (let j = cosine ? 2 : 3; j <= 47; j += 2) {
    term *= -x*x/((j-1)*j);
    sum += term;
  }
  return sum;
}
function curve(theta, count) {
  const pieces = [[0,.06],[1/2.1,.105],[-1/2.1,4.515],
                  [theta/(3.05*pi-theta),3.05*pi-theta],[0,3.50]];
  const points = [[0,0]];
  let heading = 0, x = 0, y = 0;
  for (const [k,length] of pieces) {
    for (let j=1; j<=count; j++) {
      const s=length*j/count, t=heading+k*s;
      points.push(k ? [x+(trig(heading,true)-trig(t,true))/k,
                       y+(trig(heading,false)-trig(t,false))/k]
                    : [x+s*trig(heading,false),y-s*trig(heading,true)]);
    }
    [x,y]=points[points.length-1];
    heading += k*length;
  }
  return {points,x,y,heading};
}
function gate() {
  const n=1024, k=1/2.1, U=Math.sqrt(pi/2), du=U/n;
  let lower=0,upper=0;
  for(let j=0;j<=n;j++) {
    const u=du*j, x=u*u;
    const sinc=j ? trig(x,false)/x : 1;
    const val=2/Math.sqrt(k*sinc*(1-k*trig(x,false)));
    if (j<n) lower+=du*val;
    if (j>0) upper+=du*val;
  }
  return [lower-1e-7,upper+1e-7];
}
function price() {
  const n=640, initial=curve(pi,n), last=curve(.8,1);
  let maximum=0;
  for(const [x,y] of initial.points)
    for(const [a,b] of initial.points)
      maximum=Math.max(maximum,(x-a)**2+(y-b)**2);
  // Each arclength cell is at most 2.05*pi/n, and each endpoint
  // is within one half-cell of a sample.
  const coreUpper=Math.sqrt(maximum)+2.05*pi/n+1e-7;
  const diameterUpper=2+Math.hypot(coreUpper,1)+1e-7;
  const firstChord=Math.hypot(initial.x,initial.y);
  const lastChord=Math.hypot(last.x,last.y);
  const opposingLength=.06+1.1*.05+3.10*2.15+1.05*pi+3.50;
  const opposingChord=Math.hypot(last.x+trig(last.heading,true)-1,
                                 last.y+trig(last.heading,false));
  const a=(opposingChord-1e-7)**2,b=(opposingLength+1e-7)**2;
  return {diameterUpper,firstChord,lastChord,
          markedLower:(lastChord-firstChord)/2-1e-7,
          unmarkedLower:(2+Math.hypot(lastChord,1)-diameterUpper)/2-1e-7,
          opposingLengthUpper:opposingLength+1e-7,
          opposingChordLower:opposingChord-1e-7,minimumRelativeError:(a-b)/(a+b),
          travel:gate()};
}
if (typeof module!=='undefined') module.exports={price};
if (typeof require!=='undefined' && require.main===module) console.log(price());
