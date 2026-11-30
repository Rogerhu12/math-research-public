import assert from 'node:assert/strict';
export async function locate(t,zero,cfg,packet,out,write){
  const cp=packet.response.checkpoint,M=24,K=48;
  const {integrationGrid}=await import(process.env.CLOSING_TAIL_CACHE+'/f6tail_cusp_grid.mjs');
  const {createMomentumPhysicalJetEvaluator}=await import(process.env.CLOSING_TAIL_CACHE+'/f6tail_momentum_physical_jets.mjs');
  const scales=[Math.max(...cp.cutHeight.map(h=>Math.abs(h/zero.radius**4)))];
  for(const g of t.gains)scales.push(scales.at(-1)/Math.abs(g[0]));
  let best=Infinity,norm=0,minD=Infinity,loc,points=0;const stages=[];
  const target=cp.cutHeight.map(h=>h/zero.radius**4);
  for(let j=0;j<M;j++){norm=Math.max(norm,Math.abs(cp.states[0][j]-target[j])/scales[0],
    Math.abs(cp.states.at(-1)[M+j]-t.graphs.at(-1)[j]*cp.states.at(-1)[j])/scales.at(-1));}
  for(const [stage,cell] of t.cells.entries()){
    const e=cell.engine;let y=new Float64Array(K+2);y.set(cp.states[stage+1]);let stageMin=Infinity;
    const add=(s,f,h)=>Float64Array.from(s,(v,j)=>v+h*f[j]);
    function rhs(s,p,x,step,rk){
      const root=e.root(s,p,x),mn=root.e.minA;
      points++;stageMin=Math.min(stageMin,mn);minD=Math.min(minD,root.e.minD);
      if(mn<best){best=mn;const m=root.e.rows.findIndex(row=>row.A===mn);
        loc={stage,rawCell:cell.rawCell,rawSegment:cell.rawSegment,step,rk,x,geometry:root.g,
             row:m,theta:2*Math.PI*m/e.N,root_state:Array.from(s),profile:p,minA:mn,root};}
      return e.rhs(s,p,x,false,root);
    }
    for(const p of cell.profiles){const grid=(p.integrationBreakpoints??[]).length?integrationGrid(cfg.steps,p.integrationBreakpoints):null;
      for(let j=0;j<(grid?grid.length-1:cfg.steps);j++){
        const h=grid?grid[j+1]-grid[j]:1/cfg.steps,x=grid?grid[j]:j/cfg.steps;
        const a=rhs(y,p,x,j,1),b=rhs(add(y,a,h/2),p,x+h/2,j,2),c=rhs(add(y,b,h/2),p,x+h/2,j,3),d=rhs(add(y,c,h),p,x+h,j,4);
        for(let k=0;k<y.length;k++)y[k]+=h*(a[k]+2*b[k]+2*c[k]+d[k])/6;
      }
    }
    for(let j=0;j<K;j++)norm=Math.max(norm,Math.abs((j<M?y[j]:y[j]/cell.portRatio)-cp.states[stage][j])/scales[stage]);
    if(stageMin<.7)stages.push([stage,stageMin]);
  }
  const old=packet.response.history.at(-1);assert.equal(norm,old.norm);assert.equal(best,old.minA);assert.equal(minD,old.minD);
  const {root,profile,...ans}=loc,g=root.g,cell=t.cells[loc.stage],ev=createMomentumPhysicalJetEvaluator(cell.engine,{spacing:2});
  const rotation=ev(Float64Array.from(loc.root_state),profile,loc.x);
  const th=loc.theta,i=loc.row,v=root.e.rows[i],j=rotation.perAngle[i];
  const Kg=g.w2*g.dlogwdx/(g.drdx*g.r*g.E*g.E);
  const a=(j.urr-g.w2*g.dlogwdx*j.ur/(g.E*g.drdx))/(Math.sqrt(g.E)*v.sd),b=g.w*v.U/(g.r*v.sd),c=g.w/g.r*(v.Pt+(1+v.K)/g.E)*Math.sqrt(g.E)/v.sd;
  const modal=[{m:0,value:1+root.L[0]}];
  for(let j=0;j<M;j++){
    const m=2*(j+1),p=-m*g.r**3*loc.root_state[j]/(Math.SQRT2*g.w);
    const value=(root.L[j+1]+g.w2*m*p)*Math.SQRT2*Math.cos(m*th);
    modal.push({m,value,amplitude:(root.L[j+1]+g.w2*m*p)*Math.SQRT2});
  }
  const rowAngle=root.e.rows.map((v,n)=>({n,A:v.A}));const minima=rowAngle.filter((x,j)=>x.A<=rowAngle[(j+383)%384].A&&x.A<=rowAngle[(j+1)%384].A).sort((a,b)=>a.A-b.A);
  const receipt={...ans,root_state:undefined,geometry:{r:g.r,w:g.w,drdx:g.drdx,dlogwdx:g.dlogwdx},root_relative:root.err/root.scale,D:v.D,full_jets:j,gauss_K:Kg,
    native_physical_II_orthonormal:[a,b,c],native_principal:[(a+c-Math.hypot(a-c,2*b))/2,(a+c+Math.hypot(a-c,2*b))/2],
    full_darboux:j.darboux,radial_stage_minima_below_0p7:stages,angular_local_minima:minima,modal,full_norm:norm,minD,points};
  write(out,JSON.stringify(receipt,null,2)+'\n');console.log(JSON.stringify({points,norm,minA:best,minD,stage:loc.stage,r:g.r,theta:th,K:Kg,II:[a,b,c],modal:modal.slice(1).sort((a,b)=>Math.abs(b.value)-Math.abs(a.value)).slice(0,6)}));
}
export function pull(t,cfg,packet,out,write,ctr,half=.0018,n=257){
 const cp=packet.response.checkpoint,M=24,K=48;
 assert.ok(ctr>0&&half>0&&half<ctr&&Number.isInteger(n)&&n>=65&&n%2===1);
 const rr=Array.from({length:n},(_,j)=>ctr+half*(2*j/(n-1)-1)),points=[];
 for(const r of rr){
   const stage=t.cells.findIndex(c=>{const ps=c.profiles;return ps[0](0).r<=r&&ps.at(-1)(1).r>=r;});assert.ok(stage>=0);
   const cell=t.cells[stage],e=cell.engine;let y=new Float64Array(K+2);y.set(cp.states[stage+1]);
   for(const p of cell.profiles){
     if(r>p(1).r){for(let j=0;j<cfg.steps;j++)y=e.rk4(y,p,j/cfg.steps,1/cfg.steps);continue;}
     let lo=0,hi=1;for(let j=0;j<54;j++){const x=(lo+hi)/2;if(p(x).r<r)lo=x;else hi=x;}const x=(lo+hi)/2;
     for(let j=0;j<cfg.steps;j++){const where=j/cfg.steps;if(where>=x)break;y=e.rk4(y,p,where,Math.min(1/cfg.steps,x-where));}
     const root=e.root(y,p,x),g=root.g;
     const pcoef=[g.w*(1+root.L[0])],qcoef=[];
     for(let j=0;j<M;j++){const m=2*(j+1);pcoef.push(g.w*Math.SQRT2*root.L[j+1]+m*m*g.r**3*y[j]);qcoef.push(-m*g.r**4*y[j]);}
     points.push({r,stage,x,pcoef,qcoef,E:g.E,Ep:2*g.w2*g.dlogwdx/g.drdx,K:g.w2*g.dlogwdx/(g.drdx*g.r*g.E**2)});
     break;
   }
 }
 assert.equal(points.length,n);write(out,JSON.stringify({center:ctr,halfwidth:half,seed_scale:.06375,seq:points}));console.log('actual local Darboux angular Cauchy grid',n);
}
