'use strict';

// Physical coordinates and the enclosing widths are integer millionths.
const scale=1000000n, step=5000n, maximumHeight=6445000n;
const lowerLeg=2054000n,upperLeg=1164000n;
const rootWidth=16000n,lowerCap=2765000n,upperCap=3655000n;
const square=x=>x*x;
function width(s,leg,cap){
  const d=s>leg?s-leg:0n;
  const value=rootWidth+(17n*square(d)+100n*scale-1n)/(100n*scale);
  return value<cap?value:cap;
}
function check(){
  const cells=[];
  for(let lo=0n;lo<maximumHeight;lo+=step){
    const hi=lo+step<maximumHeight?lo+step:maximumHeight;
    cells.push({lo,hi,x:width(hi,lowerLeg,lowerCap),y:width(maximumHeight-lo,upperLeg,upperCap)});
  }
  let maximum=0n,visits=0;
  for(let i=0;i<cells.length;i++)for(let j=0;j<=i;j++){
    const p=cells[i],q=cells[j];
    const val=square(p.x+q.x)+square(p.y+q.y)+square(p.hi-q.lo);
    if(val>maximum)maximum=val;
    visits++;
  }
  if(maximum>=square(7925000n))throw Error('initial center diameter');
  return {cells:cells.length,visits,upperSquaredTimes1e12:String(maximum)};
}
if(require.main===module)console.log(JSON.stringify(check()));
module.exports={check};