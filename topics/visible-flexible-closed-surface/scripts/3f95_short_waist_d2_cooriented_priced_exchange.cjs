'use strict';
const G=require('./3f95_short_waist_d2_cooriented_position_fit.cjs');
const P=require('./3f95_short_waist_d2_cooriented_position_prices.cjs');
const E=require('./3f95_short_waist_d2_prefix_position_exchange.cjs');
function worst(stats,base){
 return Math.max(stats.gram-base.gram,(stats.K-2.607)/.3,(stats.D-3.835)/.14);
}
function adjusted(newrows,d){
 return newrows.map(row=>{
   let x=row.b;for(let i=0;i<d.length;i++)x-=row.J[i]*d[i];
   return {kind:row.kind,b:x,J:row.J};
 });
}
function solve(A,B,reg,start,steps,emit=()=>{},riesz=E.riesz){
 let c=Float64Array.from(start),one=G.observe(A,c),two=G.observe(B,c);
 const inv=riesz(reg,c),history=[],traces=[];
 for(let it=0;it<steps;it++){
   const x=P.state(A,c),y=P.state(B,c),rows=P.rays(A,x).concat(P.rays(B,y));
   const trace=[];let best=null;
   for(let round=0;round<5;round++){
     let witness=null;
     for(const trust of [.08,.32,1.28,5.12]){
       // Curvature and diameter contacts are feasibility constraints. A margin
       // below a wall does not have to decrease as the physical Gram improves.
       const target=Math.max(one.gram,two.gram);
       const priced=rows.map(r=>r.kind==='K'?{...r,b:r.b+(target-(2.607-2.57)/.3)}:
                             r.kind==='D'?{...r,b:r.b+(target-(3.835/2-1.9)/.14)}:r);
       const d=E.direction(priced,inv,trust),la=P.line(A,x,d),lb=P.line(B,y,d);
       const summary={round,trust,offenders:{},best_raw:null,tiniest:null};
       for(const a of [1,.55,.27,.125,.05,.02,.008,.003,.001,.0003,.0001]){
         const p=P.trial(A,x,la,a),q=P.trial(B,y,lb,a),gain=Math.min(one.gram-p.gram,two.gram-q.gram);
         const curve=Math.max(p.K,q.K)-2.607,D=Math.max(p.D,q.D)-3.835;
         const reason=gain<=1e-9?'Gram':curve>=0?'curvature':D>=0?'diameter':'accepted';
         summary.offenders[reason]=(summary.offenders[reason]||0)+1;
         const val={a,gain,curve,D,gram:Math.max(p.gram,q.gram)};
         if(!summary.best_raw||gain>summary.best_raw.gain)summary.best_raw=val;
         summary.tiniest=val;
         if(reason==='accepted'&&(!best||gain>best.gain))best={gain,a,d,val,round,trust};
         const score=Math.max(worst(p,one),worst(q,two));
         if(a>=.02&&(!witness||score<witness.score))witness={score,a,d};
       }
       trace.push(summary);
     }
     if(best)break;
     if(!witness)break;
     const z=c.map((v,i)=>v+witness.a*witness.d[i]);
     const d=c.map((v,i)=>z[i]-v);
     rows.push(...adjusted(P.rays(A,P.state(A,z)),d),...adjusted(P.rays(B,P.state(B,z)),d));
   }
   traces.push(trace);emit({it,trace});
   if(!best)break;
   const z=c.map((v,i)=>v+best.a*best.d[i]),p=G.observe(A,z),q=G.observe(B,z);
   if(!(p.gram<one.gram&&q.gram<two.gram&&p.K<2.607&&q.K<2.607&&p.D<3.835&&q.D<3.835))break;
   c=z;one=p;two=q;history.push({one,two,round:best.round,trust:best.trust,a:best.a});
 }
 return {c:[...c],history,traces};
}
module.exports={solve};
