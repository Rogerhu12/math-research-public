'use strict';
const {boundary}=require('./gauss_area_potential');
const {run:dirichlet}=require('./gauss_area_dirichlet');
const {model}=require('./gauss_area_check');
const {develop}=require('./gauss_area_world');
const spindle=require('./spindle_polar'),slow=require('./gauss_slow_waist');
const step=x=>x<=0?0:x>=1?1:1/(1+Math.exp(1/x-1/(1-x)));
function row(v){
 const a=Math.cos(v.alpha),s=Math.sin(v.alpha),d=(1-v.u)*(1+v.u);
 return {B:a*v.S*v.buu+s*(v.w*v.w-v.buu*v.bpp),J:(a*v.bpp+s*v.S)/d};
}
function projected(base,bd,nq,gates={}){
 const cache=new Map(),L=bd.span,p=[],weight=(u,x)=>step((u-bd.ub-(gates.rim??.002))/(gates.transition??.007))*step((x-(gates.pole??.004))/(gates.polarTransition??.008));
 function at(x,bs){
  if(x<=0||x>1+2e-14)throw Error('projection is on regular latitudes');
  if(cache.has(x))return cache.get(x);
  const b=bs||base.bands(x,p),u=1-L*x,l0=(1-u*u)*base.lambda(u,p);
  let den=0,cross=0,square=0;
  for(let i=0;i<nq;i++){
   const phi=(i+.5)*Math.PI/(2*nq),v=base.coord(x,phi,p,b),t=row(v);
   den+=t.J*t.J/nq;cross+=t.B*t.J/nq;square+=t.B*t.B/nq;
  }
  if(!(den>0&&Number.isFinite(den)))throw Error('empty or singular metric column');
  const raw=-cross/den,free=weight(u,x),value=free*raw+(1-free)*l0;
  const out={raw,value,baseline:l0,den,free,perpendicularMeanSquare:Math.max(0,square-cross*cross/den)};
  cache.set(x,out);return out;
 }
 const lambda=u=>{const x=(1-u)/L;return at(x).value/((1-u)*(1+u));};
 function coord(x,phi,p,bs){const v=base.coord(x,phi,p,bs),t=row(v),l=at(x,bs).value,P=t.B+l*t.J;return {...v,P,lam:l/((1-v.u)*(1+v.u)),normalized:P/(1+l)};}
 return {bd,bands:base.bands,pole:base.pole,lambda,coord,at};
}
function caseData(mode,J,R,Qhard,Rhard){
 const known=mode==='spindle';if(!known&&mode!=='slow')throw Error('mode must be spindle or slow');
 const o={width:.002,logs:known?[]:[-.6],scales:known?[.2,.45,.7,.85,1]:[.4,.7,1]};let g,pre,s0=0,hard;
 if(known){const t=23/20;pre=spindle.rim(27/40,t,Qhard);g={at:s=>({r:Math.sin(t-s),p:-Math.cos(t-s),K:1})};hard=pre.report;}
 else{const a=slow.run(Qhard,Rhard,{upper:3,c:1.3,start:.40,width:.18,extra:.0035,metricN:3200});g=a.g;pre=a.pre;s0=a.summary.cut;hard=a.summary;}
 const bd=boundary(pre,J,Math.max(1024,2*Qhard)),z=dirichlet(bd,g,s0,J,R,3*J+4,o),base=model(z,bd,g,s0,o);
 return {bd,z,base,pre,hard};
}
function scan(base,bd,R,nq,worldInput){
 const p=projected(base,bd,nq),bounds={raw:[Infinity,-Infinity],value:[Infinity,-Infinity],den:[Infinity,-Infinity]},minChart=[Infinity,Infinity,Infinity];
 let old2=0,new2=0,oldMax=0,newMax=0,positive=true,refMax=0,ortho=0;
 for(let i=0;i<R;i++){const x=(i+.371)/R,b=base.bands(x,[]),a=p.at(x,b);for(const k of Object.keys(bounds)){bounds[k][0]=Math.min(bounds[k][0],a[k]);bounds[k][1]=Math.max(bounds[k][1],a[k]);}
  positive=positive&&a.value>0;refMax=Math.max(refMax,Math.abs(a.raw-a.baseline));let orth=0;
  for(let j=0;j<nq;j++){const phi=(j+.371)*Math.PI/(2*nq),v=base.coord(x,phi,[],b),t=row(v),f=t.B+a.value*t.J,old=t.B+a.baseline*t.J;
   orth+=(t.B+a.raw*t.J)*t.J/nq;old2+=old*old;new2+=f*f;oldMax=Math.max(oldMax,Math.abs(old));newMax=Math.max(newMax,Math.abs(f));const nom=1-v.u*v.u;
   minChart[0]=Math.min(minChart[0],v.w);minChart[1]=Math.min(minChart[1],v.S/nom);minChart[2]=Math.min(minChart[2],v.A/nom);}
  ortho=Math.max(ortho,Math.abs(orth));}
 const a={bounds,refMax,ortho,minChart,oldRms:Math.sqrt(old2/(R*nq)),newRms:Math.sqrt(new2/(R*nq)),oldMax,newMax};
 return {...a,world:worldInput&&positive?develop(p,[Math.atanh(base.pole[0]/.76)],worldInput.pre,worldInput.nr,worldInput.nq):null};
}
module.exports={row,projected,caseData,scan};
if(require.main===module){const [mode='spindle',J=12,R=72,Qhard=512,Rhard=640,N=128,Q=64]=process.argv.slice(2).map((v,i)=>i?Number(v):v);const {bd,z,base,pre}=caseData(mode,J,R,Qhard,Rhard);console.log(JSON.stringify({mode,J,R,Qhard,Rhard,qGap:z.qGap,...scan(base,bd,R,3*J+9,{pre,nr:N,nq:Q})}));}
