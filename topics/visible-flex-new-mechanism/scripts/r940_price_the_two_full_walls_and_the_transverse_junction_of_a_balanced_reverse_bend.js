'use strict';
const pi=3.141592653589793;
function sc(x,cosine) {
  if(Math.abs(x)>3.15) throw Error('angle range');
  let u=cosine?1:x, v=u;
  for(let j=cosine?2:3;j<=47;j+=2){u*=-x*x/((j-1)*j);v+=u;}
  return v;
}
function point(s,t) {
  const beta=pi+(1.5-pi)*t;
  const len=[.06,.155,2.365,3.05*pi,3.50];
  const turn=[0,.05,-2.15+pi-beta,beta,0];
  let x=-1,y=0,angle=0;
  for(let j=0;j<5;j++){
    const part=Math.min(Math.max(s,0),len[j]), k=turn[j]/len[j],v=angle+k*part;
    if(Math.abs(k)>1e-12){x+=(sc(angle,true)-sc(v,true))/k;y+=(sc(angle,false)-sc(v,false))/k;}
    else {x+=part*sc(angle,false);y-=part*sc(angle,true);}
    angle=v;s-=part;
  }
  return {x,y,angle};
}
function price() {
  const total=.06+.155+2.365+3.05*pi+3.50;
  const chord=[],tip=[];
  for(const t of [0,1]){
    const a=point(total/12,t),b=point(total,t);
    const x=b.x+sc(b.angle,true),y=b.y+sc(b.angle,false);
    const capAngle=b.angle-pi/4;
    chord.push(Math.hypot(x+sc(capAngle,true)-a.x,y+sc(capAngle,false)-a.y));
    tip.push(Math.hypot(x,y));
  }
  const L=3.05*pi, O=L/1.5, psi=3*(pi-1.5)/(L-3);
  const q2=4+2*O*(O-2)*(1-sc(psi,true));
  const Dupper=9.81594;
  return {initialMarkedChord:chord[0],lastMarkedChord:chord[1],
     markedLower:(chord[1]-chord[0])/2-1e-7,
     finalDiameterLower:2+Math.hypot(tip[1],1)-1e-7,
     unmarkedLower:(2+Math.hypot(tip[1],1)-Dupper)/2-1e-7,
     junctionAngle:psi,junctionChordLower:Math.sqrt(q2)-1e-7,
     relativeErrorLower:(q2-pi*pi)/(q2+pi*pi)-1e-7};
}
if (typeof module!=='undefined') module.exports={price};
if (typeof require!=='undefined' && require.main===module) console.log(price());
