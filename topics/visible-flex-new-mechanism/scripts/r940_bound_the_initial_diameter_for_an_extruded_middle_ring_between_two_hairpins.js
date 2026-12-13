'use strict';

// The unit for each length is one millionth of the physical unit.
const scale=1000000n, step=5000n, maximumHeight=6663000n;
const square=x=>x*x;
const roundUp=(n,d)=>(n+d-1n)/d;
function width(s,leg,firstGrowth,cap){
  const w=s>leg?s-leg:0n;
  const first=w<firstGrowth?w:firstGrowth;
  const last=w>firstGrowth+120000n?w-firstGrowth-120000n:0n;
  const bound=16000n+roundUp(171n*square(first)+171n*square(last),1000n*scale);
  return bound<cap?bound:cap;
}
function check(){
  const cells=[];
  for(let lo=0n;lo<maximumHeight;lo+=step){
    const hi=lo+step<maximumHeight?lo+step:maximumHeight;
    cells.push({lo,hi,x:width(hi,2054000n,3500000n,2265000n),
      y:width(maximumHeight-lo,664000n,320000n,3655000n)});
  }
  let maximum=0n,visits=0;
  for(let i=0;i<cells.length;i++){
    for(let j=0;j<=i;j++){
      const p=cells[i],q=cells[j];
      const value=square(p.x+q.x)+square(p.y+q.y)+square(p.hi-q.lo);
      if(value>maximum)maximum=value;
      visits++;
    }
  }
  if(maximum>=square(7955000n))throw Error('diameter upper test');
  return {cells:cells.length, visits, upperSquaredTimes1e12:String(maximum)};
}
if(require.main===module)console.log(JSON.stringify(check()));
module.exports={check};