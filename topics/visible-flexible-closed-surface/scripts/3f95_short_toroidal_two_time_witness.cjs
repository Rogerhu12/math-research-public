'use strict';
// At a fixed radius the R366 material phase translates the full angular chart.
// Any two sites of the D3 half-sector differ by less than the allowed 1.15.
function bounds(K,prepared,nt,nu,ids){
 const rays=[[0,1],[1,0],...[.125,.25,.5,1,2,4,8,16].flatMap(z=>[[1,z],[1,-z]])];
 const agg=new Map([...ids].map(i=>[i,rays.map(()=>({lo:Infinity,hi:-Infinity}))]));
 const conorm=new Map([...ids].map(i=>[i,{lo:Infinity,hi:-Infinity}]));
 const evalAt=(i,n,a)=>prepared.actual[1](i,n,a);
 evalAt.onlyRows=ids;evalAt.centerOnly=true;evalAt.metricOnly=true;
 evalAt.jetCell=(i,j,J,E,F,G)=>{
  const row=agg.get(i),h=K.sub(E,K.div(K.sq(F),G)),z=conorm.get(i);
  if(h[1]<z.lo){z.lo=h[1];z.minJ=j;z.minBox=h}
  if(h[0]>z.hi){z.hi=h[0];z.maxJ=j;z.maxBox=h}
  for(let k=0;k<rays.length;k++){
   const [a,b]=rays[k],v=a===0?G:b===0?E:K.add(E,K.add(K.scale(2*b,F),K.scale(b*b,G))),r=row[k];
   if(v[1]<r.lo){r.lo=v[1];r.minJ=j;r.minBox=v}
   if(v[0]>r.hi){r.hi=v[0];r.maxJ=j;r.maxBox=v}
  }
 };
 K.prove(nt,nu,prepared.actual.kind,evalAt);
 let best={lower:0};
 for(const [i,row] of agg.entries())for(let k=0;k<rays.length;k++){
  const x=row[k];
  if(!(x.lo>0)||!(x.hi>x.lo))continue;
  const lower=K.div(K.sub(K.pt(x.hi),K.pt(x.lo)),K.add(K.pt(x.hi),K.pt(x.lo)))[0];
  const phase=K.div(K.scale(Math.abs(x.maxJ-x.minJ),K.U),K.pt(nu));
  if(phase[1]>=1.15)throw Error('The two exact material points cannot be compared at this phase range');
  if(lower>best.lower)best={lower,radial:i,angles:[x.minJ,x.maxJ],grid:[nt,nu],
      vector:rays[k],squared_length_boxes:[x.minBox,x.maxBox],phase_difference:phase};
 }
 if(!best.lower)throw Error('No positive two-phase lower witness');
 let band={lower:0};
 for(const [i,z] of conorm){
  if(!(z.hi>z.lo&&z.lo>0))continue;
  const lower=K.div(K.sub(K.pt(z.hi),K.pt(z.lo)),K.add(K.pt(z.hi),K.pt(z.lo)))[0];
  if(lower>band.lower)band={lower,radial:i,angles:[z.minJ,z.maxJ],grid:[nt,nu],schur_boxes:[z.minBox,z.maxBox]};
 }
 best.preserved_latitudes=band;
 prepared.clear();return best;
}
module.exports={bounds};
