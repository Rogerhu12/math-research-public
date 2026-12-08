'use strict';
const G=require('./c3_released_gauss_shape'),W=require('./c3_weak_codazzi_world'),U=require('./c3_frozen_arc_refine');
const dot=(a,b)=>a.reduce((x,t,j)=>x+t*b[j],0);
function fit(j,seed,g,start,read,o){
 const M=G.make(read,g,seed,o.cut,o.K).prep(j.x,j,read,o),test=W.setup(M,o.modes||3,o.blocks||4),anc=M.anchor,n=M.model.n,weight=o.weakWeight||.0015,logs=[];let z=start.slice(),damp=o.damp||.02;
 const score=(a,b)=>a.loss+weight*b.sq,brief=(a,b)=>({score:score(a,b),loss:a.loss,gram:a.gram,gauss:a.gauss,gaussRms:a.gaussRms,C:a.C,disp:a.disp,weakMax:b.max,weakSq:b.sq});
 const initial=brief(M.evaluate(z),test.evaluate(z));
 for(let i=0;i<o.iters;i++){
 const a=M.evaluate(z,true),w=test.evaluate(z,true),factor=weight*M.rows.length;let hit=false;
 for(const r of w.terms){const s=factor*r.scale*r.scale,da=r.a;for(let i=0;i<n;i++){const f=s*da[i];a.b[i]-=f*r.value;for(let k=0;k<=i;k++)a.H[i][k]+=f*da[k];}}
 for(let j=0;j<5&&!hit;j++){const solve=U.factor(a.H,n-1,damp),v=solve(a.b),u=solve(anc),c=dot(v,anc)/dot(u,anc);
 for(const f of [1,.5,.25,.125,.0625]){const zz=z.map((v0,k)=>v0+f*(v[k]-c*u[k])),b=M.evaluate(zz);if(b.disp>o.disp||b.C>Math.max(o.Cmax,a.C+.0004)||b.loss>score(a,w))continue;
 const wt=test.evaluate(zz);if(score(b,wt)<score(a,w)*(1-1e-8)){logs.push({...brief(b,wt),damp,f});z=zz;damp=Math.max(.00015,damp*.65);hit=true;break;}}
 if(!hit)damp*=5;}if(!hit)break;
 }return {z,logs,initial,finalMoment:test.evaluate(z).terms.map(r=>[r.block,r.j,r.field,r.value]),anchorChange:dot(z.map((x,i)=>x-start[i]),anc)};
}module.exports={fit};