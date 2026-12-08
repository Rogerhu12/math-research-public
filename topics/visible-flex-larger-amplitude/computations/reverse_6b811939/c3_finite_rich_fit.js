'use strict';
const M=require('./c3_finite_pair_rich');
const zero=[1,1,0,0,0,0,0,0,0,0,0],limit=[[.03,1.7],[.55,1.25],[-.75,.3],[-.24,.24],[-.28,.28],[-.24,.24],[-.19,.19],[-.26,.26],[-.15,.15],[-.12,.12],[-.16,.16]];
const dot=(a,b)=>a.reduce((s,w,i)=>s+w*b[i],0);
function solve(g,b){let n=g.length;for(let i=0;i<n;i++){let m=i;for(let j=i+1;j<n;j++)if(Math.abs(g[j][i])>Math.abs(g[m][i]))m=j;[b[m],b[i]]=[b[i],b[m]];[g[m],g[i]]=[g[i],g[m]];let d=g[i][i];if(Math.abs(d)<1e-12)return null;for(let j=i+1;j<n;j++){let w=g[j][i]/d;b[j]-=w*b[i];for(let k=i;k<n;k++)g[j][k]-=w*g[i][k];}}for(let i=n-1;i>=0;i--){for(let j=i+1;j<n;j++)b[i]-=g[i][j]*b[j];b[i]/=g[i][i];}return b;}
function fit(word,bracket,eps,o={},read){const E=M.model(word,bracket,eps,o,read),active=o.active||Array.from({length:(o.start||zero).length},(_,j)=>j),n=active.length;
 let x=(o.start||zero).slice(),lambda=o.damp||.018,v=E(x,'residual'),loss=dot(v.data,v.data),log=[];
 for(let step=0;step<(o.stepsFit||15);step++){let J=[];for(let j=0;j<n;j++){let z=x.slice(),h=1e-5;z[active[j]]+=h;const r=E(z,'residual').data;J.push(r.map((u,i)=>(u-v.data[i])/h));}
 let g=J.map(a=>J.map(b=>dot(a,b))),b=J.map(a=>-dot(a,v.data)),hit=false;
 for(let k=0;k<5&&!hit;k++){const dx=solve(g.map((row,i)=>row.map((z,j)=>z+(j===i?lambda*(1+z):0))),b.slice());if(dx)for(let f of [1,.5,.25,.125]){let z=x.slice();for(let i=0;i<n;i++){const j=active[i],box=limit[j]||[-.17,.17];z[j]=Math.min(box[1],Math.max(box[0],x[j]+f*dx[i]));}try{let h=E(z,'residual'),ll=dot(h.data,h.data);if(ll<loss*(1-1e-8)){loss=ll;x=z;v=h;hit=true;lambda=Math.max(.00014,lambda*.65);log.push([step,ll,h.arc,h.CD,h.ratio,h.D]);break;}}catch(e){}}
 if(!hit)lambda*=4;}if(!hit)break;
 }
 return {x,log,v:E(x,true)};}
module.exports={fit,zero};
