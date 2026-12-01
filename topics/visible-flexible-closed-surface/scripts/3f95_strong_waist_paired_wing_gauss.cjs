'use strict';
const P=require('./3f95_strong_waist_paired_wing_live.cjs');
const dot=(x,y)=>x.reduce((s,v,i)=>s+v*y[i],0);
function shape(g,k,j){return P.shape(g.y[k][j]).kv.map(q=>q.val);}
function level(r0,r1,tol=.05){
 const [a,b]=r0,[c,d]=r1,K0=a*b,K1=c*d,h0=(a+b)/2,h=(c+d)/2;
 const w=K0>0?K0/(K0+tol):0,wd=K0>0?tol/(K0+tol)**2:0,gap=K0-h0*h;
 return {K0,K1,h0,h,product:w*Math.max(gap,0),mismatch:K1-K0,
  derivative:gap>0?[wd*b*gap+w*(b-h/2),wd*a*gap+w*(a-h/2),-w*h0/2,-w*h0/2]:[0,0,0,0],
  kdiff:[-b,-a,d,c],signed_min:K0>0?Math.min(Math.sign(h0)*c,Math.sign(h0)*d):null};
}
function stats(g,limit=8){
 const K0=g.b.map((q,j)=>shape(g,0,j)),rows=[],dif=[];
 let debt=0,neg=0,def=0,negative=0,entries=0,mse=0,mismatch=0,md=0;
 for(let k=1;k<g.y.length;k++){
  const points=[],dd=[];
  for(let j=0;j<g.b.length;j++){
   const node=level(K0[j],shape(g,k,j));entries++;
   mse+=node.product*node.product;md+=node.mismatch*node.mismatch;
   if(node.K0>0){def++;if(node.signed_min<0){negative++;neg=Math.max(neg,-node.signed_min);}}
   debt=Math.max(debt,node.product);mismatch=Math.max(mismatch,Math.abs(node.mismatch));
   if(limit){points.push({k,j,val:node.product,node});dd.push({k,j,val:Math.abs(node.mismatch),node});}}
  if(limit){points.sort((a,b)=>b.val-a.val);dd.sort((a,b)=>b.val-a.val);
   rows.push(...points.slice(0,limit));dif.push(...dd.slice(0,limit));}}
 return {total:entries,positive_initial:def,initial_positive_with_wrong_root:negative,max_wrong_root:neg,
   product_debt:debt,product_rms:Math.sqrt(mse/entries),gaussian_mismatch:mismatch,gaussian_rms:Math.sqrt(md/entries),rows,dif};
}
function physicalRow(g,it,kind){
 const {k,j,node}=it,now=shape(g,k,j),old=shape(g,0,j),coeff=kind==='product'?node.derivative:node.kdiff.map(x=>Math.sign(node.mismatch)*x);
 const out=new Float64Array(g.b[0].length/6*3*g.time[0].length);
 for(let s=0;s<4;s++){if(!coeff[s])continue;
 const t=s<2?0:k,i=s%2,val=(s<2?old:now)[i],w=P.row(g,{k:t,j,i,val:Math.abs(val),eigenvalue:true},true),scale=coeff[s];
 for(let v=0;v<w.length;v++)out[v]+=scale*w[v];}return out;
}
function fixture(){
 const d=[.128,-.247,.519,-.378],u=[1.2,1.7,-.8,.5],x=level(u.slice(0,2),u.slice(2));
 const alt=h=>{const p=u.map((v,i)=>v+h*d[i]);return level(p.slice(0,2),p.slice(2));},a=alt(5e-6),b=alt(-5e-6);
 const err=Math.max(Math.abs(dot(d,x.derivative)-(a.product-b.product)/1e-5),Math.abs(dot(d,x.kdiff)-(a.mismatch-b.mismatch)/1e-5));
 if(err>1e-9)throw Error('variable initial curvature product');return err;
}
module.exports={level,stats,physicalRow,fixture};
