'use strict';

// Strict limiting margins.  The proof transfers them to the C4 regular levels.
const a=2.05,H=4,W=2.25,last=.04;
const piLo=3.14159265358979,piHi=3.14159265358980;
function sincos(x,odd) {
  if(Math.abs(x)>3.142)throw Error('Taylor argument');
  let term=odd?x:1,sum=term;
  for(let j=odd?3:2;j<42;j+=2) {term*=-x*x/((j-1)*j);sum+=term;}
  return sum;
}
function price(){
  const pi=(piHi+piLo)/2,R=a+1,P=4*H+2*pi*R;
  const omega=(H-last)/a,So=2*H+pi*R,s=.475*P,v=.045*P;
  const alph=s+omega-So,beta=(v+omega-last)/R;
  const dx=2*R,dy=s-H-pi*R-(H-v);
  const di=Math.hypot(dx,dy);
  const df=Math.hypot(a+sincos(alph,false)+R*sincos(beta,false),
                      2*H-last+sincos(alph,true)+R*sincos(beta,true));
  const diameter=u=>2+Math.hypot(a+Math.hypot(a,u),2*W);
  const ell=2*H+pi*a, area=2*W*P+2*pi*ell+4*pi;
  const hard=2*W*P+2*pi*a*1.20+4*pi*(1-.84);
  const angleRoom=Math.PI-omega-2*Math.acos(.84);
  const initialUpper=diameter(H)+1e-7,unmarkedLower=(diameter(2*H-last)-diameter(H))/2-1e-7;
  const materialLower=(df-di)/2-1e-7, hardFraction=hard/area;
  if(Math.min(piLo-omega-1.20-.008,angleRoom-.05,
      9.943-initialUpper,unmarkedLower-1.634,materialLower-3.035,
      hardFraction-.6718,hard-175.70,261.54-area)<1e-8) throw Error('strict window');
  return {initialUpper,materialLower,unmarkedLower,idealArea:area,idealHardArea:hard,hardFraction,angleRoom};
}
if(typeof require!=='undefined' && require.main===module) console.log(JSON.stringify(price()));
if(typeof module!=='undefined')module.exports={price};
