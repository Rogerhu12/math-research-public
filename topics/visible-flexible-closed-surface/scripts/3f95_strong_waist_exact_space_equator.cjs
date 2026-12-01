'use strict';
/* Uniform rational enclosures for the nonplanar R395/b11c three-wave equator.
   cos(3u) is the only independent angular variable. */
const S=10n**32n;
function floor(x,y){let q=x/y;if(x%y!==0n&&x<0n)--q;return q}
function ceil(x,y){return -floor(-x,y)}
function lo(a){return a.reduce((m,x)=>x<m?x:m)}
function hi(a){return a.reduce((m,x)=>x>m?x:m)}
function root(n){if(n<0n)throw Error('sqrt');if(n<2n)return n;
  let a=1n<<BigInt(Math.ceil(n.toString(2).length/2));
  for(;;){const b=(a+n/a)/2n;if(b>=a)return a;a=b}}
class B{
  constructor(l,h){this.l=l;this.h=h;if(l>h)throw Error('reversed bounds')}
  plus(b){return new B(this.l+b.l,this.h+b.h)}
  minus(b){return new B(this.l-b.h,this.h-b.l)}
  times(b){let v=[this.l*b.l,this.l*b.h,this.h*b.l,this.h*b.h];
    return new B(floor(lo(v),S),ceil(hi(v),S))}
  over(b){if(b.l<=0n)throw Error('positive divisor');return this.times(new B(floor(S*S,b.h),ceil(S*S,b.l)))}
  sq(){const l=this.l<=0n&&0n<=this.h?0n:lo([this.l*this.l,this.h*this.h]);
    return new B(floor(l,S),ceil(hi([this.l*this.l,this.h*this.h]),S))}
  sqrt(){const l=root(this.l*S),h=root(this.h*S);
    return new B(l,h*h===this.h*S?h:h+1n)}
}
function q(a,b=1){a=BigInt(a);b=BigInt(b);return new B(floor(a*S,b),ceil(a*S,b))}
function bounds(a,b){return new B(a.l,b.h)}
function lower(a){return new B(a.l,a.l)}
function upper(a){return new B(a.h,a.h)}
function decimal(a){const neg=a<0n;const t=(neg?-a:a).toString().padStart(33,'0');
  return (neg?'-':'')+t.slice(0,-32)+'.'+t.slice(-32)}
function interval(a){return [decimal(a.l),decimal(a.h)]}

function certify(N=384){
  if(!Number.isSafeInteger(N)||N<32||N>65536)throw Error('partition');
  const r=bounds(q(14816970305n,10n**10n),q(14816970308n,10n**10n));
  const outer=bounds(q(15858100,10000000),q(15858113,10000000));
  const b=r.minus(outer).over(q(3)), k=q(8).times(b);
  const a=bounds(q(0),q(1,50)),g=r.sq().plus(k.sq().over(q(2))),K=bounds(q(-603272,1000000),q(-603268,1000000));
  const x=k.sq().plus(q(9).times(a.sq())).over(r.sq());
  const meanLow=q(1).plus(x.over(q(4))).minus(q(3,64).times(x.sq()));
  const scale=bounds(g.sqrt().over(g.plus(q(9,2).times(a.sq())).sqrt()),
                     g.sqrt().over(r.times(meanLow)));
  const endx=k.sq().plus(q(9,2500)).over(r.sq());
  const endMean=q(1).plus(endx.over(q(4))).minus(q(3,64).times(endx.sq()));
  const scaleEnd=bounds(g.sqrt().over(g.plus(q(9,5000)).sqrt()),g.sqrt().over(r.times(endMean)));
  let cLow=q(10).l,cHigh=0n,tMax=0n,prMax=0n,detLow=q(10).l;
  for(let i=0;i<N;i++){
    const c=bounds(q(2*i-N,N),q(2*(i+1)-N,N));
    const s2=q(1).minus(c.sq());
    const speed2=r.sq().plus(k.sq().plus(q(9).times(a.sq())).times(s2));
    const horiz=r.sq().minus(q(3).times(r).times(k).times(c)).plus(k.sq().times(s2));
    const area2=horiz.sq().plus(a.sq().times(q(3).times(k).times(s2).minus(q(9).times(r).times(c)).sq()))
                      .plus(q(9).times(a.sq()).times(r.sq()).times(s2));
    const triple2=a.sq().times(s2).times(q(24).times(r.sq()).plus(q(27).times(k).times(r).times(c)).minus(q(3).times(k.sq()).times(s2)).sq());
    const curvature=area2.sqrt().over(scale.times(speed2).times(speed2.sqrt()));
    const torsion2=triple2.over(scale.sq().times(area2.sq()));
    const tr=curvature.plus(K.plus(torsion2).over(curvature));
    const p=tr.sq().sqrt().plus(tr.sq().minus(q(4).times(K)).sqrt()).over(q(2));
    cLow=lo([cLow,curvature.l]);cHigh=hi([cHigh,curvature.h]);tMax=hi([tMax,torsion2.sqrt().h]);
    prMax=hi([prMax,p.h]);detLow=lo([detLow,horiz.l]);
  }
  const actualCurve=bounds(new B(cLow,cLow),new B(cHigh,cHigh));
  const speedMax=upper(scale.times(r.sq().plus(k.sq()).plus(q(9).times(a.sq())).sqrt()));
  const delta=q(9,10),y=delta.over(q(2));
  const longChord=lower(scale.times(q(2).times(r).times(y.minus(y.sq().times(y).over(q(6)))).plus(q(6).times(b))));
  if(delta.times(speedMax).times(upper(actualCurve)).h>=q(157,100).l)throw Error('short arc limit');
  const curveReach=lo([q(1).over(upper(actualCurve)).l,longChord.over(q(2)).l]);
  // One-sided Cauchy compactness supplies some radius in s. It may be
  // reduced further without changing the curve or its frame.
  const halfWidthCap=q(1,250),annulusD=upper(q(2).times(upper(scale).times(outer).plus(halfWidthCap)));
  const material=lower(outer.minus(upper(scaleEnd).times(q(2).times(r).minus(outer))));
  const image=lower(lower(scaleEnd).over(q(50)).minus(halfWidthCap));
  const reach=q(9,20);
  if(prMax*reach.h>=S*S||curveReach<=reach.h||material.l*20n<=annulusD.h||image.l<=0n)throw Error('annulus margin');
  return {angle_cosine_cells:N,source:'R395 original outer metric; same b11c outer wall',unscaled_projected_cross_lower:decimal(detLow),
    exact_length_scale:interval(scale),curve_curvature:interval(actualCurve),torsion_abs_upper:decimal(tMax),
    surface_abs_principal_upper:decimal(prMax),space_curve_reach_lower:decimal(curveReach),
    chosen_two_sided_reach:'9/20',meridian_halfwidth_upper:'1/250; actual uniform existence width may be smaller',
    initial_annulus_diameter_upper:decimal(annulusD.h),all_isometry_material_lower:decimal(material.l),
    all_isometry_unlabelled_lower:decimal(image.l),reach_over_D_lower:decimal(reach.over(annulusD).l),
    material_over_D_lower:decimal(material.over(annulusD).l)};
}
if(typeof module!=='undefined'&&module.exports){module.exports={certify};if(require.main===module)process.stdout.write(JSON.stringify(certify())+'\n')}
