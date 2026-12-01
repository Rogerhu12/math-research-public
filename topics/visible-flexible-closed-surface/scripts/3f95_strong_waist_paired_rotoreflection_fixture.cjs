'use strict';
const G=require('./3f95_strong_waist_paired_rotoreflection.cjs');
function fixture(){
 const nr=3,mu=6,nt=3,na=2*mu+1,n=3*(2*nr+1)*na*nt;
 const c=Float64Array.from({length:n},(_,i)=>.003*Math.sin(.1797*i+.82)+.007*Math.cos(.677*i-.12));
 const projected=G.controls(c,nr,mu,nt),tw=[1,.31,2*.31**2-1];
 function trig(i,s){if(!i)return [1,0,0];const k=Math.ceil(i/2),co=Math.cos(k*s),si=Math.sin(k*s);
  return i%2?[co,-k*si,-k*k*co]:[si,k*co,-k*k*si];
 }
 const points=[];for(let j=0;j<6;j++)for(const x of [0,.19,.5,.81,1])for(let k=0;k<16;k++)points.push([j,x,2*Math.PI*(k+.17)/16]);
 function jets(params,[j,x,u]){
  const s=2*Math.PI*(j+x)/6,v=2*Math.PI/6,y=new Float64Array(18);
  for(let h=0;h<nt;h++)for(let r=0;r<=2*nr;r++)for(let a=0;a<=2*mu;a++){
   const b=trig(r,s),d=trig(a,u),k=3*((h*(2*nr+1)+r)*na+a);
   const jet=[b[0]*d[0],v*b[1]*d[0],b[0]*d[1],v*v*b[2]*d[0],v*b[1]*d[1],b[0]*d[2]];
   for(let i=0;i<6;i++)for(let w=0;w<3;w++)y[i*3+w]+=tw[h]*jet[i]*params[k+w];
  }return y;
 }
 const graph=G.symmetryGrid({pos:points,y:[points.map(p=>jets(c,p))]}).y[0];
 let derivativeError=0;points.forEach((p,i)=>jets(projected,p).forEach((z,j)=>{
  derivativeError=Math.max(derivativeError,Math.abs(z-graph[i][j]));
 }));
 const p2=G.controls(projected,nr,mu,nt),projectionError=Math.max(...p2.map((v,i)=>Math.abs(v-projected[i])));
 if(derivativeError>2e-13||projectionError>2e-16)throw Error('quarter-turn transport on the full position jets');
 return {evaluated_true_degrees:[nr,mu,nt-1],points:points.length,derivativeError,projectionError};
}
module.exports={fixture};
if(require.main===module)console.log(JSON.stringify(fixture()));
