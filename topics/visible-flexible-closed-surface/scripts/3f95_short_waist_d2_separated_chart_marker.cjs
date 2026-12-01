'use strict';
// Bound each derivative of the physical chart displacement before metric normalization.
// A derivative of a cardinal cubic is a difference of two translates of the
// nonnegative cardinal quadratic. The quadratic translates sum to one.
const I=require('./3f95_short_waist_d2_marked_meridian_size_and_material.cjs').interval;
const Ref=require('./3f95_short_waist_d2_complete_meridian_reference.cjs');
const {c,sub,abs,up,down,ua,um,norm,sqrtLo,sqrtUp}=I;
function allowance(o,eps){
 const cells=o.ref.cells.flat(),Q=o.chart.normalizationRange??Ref.asNumber(o.ref.Q),{R,M,c:xs,length}=o.chart;
 if(xs.length!==(R-3)*(2*M+1)||!(length>1))throw Error('unexpected clamped material spline');
 const fmin=sqrtLo(Math.min(...cells.map(x=>Ref.asNumber(x.g)[0])));
 const fmax=sqrtUp(Math.max(...cells.map(x=>Ref.asNumber(x.g)[1])));
 const slope=cells.reduce((best,x)=>Math.max(best,up(abs(Ref.asNumber(x.gt))/down(2*sqrtLo(Ref.asNumber(x.g)[0])*Ref.asNumber(x.w)[0]))),0);
 const count=R-3,width=2*M+1;
 const dx=[0,0],du=[0,0];let shift=0;
 for(let i=0;i<=count;i++){
   const d=[0,0],a=[0,0];let row=0;
   for(let k=0;k<width;k++){
     const component=k>M?1:0,harmonic=k>M?k-M:k;
     const now=i===count?0:xs[i*width+k],old=i===0?0:xs[(i-1)*width+k];
     d[component]=ua(d[component],abs(sub(c(now),c(old))));
     a[component]=ua(a[component],um(harmonic,Math.abs(now)));
     if(component===0)row=ua(row,Math.abs(now));
   }
   for(let j=0;j<2;j++){dx[j]=Math.max(dx[j],d[j]);du[j]=Math.max(du[j],a[j]);}
   shift=Math.max(shift,row);
 }
 shift=um(shift,up(Q[1]/length));
 const bounds=[um(up(R/length),dx[0]),um(um(up(Q[1]/length),up(1/fmin)),du[0]),
    um(um(fmax,up(R/Q[0])),dx[1]),du[1]];
 const loss=norm(bounds);
 if(!(loss<1&&fmin>0))throw Error('singular chart enclosure');
 const lower=down(down(1-loss)*down(1-up(um(slope,shift)/fmin)));
 if(!(lower>0))throw Error('unpaid translated metric');
 const grad=up((2e-7/.003)*(4/3+6*5**5/6**6)*(1+2**-46));
 const phys=up(grad/lower),extra=ua(um(2,um(sqrtUp(ua(1,eps)),phys)),ua(um(phys,phys),um(grad,grad)));
 return {extra,minimum_singular:lower,shift,fmin,fmax,slope,grad,derivative_bounds:bounds};
}
module.exports={allowance};
