'use strict';
function trig(x,odd){
  let t=odd?x:1,s=t;
  if(Math.abs(x)>3)throw Error('range');
  for(let j=odd?3:2;j<=44;j+=2){t*=-x*x/((j-1)*j);s+=t;}
  return s;
}
function witness(a,w,v,angle){
  const R=a+1,S=w+v,si=trig(v,true),co=trig(v,false);
  const i=(a*a+.5)*v+2*a*si+.25*trig(2*v,true);
  const pathSq=S*S+angle*angle*(w*R*R+i)/S+1e-9;
  const chordSq=(w+si)**2+(1-co)**2+(R*angle)**2-1e-9;
  return {pathUpper:Math.sqrt(pathSq)+1e-9,chordLower:Math.sqrt(chordSq)-1e-9,
          commonPpm:(chordSq-pathSq)/(chordSq+pathSq)*1e6-1e-4};
}
function price(){
  const middle=witness(2.05,2.25,.21,1.395),raised=witness(2.05,1.85,.64,1.39);
  const a=2.02,H=3.72,W=2.46,b=1.4,R=a+1;
  const c=trig(b,false),s=trig(b,true),f=[a*c+(H+a*b)*s,-a*s+(H+a*b)*c];
  const p=[-a+trig(1.18,false),H+trig(1.18,true)];
  const y=[trig(.12,false),trig(.12,true)];
  const d0=Math.hypot(a+y[0]-p[0],H+y[1]-p[1]);
  const d1=Math.hypot(f[0]+y[0]-p[0],f[1]+y[1]-p[1]);
  const diameter=2+Math.hypot(a+Math.hypot(a,H),2*W);
  const ediff=(2+Math.hypot(Math.hypot(f[0]+a,f[1]-H),2*W)-diameter)/2;
  if(!(middle.commonPpm>6.69 && raised.commonPpm>551 && W-.025>Math.sqrt(R)*b &&
       diameter<9.957 && (d1-d0)/2>3.0725 && ediff>1.4))
    throw Error('margin');
  return {middle,raised,retuned:{diameter,marked:(d1-d0)/2,unmarked:ediff,
    minimumLead:Math.sqrt(R)*b,availableAt025:W-.025}};
}
if(typeof require!=='undefined'&&require.main===module)console.log(JSON.stringify(price()));
if(typeof module!=='undefined')module.exports={price};
