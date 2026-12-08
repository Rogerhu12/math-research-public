'use strict';
// Sampled chord/route prices for the released two-cap family. The target set
// is the entire south rim. Distances on the initial surface use one explicit
// piecewise-linear material route with midpoint quadrature on each subspan.
const D=require('./c3_dynamic_shoulder_case'),I=require('./c3_inherit_time'),C=require('./c3_cap_height_band'),P=require('./threefold_receiver_north');
function run(get,read,o={...D.fine,Q:128,rad:124,steps:320,knots:true},blocks=42,jump=5,sub=12){
 const b=I.compile(read).data(get,read,o,0),rows=b.M.rows,Q=o.Q,L=b.L,dt=L/(blocks*sub),dq=2*Math.PI/Q,mod=x=>(x%Q+Q)%Q;
 let ri=0;const lattice=[];for(let i=0;i<blocks*sub;i++){const s=dt*(i+.5);while(ri+1<rows.length-1&&rows[ri+1].s<s)ri++;const a=rows[ri],c=rows[ri+1],f=(s-a.s)/(c.s-a.s);lattice.push(a.e.map((x,j)=>x.I.slice(0,3).map((v,k)=>(1-f)*v+f*c.e[j].I[k])));}
 let old=Array(Q).fill(0);for(let level=0;level<blocks;level++){const fresh=Array(Q).fill(Infinity);
  for(let j=0;j<Q;j++)for(let h=-jump;h<=jump;h++){let value=old[mod(j-h)];const delta=h*dq/sub;for(let u=0;u<sub;u++){const q=j-h+h*(u+.5)/sub,k=Math.floor(q),f=q-k,row=lattice[level*sub+u],v=row[mod(k)].map((x,l)=>(1-f)*x+f*row[mod(k+1)][l]);value+=Math.sqrt(v[0]*dt*dt+2*v[1]*dt*delta+v[2]*delta*delta);}fresh[j]=Math.min(fresh[j],value);}old=fresh;
 }
 const south=rows[0].y.map(v=>v[0]),north=rows.at(-1).y.map(v=>v[0]),chord=n=>Math.min(...south.map(v=>Math.hypot(...v.map((x,i)=>x-n[i])))),upper=north.map(chord);
 const cap=C.input,rr=P.scalar({C:cap.S[0],b0:cap.S[1],S:.52,radial:1024}).rows.at(-1).r*cap.lambda;
 let best=null;for(let k=0;k<Q;k++){const phase=(3*k/Q)%1;if(phase>.5+1e-12)continue;for(let j=0;j<Q;j++){const incoming=upper[mod(j+k)],v=(incoming-rr*dq/2)/old[j];if(!best||v>best.ratio)best={ratio:v,uncorrected:incoming/old[j],phaseFraction:2*phase,north:j,route:old[j],minSampleChord:incoming,arcDeduction:rr*dq/2};}}
 return {method:'finite route quadrature and south rim arclength deduction',Q,blocks,jump,sub,availableRows:rows.length,best};
}
module.exports={run};if(require.main===module){const fs=require('fs'),path=require('path'),dir=process.argv[2],get=n=>JSON.parse(fs.readFileSync(path.join(dir,n+'.json'),'utf8')),read=n=>fs.readFileSync(path.join(__dirname,n+'.js'),'utf8');console.log(JSON.stringify(run(get,read)));}
