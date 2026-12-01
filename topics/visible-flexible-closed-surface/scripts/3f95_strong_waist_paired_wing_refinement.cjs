'use strict';
const C=require('./3f95_strong_waist_moving_equator_physical_cauchy.cjs');
const P=require('./3f95_strong_waist_paired_wing_live.cjs');
function embedded(from,oldNr,oldMu,nr,mu,td=2){
 const out=new Float64Array(3*(td+1)*(2*nr+1)*(2*mu+1)),h0=(2*oldNr+1)*(2*oldMu+1),h1=(2*nr+1)*(2*mu+1);
 const nt=from.length/(3*h0);if(!Number.isInteger(nt)||nt<1||nt>td+1||nr<oldNr||mu<oldMu)throw Error('incompatible nested coefficient spaces');
 for(let t=0;t<nt;t++)for(let r=0;r<2*oldNr+1;r++)for(let a=0;a<2*oldMu+1;a++)for(let j=0;j<3;j++){
 out[3*(t*h1+r*(2*mu+1)+a)+j]=from[3*(t*h0+r*(2*oldMu+1)+a)+j];}return out;
}
function equalities(grid,weights){
 const n=grid.b[0].length/6,N=weights.length,R=[];
 const marks=grid.label.map(i=>Float64Array.from(P.getB(grid,i).subarray(0,n)));
 for(const t of [0,grid.time.length-1])for(let j=0;j<3;j++){
 const r=new Float64Array(N),tw=grid.time[t];
 for(let f=0;f<n;f++){const alt=marks.reduce((a,row,k)=>a+(k%2?-1:1)*row[f]/4,0);
 for(let h=0;h<tw.length;h++)r[3*(h*n+f)+j]=alt*tw[h];}
 const v=Float64Array.from(r,(x,i)=>weights[i]*x);
 for(const q of R){const d=P.vdot(r,q.primal);
 for(let i=0;i<N;i++){r[i]-=d*q.dual[i];v[i]-=d*q.primal[i];}}
 const norm=Math.sqrt(P.vdot(r,v));if(!(norm>1e-8))throw Error('singular material witness');
 R.push({dual:r.map(x=>x/norm),primal:v.map(x=>x/norm)});
 }return R;
}
function contacts(grids,obs,cfg,settings){
 const n=grids[0].b[0].length/6,N=n*3*grids[0].time[0].length,wt=new Float64Array(N);
 for(let h=0;h<grids[0].time[0].length;h++)for(let r=0;r<2*cfg.nr+1;r++)for(let m=0;m<2*cfg.mu+1;m++)for(let j=0;j<3;j++){
 const f=r*(2*cfg.mu+1)+m;wt[(h*n+f)*3+j]=1/(1+settings.smooth*(Math.ceil(r/2)**2+.35*Math.ceil(m/2)**2)**2);}
 const eq=equalities(grids[0],wt),out=[];
 function append(a,b){const v=Float64Array.from(a,(z,i)=>z*wt[i]);
  for(const q of eq){const x=P.vdot(a,q.primal);for(let i=0;i<N;i++)v[i]-=x*q.primal[i];}
  const norm=P.vdot(a,v);if(norm>=1e-15)out.push({a,v,inv:1/norm,b,l:0});}
 for(const isK of [false,true]){
 const list=grids.flatMap((g,i)=>(isK?obs[i].cur:obs[i].met).map(it=>[g,it])).sort((a,b)=>b[1].val-a[1].val);
 const top=list[0][1].val;
 const target=top-(isK?settings.dk:settings.dp),window=isK?.8:.18;
 for(const [g,it] of list){if(it.val<top-window||out.length>520)break;
 append(P.row(g,it,isK),target-it.val);}
 }
 for(const row of settings.extra||[])append(row.a,row.b);
 return out;
}
function direction(rows){
 const n=rows[0].a.length,z=new Float64Array(n);let v=0;
 for(let pass=0;pass<160;pass++){
 v=0;
 for(let k=0;k<rows.length;k++){const r=rows[(pass%2)?rows.length-k-1:k],res=P.vdot(r.a,z)-r.b,delta=Math.max(-r.l,res*r.inv);
 v=Math.max(v,res);if(Math.abs(delta)<3e-15)continue;
 r.l+=delta;for(let i=0;i<n;i++)z[i]-=delta*r.v[i];}
 if(v<2e-5)break;}
 return {z,violation:v};
}
function run(cfg={},parent){
 const o={end:.64,N:64,M:21,degree:27,cells:32,sub:7,b4:.015,alpha:3.5,arcWidth:.56,nr:3,mu:6,
   steps:12,...cfg};const model=C.shooting();
 if(!parent){const p=P.run({steps:8});parent={nr:2,mu:4,c:p.coefficients};}
 const all=embedded(parent.c,parent.nr,parent.mu,o.nr,o.mu,o.temporal??2);
 const spec=o.grids||[[11,23,5,.337,.291],[12,27,7,.713,.117],[17,35,9,.209,.789]];
 const grids=spec.map(q=>P.data(model,o,...q));
 for(const g of grids)P.move(g,P.actions(g,all),1);
 const scans=()=>grids.map(g=>P.brief(P.scan(g,false))),init=scans(),hist=[];
 for(let step=0;step<o.steps;step++){
  const fit=grids.slice(0,2),obs=fit.map(g=>P.scan(g,true));
  const peak=Math.max(...obs.map(q=>q.peak)),K=Math.max(...obs.map(q=>q.K));
  let won=false;
  const extra=o.extraContacts?o.extraContacts(fit,obs):null;
  const configs=o.contacts||[[.035,.09,.11],[.015,.12,.2],[.012,.045,.03],[.004,.015,.65],
                            [.008,.001,.2],[.0002,.06,.07]];
  for(const [dp,dk,smooth] of configs){const rows=contacts(fit,obs,o,{dp,dk,smooth,extra:extra&&extra.rows}),d=direction(rows);
   const act=fit.map(g=>P.actions(g,d.z));for(const a of [1,.65,.40,.25,.15,.08,.04,.018,.008]){
    for(let j=0;j<2;j++)P.move(fit[j],act[j],a);
    const z=fit.map(g=>P.scan(g,false));
    if(Math.max(...z.map(s=>s.peak))<peak*(1-2e-7)&&Math.max(...z.map(s=>s.K))<K-1e-6&&
        z.every((s,i)=>s.minArea>.004&&(o.diameterTest?o.diameterTest(fit[i],s):s.material>.1*s.maxRadius+.0001))&&(!extra||extra.accept(fit,z))){
     for(let j=0;j<all.length;j++)all[j]+=a*d.z[j];P.move(grids[2],P.actions(grids[2],d.z),a);
     hist.push({step,a,settings:[dp,dk,smooth],active:rows.length,violation:d.violation,shape:extra?extra.summary:null,
       fit:z.map(P.brief),independent:P.brief(P.scan(grids[2],false))});won=true;break;}
    for(let j=0;j<2;j++)P.move(fit[j],act[j],-a);
   }if(won)break;
  }if(!won)break;
 }
 return {configuration:o,grids:spec,initial:init,history:hist,nr:o.nr,mu:o.mu,c:all,
   genuine_world_dofs:all.length,equator_constraints:6,new_metric_frozen:false};
}
module.exports={run,embedded};
