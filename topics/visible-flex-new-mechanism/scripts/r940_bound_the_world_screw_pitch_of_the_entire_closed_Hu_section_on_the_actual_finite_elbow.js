// Constants for a finite true Hu elbow. No axial periodicity or planar projection assumption.
function boundHuScrewPitch(base){
  const rat=(a,b=1n)=>[BigInt(a),BigInt(b)];
  const plus=(a,b)=>rat(a[0]*b[1]+a[1]*b[0],a[1]*b[1]);
  const minus=(a,b)=>rat(a[0]*b[1]-a[1]*b[0],a[1]*b[1]);
  const mul=(a,b)=>rat(a[0]*b[0],a[1]*b[1]),div=(a,b)=>rat(a[0]*b[1],a[1]*b[0]);
  const square=a=>mul(a,a),lt=(a,b)=>a[0]*b[1]<a[1]*b[0];
  function check(q,why){if(!q)throw Error(why);}
  const one=rat(1),lambda=rat(1000001,999999),inv=div(one,lambda);
  const tau=div(minus(lambda,inv),rat(2)),radius=rat(1,10),p=rat(1,100),k=rat(997,310);
  const L=rat(2642,1000),wu=rat(101,10),wl=rat(13,10),upperSpeed=rat(1000002,1000000);
  const maxJ=plus(one,mul(k,rat(1257,1000))),minPeak=plus(one,mul(k,rat(56,100)));
  const E=minus(inv,square(p)),diff=rat(1799,1000);
  check(lt(lambda,square(upperSpeed)),'sqrt lambda');
  check(lt(square(plus(diff,upperSpeed)),minus(mul(inv,square(minPeak)),square(p))),'radial difference');
  check(lt(mul(mul(wl,L),upperSpeed),mul(rat(2),diff)),'minimum rotation');
  check(lt(square(lambda),mul(square(mul(wu,radius)),E)),'maximum rotation');
  const unwind=div(mul(L,plus(mul(tau,maxJ),mul(p,upperSpeed))),E);
  check(lt(unwind,rat(27,1000))&&lt(mul(unwind,wu),rat(1)),'finite section unwinding');
  const diskLower=rat(47,1000),piLower=rat(314159,100000),duty=square(minus(one,div(square(p),inv)));
  for(const [lo,hi] of [[wl,rat(2)],[rat(2),rat(4)],[rat(4),wu]]){
    const num=mul(mul(mul(mul(rat(2),piLower),square(radius)),lo),duty);
    const inside=plus(square(upperSpeed),mul(mul(mul(rat(2),upperSpeed),hi),radius));
    check(lt(mul(square(diskLower),mul(inside,square(inside))),square(num)),'weighted planar rolling disk');
  }
  check(lt(mul(mul(tau,lambda),L),mul(diskLower,rat(113,1000000))),'stated pitch budget');
  const old=base.makeArc(0,18),N=1600;
  let numerator=0,denominator=0;
  for(let i=0;i<N;i++){
    const q=old.ring((i+.5)*base.period/N),r=1/base.elbow-q.x,J=base.elbow*r;
    numerator+=J/(r*r)*base.period/N;denominator+=q.s/(r*r)*base.period/N;
  }
  return {uniformPitchUpper:.000113,uniformWeightedAreaLower:.047,
    oldMidpointOnly:{numerator,denominator,physicalRatio:numerator/Math.abs(denominator)}};
}
if(typeof module!=='undefined')module.exports=boundHuScrewPitch;
if(typeof module!=='undefined'&&require.main===module){
  const base=require('./r940_bend_a_complete_closed_section_of_the_Hu_groove_through_its_true_material_axial_sliding_and_price_every_spatial_jet.js');
  console.log(JSON.stringify(boundHuScrewPitch(base),null,2));
}