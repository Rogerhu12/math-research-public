'use strict';
// Independent exact residual identities and a solvable fixed-chart transport test.
const p=require('./certified_signed_polynomial.cjs');
const eq=require('./certified_free_equator_cartesian.cjs');
const {fixedChartCartesian}=require('./fixed_chart_cartesian_trial.cjs');
const {cartesianResiduals}=require('./scaled_cartesian_frame_residual.cjs');
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a;}
class Q{
 constructor(n,d=1n){n=BigInt(n);d=BigInt(d);if(!d)throw Error('zero denominator');if(d<0n){n=-n;d=-d;}const g=gcd(n,d);this.n=n/g;this.d=d/g;}
 add(b){return new Q(this.n*b.d+b.n*this.d,this.d*b.d);}
 neg(){return new Q(-this.n,this.d);}
 sub(b){return this.add(b.neg());}
 mul(b){return new Q(this.n*b.n,this.d*b.d);}
 div(b){return new Q(this.n*b.d,this.d*b.n);}
 cmp(b){const x=this.n*b.d-b.n*this.d;return x<0n?-1:x>0n?1:0;}
}

const q=(n,d=1)=>new Q(n,d),op={add:(a,b)=>a.add(b),sub:(a,b)=>a.sub(b),mul:(a,b)=>a.mul(b)};
function run(){
 let equalities=0;
 for(let i=1;i<=32;i++){
  const z={r:q(i+2,3),rpp:q(i-17,5),M:q(i%5-2,7),N:q(-i-3,11),J:q(i+7,13),V:q(i-9,17)};
  for(const [j,name] of ["X","A","T","normal","Xs","As","Ts","ns","Xx","Ax","Tx","nx"].entries())z[name]=Array.from({length:3},(_,k)=>q((i+1)*(j+1)-7*k,19+j+2*k));
  const R=cartesianResiduals(z,op),L=z.M.mul(z.M).sub(z.r.mul(z.rpp)).div(z.N),P=z.M.div(z.r);
  for(let k=0;k<3;k++){
   const D=(s,x)=>s.sub(z.V.div(z.J).mul(x));
   const values={X:D(z.Xs[k],z.Xx[k]).sub(z.A[k]),A:D(z.As[k],z.Ax[k]).sub(L.mul(z.normal[k])),T:D(z.Ts[k],z.Tx[k]).sub(P.mul(z.normal[k])),normal:D(z.ns[k],z.nx[k]).add(L.mul(z.A[k])).add(P.mul(z.T[k]))};
   for(const name of Object.keys(values)){if(R[name][k].cmp(values[name].mul(R.denominators[name])))throw Error('Original residual sign differs');equalities++;}
  }
 }
 const circle=eq.build({K:1,y:[[0,-1,0]]},{core_frequencies:[2],core_coefficients_hex:["0x0.0p+0"]},32,12);
 if(circle.axis_x.some(x=>x!==p.SCALE)||circle.axis_y.some(x=>x!==p.SCALE)||circle.axis_gap.some(x=>x!==0n)||circle.X.some(x=>x.error!==0n))throw Error('Exact original unit circle enclosure differs');
 const support={core_frequencies:[2],core_coefficients_hex:["0x1.0000000000000p-8"]},n=64,end=.2,grid=[0,.1,.2],y=grid.map(()=>[0,-1,0]),fy=grid.map(()=>[0,0,0]),dense=grid.slice(1).map(()=>[[0,0,0],[0,0,0]]),errors=[];
 // These synthetic r,rpp select constant rotation coefficients only. They are
 // not asserted to be a physical meridian or an original research field.
 for(const step of [.01,.005]){
  let final;
  const reader=fixedChartCartesian(support,{rays:n,maxStep:step,chartEnd:.8,physicalEnd:end,hex:()=>1/256,onFinish:z=>{final=Array.from(z.state);}});
  reader({K:1,g:grid,y,fy,dense,pr:{at:()=>[1,0,-2]},meanShift:0,sub:3});
  const eta=1-(end/.8)**3*(10-15*(end/.8)+6*(end/.8)**2);let error=0;
  for(let j=0;j<n;j++){
   const xi=2*Math.PI*j/n,u=xi+eta*(-3/256)*Math.sin(2*xi)/2,C=Math.cos(u),V=Math.sin(u),a=Math.sin(2*end),b=Math.cos(2*end);
   const expected=[(1+b)*C/2,(1+b)*V/2,a/2,-a*C,-a*V,b,-V,C,0,b*C,b*V,a];
   for(let k=0;k<12;k++)error=Math.max(error,Math.abs(final[k*n+j]-expected[k]));
  }
  errors.push(error);
 }
 if(!(errors[0]/errors[1]>12))throw Error('The exact transport reference did not show fourth-order convergence');
 const report={exact_original_residual_equalities:equalities,unit_circle_exact:true,synthetic_transport_errors:errors,synthetic_error_ratio:errors[0]/errors[1],actual_original_shoulder_certificate:false};
 process.stdout.write(JSON.stringify(report)+'\n');return report;
}
if(require.main===module)run();
module.exports={run};
