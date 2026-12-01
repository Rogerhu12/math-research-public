'use strict';

const positions=require('./3f95_short_waist_d2_closed_position_steps.cjs');
const surface=require('./3f95_short_waist_d2_full_complement.cjs');
const driver=require('./3f95_short_waist_d2_fixed_prefix_positions.cjs');
const projected=require('./3f95_short_waist_d2_cooriented_position_fit.cjs');
const price=require('./3f95_short_waist_d2_cooriented_position_prices.cjs');

function nearCut(body,config,n,samples,shift) {
  const lo=.489,hi=body.knots.at(-1);
  const vals=Array.from({length:samples+1},(_,i)=>i===samples?hi:lo+(hi-lo)*(i+shift)/samples)
    .filter(v=>v<=hi);
  vals.push(.5319712972085386,.533829010989011,.5341848364888124);
  const params={...driver.section(body),angles:n,offset:0,junctions:2,flatSamples:2,chartRadii:[vals,[],[],[],[],vals]};
  return projected.setup(positions.prepare(surface.full(params),6,17,n,0),config);
}
function focused(body,config,origin,count=5) {
  const original=(n,r,dr,da)=>projected.setup(driver.mesh(body,n,r,15,dr,da,6,17),config);
  const A=original(60,24,.29,.18),B=original(72,25,.63,.71);
  const tight=nearCut(body,config,192,27,.15);
  // A has the additional complete physical circles. B remains staggered;
  // its second near-cut layout has different radii and angular sample count.
  A.data.push(...tight.data.filter(x=>x.chart===0||x.chart===5));
  const other=nearCut(body,config,144,19,.62);
  B.data.push(...other.data.filter(x=>x.chart===0||x.chart===5));
  return price.solve(A,B,original(24,10,.11,.27),origin,count);
}
module.exports={nearCut,focused};
