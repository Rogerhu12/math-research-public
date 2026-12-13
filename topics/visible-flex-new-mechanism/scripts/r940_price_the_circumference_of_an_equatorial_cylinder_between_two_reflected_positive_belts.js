'use strict';

const { profile } = require('./r940_certify_all_supporting_normals_of_the_moving_positive_belt_before_closing_it_by_two_flat_polar_disks.js');

function priceCircumference(angles=4096,times=512){
  const step=Math.PI/(2*angles);
  const profiles=[];
  for(let j=0;j<angles;++j)profiles.push(profile(step*j-1e-14,step*(j+1)+1e-14));
  let maximum=0;
  for(let i=0;i<times;++i){
    let sum=0;
    const t=i/times,T=(i+1)/times;
    for(const [low,high,left,right] of profiles){
      const loSpeed=1/high-1,hiSpeed=1/low-1;
      const q=1+Math.min(t*loSpeed,T*loSpeed)-2e-10;
      const Q=1+Math.max(t*hiSpeed,T*hiSpeed)+2e-10;
      const c=.06627/q, w=Math.sqrt(1-c*c)-1e-10;
      const d=Math.min(t+(1-t)*low,T+(1-T)*low)-1e-10;
      const cp=.06627*T*Math.max(Math.abs(left),Math.abs(right))/(d*d);
      const wp=c*cp/w, J=1.05894-.3031*Q-1e-10;
      if(w<=.89||J<=.07||d<=.30)throw Error('unexpected denominator');
      sum+=.3031*.06627**2/(q*(1+w))+.3031**2*wp*wp/(2*J)+1e-10;
    }
    maximum=Math.max(maximum,4*sum*step+1e-8);
  }
  return maximum;
}
if(require.main===module){
  const result=priceCircumference();
  console.log(result);
  if(result>=.0244)process.exitCode=1;
}
module.exports={priceCircumference};
