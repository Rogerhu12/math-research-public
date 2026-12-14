'use strict';
const pi=3.141592653589793,a=2.05,H=4,W=2.25,turn=1.4,cut=.66;
function sc(x,odd){
  let t=odd?x:1,s=t;
  for(let n=odd?3:2;n<=44;n+=2){t*=-x*x/((n-1)*n);s+=t;}
  return s;
}
function run(){
  const c=sc(turn,false),s=sc(turn,true),alpha=pi-turn,stem=H+a*turn;
  const end=[a*c+stem*s,-a*s+stem*c];
  const left=[-a+sc(1.2,false),H+sc(1.2,true)];
  const right=[sc(.35,false),sc(.35,true)];
  const d0=Math.hypot(a+right[0]-left[0],H+right[1]-left[1]);
  const d1=Math.hypot(end[0]+right[0]-left[0],end[1]+right[1]-left[1]);
  const dia=2+Math.hypot(a+Math.hypot(a,H),2*W), tipD=Math.hypot(end[0]+a,end[1]-H);
  const df=2+Math.hypot(tipD,2*W);
  const length=2*H+pi*a,perimeter=2*length+2*pi,total=2*W*perimeter+2*pi*length+4*pi;
  const fixedLength=H+a*alpha,proximalP=2*fixedLength+pi;
  const terminalP=2*Math.acos(cut);
  const area=(Z)=>2*W*(proximalP+terminalP)+2*Z*(perimeter-proximalP-terminalP)
                    +2*pi*fixedLength+2*pi+2*pi*(1-cut);
  const rad=.99,phi=turn,cost=pi/2-1+2*(1-c)-phi*s;
  const release=(2*(c+turn*s)+2*rad*cost-pi)/2;
  const far=2*(3.96/2.05);
  const balancedRelease=(far+2*rad-pi)/2;
  if(!(dia<9.943 && (d1-d0)/2>3.2238 && (df-dia)/2>1.6824 &&
       area(W)/total>.819 && area(.40)/total>.60 &&
       release>.815 && balancedRelease>1.35))
    throw Error('margin '+JSON.stringify([dia,(d1-d0)/2,(df-dia)/2,area(W)/total,area(.4)/total,release,balancedRelease]));
  return {dia,material:(d1-d0)/2,unmarked:(df-dia)/2,
          fullHard:area(W)/total,releasedHard:area(.40)/total,release,balancedRelease};
}
if(typeof require!=='undefined'&&require.main===module)console.log(JSON.stringify(run()));
if(typeof module!=='undefined')module.exports={run};
